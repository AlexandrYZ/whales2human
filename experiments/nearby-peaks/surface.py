"""T-3921. Could one direct arrival and one return change a local sign?"""
from collections import Counter, defaultdict
import csv
from itertools import product
import json
from pathlib import Path
import sys

import duckdb
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bounds import components
from compare import change, interval
from sample import MINUTES, SLOW, calibration, files, rows

KNOWN = {("20220716T110110Z", 14127, 134), ("20240812T130124Z", 16095, -179)}
ERRORS = (0, 1, 2, 4)


def unit(v):
    size = np.linalg.norm(v, axis=-1, keepdims=True)
    assert np.all(size > 0)
    return v / size


def excluded(u, v, up, lag, depth, error):
    """Necessary flat-surface condition. lag in seconds, error in degrees."""
    s = unit(u + v)
    p = up - (s @ up)[:, None] * s
    d = v - u
    low = 1450 * (lag - .002) / (depth + 5)
    high = 1550 * (lag + .002) / (depth - 5)
    norm2 = (p * p).sum(1)
    q = np.divide((p * d).sum(1), norm2, out=low.copy(), where=norm2 > 0)
    residual = np.linalg.norm(d - np.clip(q, low, high)[:, None] * p, axis=1)
    a, b = 2 * np.sin(np.deg2rad([error, 15]) / 2)
    allowance = 2*a + high * (b + 2*a / np.linalg.norm(u + v, axis=1))
    return residual > allowance + 1e-12


def frames(f):
    year = int(f.day[:4])
    rec, = [r for r in rows(MINUTES / "recorders.csv") if r["recorder"] == str(year)]
    assert rec["lean"] == "0" and float(rec["depth_m"]) == {2022: 244, 2024: 239}[year]
    up = unit(np.array(json.loads((SLOW / "array.json").read_text())[str(year)]["up"]))
    # Invert the linear projection before normalizing. The discarded scale cancels.
    raw = unit(f.h @ np.linalg.inv(calibration(year)[0]))
    return float(rec["depth_m"]), ((f.h, up), (raw, np.array([0., 0., 1.])))


def geometry(f, i, j):
    depth, choices = frames(f)
    lag = (f.tick[j] - f.tick[i]) / 16000
    out = {}
    for error in ERRORS:
        for tag, a, b in (("forward", i, j), ("reverse", j, i)):
            flags = [excluded(h[a], h[b], k, lag, depth, error)
                     for h, k in choices]
            out[error, tag] = flags[0] & flags[1]
    return out


def partners(pairs, first=False):
    """Permitted survivor(s) per row to be removed. The first row is earlier."""
    out = defaultdict(list)
    for i, j in pairs:
        out[j].append(i)
        if not first:
            out[i].append(j)
    return out


def witness(gone, adj, disjoint=True):
    """Match each deletion to a survivor. Reassign earlier matches if needed."""
    banned, owner = set(gone), {}

    def assign(i, seen):
        for j in adj.get(i, ()):
            if j in banned or j in seen:
                continue
            seen.add(j)
            if j not in owner or assign(owner[j], seen):
                owner[j] = i
                return True
        return False

    if not disjoint:  # adj gives the full component, one survivor may serve all.
        return () if all(any(j not in banned for j in adj[i]) for i in gone) else None
    if all(assign(i, set()) for i in gone):
        return tuple(sorted((i, j) for j, i in owner.items()))
    return None


def side(bins, adj, disjoint):
    """Maximum possible bin losses on this side and cheapest masks at each loss."""
    menus, possible = [], set()
    for b, js in enumerate(bins):
        if len(js) < 2:
            continue
        if disjoint:
            # With one survivor inside, at least m-2 partners must come from outside.
            outside = {j for i in js for j in adj.get(i, ())}.difference(js)
            if len(outside) < len(js) - 2:
                continue
        elif sum(len(adj[j]) == 1 for j in js) >= 2:
            continue
        good = [()]
        for survivor in js:
            gone = tuple(j for j in js if j != survivor)
            if witness(gone, adj, disjoint) is not None:
                good.append(gone)
        if len(good) > 1:
            possible.add(b)
            menus.append(good)

    best = {}
    for mask in product(*menus):
        lost = sum(bool(g) for g in mask)
        gone = tuple(j for g in mask for j in g)
        if lost in best and (len(gone), gone) >= best[lost][:2]:
            continue
        matched = witness(gone, adj, disjoint)
        if matched is not None:
            best[lost] = len(gone), gone, matched
    return possible, best


