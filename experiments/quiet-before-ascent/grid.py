"""Prefix-only 10 s decisions, block cross-fitting and sharp ceilings."""

import sys
import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
from itertools import permutations

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from tags import US, Link, days

DELAYS = (3, 5, 10, 20, 30, 60, 120, 180, 480)


def merged_points(points):
    if not len(points):
        return points
    return points[np.r_[True, np.diff(points) >= 120]]


def labels(t, onsets, lower=10, upper=120):
    # Store the first onset for counting, even if more than one exists.
    k = onsets.searchsorted(t + lower)
    id = np.r_[onsets, 10**9][k]
    return np.where(id <= t + upper, id, -1)


def panel(data, shift=0):
    streams = []
    for day, block, merged, series in days(data):
        for tag in series[1:]:
            tag.offset += shift * US
        for a, b in permutations(series, 2):
            link = Link(a, b)
            t, u, x, age, raw, lag, ok = link.grid()
            size = len(t)

            def col(val):
                return np.full(size, val)

            c = dict(
                day=col(day),
                group=col(block),
                cluster=col(merged),
                a=col(a.name),
                b=col(b.name),
                t=t,
                u=u,
                age=age,
                raw=raw,
                lag=lag,
                x=x,
                valid=ok,
                rise_a=a.up[u],
                bout=b.beg[t],
                key=np.char.add(col(b.name), np.char.mod(".%06d", t)),
            )
            c["original"] = col(a.original and b.original)
            for mode, pts in [
                ("base", b.turn),
                ("merge", merged_points(b.turn)),
                ("wide", b.turn20),
            ]:
                c[mode] = labels(t, pts)
            streams.append(c)
        Link.copyflag.cache_clear()
    return {k: np.concatenate([r[k] for r in streams]) for k in streams[0]}


def subset(d, mask):
    return {k: v[mask] for k, v in d.items()}


def blocks(groups):
    return sorted(np.unique(groups).tolist())


def weights(d, grp, valid):
    keys, count = np.unique(d["key"][valid], return_counts=True)
    weights = np.zeros(len(valid))
    weights[valid] = 1 / count[np.searchsorted(keys, d["key"][valid])]
    for g in blocks(d[grp]):
        ix = d[grp] == g
        if not weights[ix].sum():
            raise ValueError("empty group")
        weights[ix] /= weights[ix].sum()
    return weights / weights.sum()


def predict(x, y, groups, w):
    yhat = np.zeros(len(y))
    for g in blocks(groups):
        test = groups == g
        train = (~test) & (w > 0)
        v = w[train] / w[train].sum()
        z = x[train]
        avg = v @ z
        scale = np.sqrt(v @ ((z - avg) ** 2))
        scale[scale < 1e-9] = 1
        m = (z - avg) / scale
        intercept = v @ y[train]
        beta = np.linalg.solve(
            (m.T * v) @ m + 0.1 * np.eye(x.shape[1]), m.T @ (v * (y[train] - intercept))
        )
        yhat[test] = np.clip(intercept + ((x[test] - avg) / scale) @ beta, 0, 1)
    return yhat


def assess(d, grp="group", outcome="base", source="age"):
    y = (d[outcome] >= 0).astype(float)
    valid = d["valid"]
    w = weights(d, grp, valid)
    wfull = weights(d, grp, np.ones(len(valid), bool))
    x = d["x"]
    ps = [predict(views, y, d[grp], w) for views in (x[:, :15], x)]
    own, context = [np.rint(p * US).astype(np.int64) for p in ps]

    def values(signal):
        return np.minimum(context + signal * 100000, US)

    alarm = d[source] >= 30 * US
    pmat = {
        "own": own,
        "context": context,
        "plus": values(alarm),
        "earlier": values(d["lag"] >= 30 * US),
    }
    rawloss = {k: (val / US - y) ** 2 for k, val in pmat.items()}
    loss = {k: float(w @ a) for k, a in rawloss.items()}
    for name in ("own", "context", "earlier"):
        loss[name + "_gain"] = loss[name] - loss["plus"]
        loss[name + "_rel"] = loss[name + "_gain"] / loss[name] if loss[name] else None
    groups = []
    for g in blocks(d[grp]):
        ix = (d[grp] == g) & valid
        ww = ix * w
        part = {k: float(ww @ v / ww.sum()) for k, v in rawloss.items()}
        keep = (~ix) * w
        miss = {
            k: float(keep @ (v - rawloss["plus"]) / keep.sum())
            for k, v in rawloss.items()
            if k != "plus"
        }
        groups.append(
            dict(
                block=g,
                n=int(ix.sum()),
                alerts=int((ix & alarm).sum()),
                eventrows=int(y[ix].sum()),
                hits=int(y[ix & alarm].sum()),
                **part,
                omit_gain=miss,
            )
        )

    def events(ix):
        return len(set(zip(d["b"][ix], d[outcome][ix])))

    def counts(ix):
        return len(set(zip(d["b"][ix], d["bout"][ix])))

    options = []
    for threshold in DELAYS:
        a = d[source] >= threshold * US
        corr = a & valid
        true = corr & (y == 1)
        miss = a & ~valid
        update = values(a)
        cap = float(w @ (rawloss["context"] * true))
        anycap = float(w @ (rawloss["context"] * corr))
        fullcap = float(wfull @ (rawloss["context"] * true + ((1 - context / US) ** 2) * miss))
        fullany = float(
            wfull
            @ (rawloss["context"] * corr + (np.maximum(context / US, 1 - context / US) ** 2) * miss)
        )
        either = float(w @ (rawloss["context"] - (update / US - y) ** 2))
        options.append(
            dict(
                wait=threshold,
                n=int(corr.sum()),
                lost=int(miss.sum()),
                hits=int(true.sum()),
                hit_starts=events(true),
                bouts=counts(corr),
                hit_bouts=counts(true),
                mass=float(w @ corr),
                gain=either,
                inc=cap,
                either=anycap,
                inc_missing=fullcap,
                either_missing=fullany,
                rel_cap=cap / loss["context"] if loss["context"] else None,
            )
        )
    result = dict(
        all=len(valid),
        n=int(valid.sum()),
        unique_times=int(len(set(d["key"][valid]))),
        nblocks=len(groups),
        missing=int((~valid).sum()),
        eventrows=int(y[valid].sum()),
        events=events((y == 1) & valid),
        bouts=counts(valid),
        loss=loss,
        groups=groups,
        thresholds=options,
        hits_by_day={
            day: [
                int(k.sum())
                for k in [
                    valid & (d["day"] == day),
                    valid & (d["day"] == day) & alarm,
                    valid & (d["day"] == day) & alarm & (y == 1),
                ]
            ]
            for day in blocks(d["day"])
        },
    )
    return result, {**d, **pmat, "w": w, "wfull": wfull, "y": y.astype(int)}