def case(bins, adj, disjoint=True):
    """Both strict extremes with fixed bins. Extra losses on the other side never help."""
    pre, left = side(bins[:12], adj, disjoint)
    post, right = side(bins[12:], adj, disjoint)
    d = sum(len(x) >= 2 for x in bins[12:]) - sum(len(x) >= 2 for x in bins[:12])
    win = None
    if d:
        choices = right if d > 0 else left
        win = min((v for k, v in choices.items() if k > abs(d)), default=None)
    return d, d - max(right), d + max(left), pre | {12+j for j in post}, win


def all_partners(folder, f):
    """Even a row lost at a release screen may be a partner. Negative IDs are extras."""
    x = duckdb.execute("SELECT second FROM read_parquet(?) WHERE recording=? ORDER BY second",
                       [str(folder / (f.day[:4] + ".parquet")), f.stamp]).fetchnumpy()["second"]
    ticks = np.rint(x.astype(float)*16000).astype(np.int64)
    assert np.all(np.diff(ticks) >= 128) and np.array_equal(x, (ticks/16000).astype("f4"))
    ids = -1 - np.arange(len(x))
    pos = np.searchsorted(ticks, f.tick)
    assert np.array_equal(ticks[pos], f.tick)
    ids[pos] = np.arange(len(pos))
    edges = ((int(ids[i]), int(ids[j])) for i, t in enumerate(ticks)
             for j in range(i+1, min(i+4, len(ticks))) if ticks[j]-t < 400)
    return partners(edges), {int(k): int(t) for k, t in zip(ids, ticks)}


def examine(f, folder, orders, i, j, totals, details, geo_lines):
    pairs = list(zip(i.tolist(), j.tolist()))
    allowed = [p for p, bad in zip(pairs, orders[2, "forward"]) if not bad]
    groups = components(range(len(f.t)), pairs)
    models = {"groups": {j: g for g in groups for j in g},
              "pairs": partners(pairs), "screen": partners(allowed),
              "first": partners(allowed, first=True)}
    old = f.score(f.all)
    merged = f.merge()
    for c in old:
        pos = f.index[c + 180]
        for k, t in enumerate(f.starts):
            key = (f.stamp, int(t), c)
            for clock, grid in (("grid", f.edges), ("aligned", f.aligned)):
                z = np.searchsorted(f.t[pos], grid[k])
                bins = [pos[a:b].tolist() for a, b in zip(z, z[1:])]
                losses = {b for b, js in enumerate(bins)
                          if len(js) >= 2 and merged[js].sum() < 2}
                report = clock == "grid" and key in KNOWN
                modes = dict(models)
                if report:
                    modes["all-times"], ticks = all_partners(folder, f)
                for name, adj in modes.items():
                    d, lo, hi, possible, win = case(bins, adj, name != "groups")
                    rec = totals[clock, name]
                    rec.update(cases=1, variable=int(lo != hi), reverse=int(win is not None),
                               lost=len(losses), blocked=len(losses - possible),
                               both=int(lo < 0 < hi))
                    assert (win is not None) == (d*lo < 0 or d*hi < 0)
                    if clock == "grid":
                        assert d == change(old[c])[k]
                    if report or win is not None:
                        if win:
                            cost, gone, matched = win
                            if name != "groups":
                                assert len({j for a in matched for j in a}) == 2*cost
                                assert all(b in adj[a] for a, b in matched)
                            keep = f.all.copy()
                            keep[list(gone)] = False
                            trial = f.score(keep, [c], clock == "aligned")[c]
                            assert d * change(trial)[k] < 0
                        details.append((*key, clock, name, d, lo, hi, win[0] if win else "-"))
                if report:
                    for b, js in enumerate(bins):
                        if len(js) >= 2 and b >= 12:
                            neighbours = sorted({q for p in js for q in modes["all-times"][p]}
                                                .difference(js))
                            geo_lines.append((*key, int(grid[k, b]), len(js),
                                              [ticks[q] for q in js],
                                              sorted(ticks[q] for q in neighbours)))
                    geo_lines.extend((*key, "link", int(f.tick[p]), int(f.tick[q]),
                                      "excluded" if bad else "open")
                                     for (p, q), bad in zip(pairs, orders[2, "forward"])
                                     if p in pos and z[12] <= np.searchsorted(pos, p) < z[24])