def exact(full):
    valid = full["valid"]
    ngrp = len(blocks(full["group"]))

    def mean(flag, vals):
        out = F(0)
        for group in blocks(full["group"]):
            ix = np.flatnonzero(flag & (full["group"] == group))
            counter = Counter(full["key"][ix])
            out += sum(F(int(vals[i]), int(counter[full["key"][i]])) for i in ix) / len(counter)
        return out / (ngrp * US**2)

    ans = {}
    y = full["y"]
    for field in ("own", "context", "plus", "earlier"):
        p = full[field]
        ans[field] = mean(valid, (p - US * y) ** 2)
    p = full["context"]
    sq = (p - US * y) ** 2
    for dt in DELAYS:
        active = full["age"] >= dt * US
        ans[f"up{dt}"] = mean(valid, active * y * sq)
        ans[f"both{dt}"] = mean(valid, active * sq)
        ans[f"upall{dt}"] = mean(
            np.ones(len(y), bool), active * np.where(valid, y * sq, (US - p) ** 2)
        )
    return ans


def summary(name, d):
    L = d["loss"]
    primary = next(r for r in d["thresholds"] if r["wait"] == 30)
    print(
        name,
        "n missing eventrows events bouts",
        *[d[k] for k in ("n", "missing", "eventrows", "events", "bouts")],
        "30s n y unique",
        primary["n"],
        primary["hits"],
        primary["hit_starts"],
        "own context plus earlier gain ceiling",
        *[f"{L[k]:.8f}" for k in ("own", "context", "plus", "earlier", "context_gain")],
        f"{primary['inc']:.8f}",
    )


def run(data, dest):
    target = Path(dest)
    target.mkdir(exist_ok=False)
    d = panel(data)
    cases = {}
    main, full = assess(d)
    # Preserve continuous-valued forecasts separately for the rounding check.
    score_raw = {}
    for field, matrix in [("own", d["x"][:, :15]), ("context", d["x"])]:
        raw = predict(matrix, full["y"].astype(float), d["group"], full["w"])
        np.testing.assert_array_equal(np.rint(raw * US), full[field])
        full[field + "_raw"] = raw
        score_raw[field] = float(full["w"] @ ((raw - full["y"]) ** 2))
    for field, feature in [("plus", "age"), ("earlier", "lag")]:
        raw = np.minimum(1, full["context_raw"] + 0.1 * (full[feature] >= 30 * US))
        score_raw[field] = float(full["w"] @ ((raw - full["y"]) ** 2))
    assert max(abs(score_raw[k] - main["loss"][k]) for k in score_raw) < 1e-6
    main["continuous_loss"] = score_raw
    np.savez(target / "grid.npz", **full)
    checks = exact(full)
    for field in ("own", "context", "plus", "earlier"):
        assert abs(float(checks[field]) - main["loss"][field]) < 1e-12
    for row in main["thresholds"]:
        i = row["wait"]
        for f, ef in [("inc", "up"), ("inc_missing", "upall"), ("either", "both")]:
            assert abs(float(checks[ef + str(i)]) - row[f]) < 1e-12
    main["exact"] = {k: str(v) for k, v in checks.items()}
    cases["base"] = main
    cases["seven_pairs"] = assess(subset(d, d["original"]))[0]
    cases["wearer"] = assess(d, grp="cluster")[0]
    cases["merged"] = assess(d, outcome="merge")[0]
    cases["twenty"] = assess(d, outcome="wide")[0]
    cases["even_shared"] = assess(d, source="raw")[0]
    for shift in (-5, 5):
        x = panel(data, shift)
        cases["clock" + str(shift)] = assess(x)[0]
    for name, r in cases.items():
        summary(name, r)
    print("threshold, rows, hits, starts, added MSE saving, best positive, full, ungraded best")
    for r in main["thresholds"]:
        print(
            r["wait"],
            r["n"],
            r["hits"],
            r["hit_starts"],
            *[f"{r[k]:.9f}" for k in ("gain", "inc", "either", "inc_missing")],
        )
    print("blocks", main["hits_by_day"])
    (target / "grid.json").write_text(json.dumps(cases, indent=1, allow_nan=False) + "\n")
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise ValueError("enable assertions")
    run(*sys.argv[1:])