def order_counts(f, i, j, orders):
    clean = np.ones(len(i), bool)
    for t, stop, _ in f.events:
        for pos in (i, j):
            clean &= (f.tick[pos] < 160*t) | (f.tick[pos] >= 160*(stop+50))
    out = [len(i)]
    for e in ERRORS:
        out.extend(int(orders[e, tag].sum()) for tag in ("forward", "reverse"))
    out.append(int(clean.sum()))
    out.extend(int((clean & orders[2, tag]).sum()) for tag in ("forward", "reverse"))
    return np.asarray(out)


def describe(weeks, counts):
    n, a, b = counts.T
    k, diff, lo, hi = interval(weeks, b-a, n)
    return (k, *counts.sum(0).tolist(), *(f"{100*x:+.4f}" for x in (diff, lo, hi)))


def main(folder, dest):
    by_day = {}
    totals, cases, bins = defaultdict(Counter), [], []
    for f in files(folder, Counter()):
        edges = [(i, j) for i, partners_ in f.graph for j, _ in partners_]
        i, j = np.asarray(edges, dtype=int).reshape(-1, 2).T
        orders = geometry(f, i, j)
        one = defaultdict(Counter)
        examine(f, folder, orders, i, j, one, cases, bins)
        for key, counts in one.items():
            totals[key].update(counts)
        # All eligible files and days stay in the ledger, even those with no cases.
        counts = [1, one["grid", "pairs"]["cases"]]
        counts.extend(order_counts(f, i, j, orders))
        counts.extend(one[clock, "pairs"][field]
                      for clock in ("grid", "aligned") for field in ("variable", "reverse", "blocked"))
        by_day.setdefault((f.day, f.week), np.zeros(len(counts), dtype=int))[:] += counts
    header = ["date", "week", "files", "cases", "links"]
    header += [tag+str(e) for e in ERRORS for tag in ("forward", "reverse")]
    header += ["clear_links", "clear_forward2", "clear_reverse2"]
    header += [clock+"_"+field for clock in ("grid", "aligned")
               for field in ("variable", "reverse", "blocked")]
    with dest.open("w", encoding="ascii", newline="") as stream:
        w = csv.writer(stream, lineterminator="\n")
        w.writerow(header)
        for key, x in sorted(by_day.items()):
            w.writerow([*key, *x])
    week = np.array([k[1] for k in by_day])
    year = np.array([int(k[0][:4]) for k in by_day])
    table = np.array(list(by_day.values()))
    print("Files, dates, cases, links", table[:, 0].sum(), len(table), *table[:, 1:3].sum(0))
    assert tuple(table[:, :3].sum(0)) == (470, 1038, 45278) and len(table) == 182
    print("Clock rule cases variable both-signs strict-reversals primary-losses impossible-losses")
    for (clock, name), counts in totals.items():
        print(clock, name, *(counts[k] for k in ("cases", "variable", "both", "reverse", "lost", "blocked")))
    assert totals["grid", "groups"]["reverse"] == 2
    assert totals["grid", "pairs"]["lost"] == 107
    print("UTC begin_cs centre clock rule original minimum maximum reversal_cost")
    for row in cases:
        print(*row)
    print("Known cases. Active after-bins, start s, size, ticks and outside time neighbours.")
    print("Then links starting in the after minute from this centre, forward screen at 2 degrees.")
    for row in bins:
        print(*row)
    print("Order test: data error weeks links forward_excluded reverse_excluded difference_pp low high")
    labels, ids = np.unique(week, return_inverse=True)
    omit = labels[np.bincount(ids, weights=table[:, 2]).argmax()]
    for e in ERRORS:
        ix = 3 + 2*ERRORS.index(e)
        x = table[:, [2, ix, ix+1]]
        print("all", e, *describe(week, x))
        if e == 2:
            for key, mask in (("2022", year == 2022), ("2024", year == 2024),
                              (f"omit-week-{omit}", week != omit)):
                print(key, e, *describe(week[mask], x[mask]))
            print("clear", e, *describe(week, table[:, 11:14]))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
