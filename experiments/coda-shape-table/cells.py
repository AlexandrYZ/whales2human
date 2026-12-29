"""Every cell of plan.md. python3 cells.py FOLDER_OF_TABLES scores.json     (about 10 minutes, NumPy)
scores.json: for each cell the scores of every date in the three readings, and of every date and group. words.py turns it into cells.csv"""
import collections, json, sys
import numpy as np
import engine as E, tables as T

B, LEAST, DATES = 400, 6, 8
ONLY = False                                                                   # rule.py again: only duration with ratios, shares and unevenness, 3 times as fast
KEEP = None                                                                    # rule.py family: a dict here collects every draw of the controls
STEP = lambda m: [f"gap {k + 1} / gap {k}" for k in range(1, m)]
LEVELS = ["last gap / first gap", "edge gaps / inner gaps", "second half / first half"]
FIXED = LEVELS + ["share of first gap", "share of last gap", "unevenness", "unevenness of inner gaps", "longest gap / shortest gap"]
CLICKS = ["duration", "mean gap", "first gap", "last gap", "share of first gap", "share of last gap", "unevenness", "unevenness of inner gaps", "middle spread / median gap", "longest gap / shortest gap"]
LONG = ["mean gap", "first gap", "last gap", "share of first gap", "share of last gap", "last minus first share", "unevenness", "unevenness of inner gaps", "middle spread / median gap", "longest gap / shortest gap", "mean step", "last gap / gap before",
        "part of first gap", "part of last gap"]                               # the last two: note of 29 December in plan.md
ANY = ["mean step", "second half / first half", "last gap / first gap", "edge gaps / inner gaps", "last gap / gap before"]
SPREAD = {"SD of IPI": lambda a: a.std(-1), "SD / mean of IPI": lambda a: a.std(-1) / a.mean(-1), "range of IPI": lambda a: a.max(-1) - a.min(-1)}
IPI = [("clicks", "mean IPI"), ("duration", "mean IPI"), ("first gap", "mean IPI"), ("last gap", "mean IPI"), ("mean gap", "mean IPI"), ("duration", "median IPI"), ("mean gap", "median IPI"), *((x, s) for s in SPREAD for x in ("clicks", "duration")), ("duration", "last minus first IPI")]
PEAKS = {"first peak": lambda x: x["mean_pk1"], "second peak": lambda x: x["mean_pk2"], "second minus first peak": lambda x: None if None in (x["mean_pk1"], x["mean_pk2"]) else x["mean_pk2"] - x["mean_pk1"], "spread of first peak": lambda x: x["meandist_pk1"],
         "spread of second peak": lambda x: x["meandist_pk2"], "drift of first peak": lambda x: x["meandiff_pk1"], "share of other vowel": lambda x: x["mismatchpct"], "vowel": lambda x: {"a": 1.0, "i": 0.0}.get(x["vowel"])}


def fits(name, m): return m >= (E.SHAPES[name][0] if name in E.SHAPES else 1)


def part(name, G): return E.measure("share of" + name[7:], G) / G.shape[-2] if name.startswith("part of") else E.measure(name, G)


def average(a): return np.nanmean(a, 0) if len(a) else a


def fixed(G, rng):
    """One date, one number of clicks. G [gaps, codas]. {(kind, a, b): (reading 1, arithmetic)}"""
    m, n = G.shape; shape = [x for x in STEP(m) + FIXED if fits(x, m)] if m > 2 else ["gap 2 / gap 1", "unevenness"]; out = {}; d = G.sum(0)
    raw = E.rho(d, np.stack([E.measure(x, G) for x in shape])); Y = E.deal(G, B, rng); made = E.rho(Y.sum(-2)[:, None], np.stack([E.measure(x, Y) for x in shape], 1))
    for x, r, a in zip(shape, raw, average(made)): out["rho", "duration", x] = r, a
    if ONLY: return out
    Y = E.deal(G, B, rng, False); gap = E.rho(Y.sum(-2)[:, None], Y)
    for k, (r, a) in enumerate(zip(E.rho(d, G), average(gap)), 1): out["rho", "duration", f"gap {k}"] = r, a
    if KEEP is not None:
        names = shape + [f"gap {k}" for k in range(1, m + 1)]; free = E.rho(E.shuffled(d[None], B, rng), np.concatenate([np.stack([E.measure(x, G) for x in shape]), G]))
        for i, x in enumerate(names): KEEP["dealt", "duration", x] = np.concatenate([made, gap], 1)[:, i]; KEEP["free", "duration", x] = free[:, i]
        for i in range(m):
            for j in range(i): KEEP["zero", f"gap {j + 1}", f"gap {i + 1}"] = E.rho(Y[:, j], Y[:, i])
    R = E.ranks(G); C = R @ R.T; s = np.sqrt(np.diag(C))
    for i in range(m):
        for j in range(i): out["rho", f"gap {j + 1}", f"gap {i + 1}"] = (C[i, j] / s[i] / s[j] if s[i] > 0 and s[j] > 0 else np.nan), 0.0
    return out | levels({m: G}, [x for x in STEP(m) + (LEVELS if m > 2 else []) if fits(x, m)], rng)


def levels(by, names, rng):
    """by: {gaps: array [gaps, codas]}. Mean over the codas, and the same with the gaps of each coda in random order"""
    out = {}; mixed = {m: np.take_along_axis(np.broadcast_to(G, (B, *G.shape)), rng.random((B, *G.shape)).argsort(1), 1) for m, G in by.items()}
    for x in names:
        q = [m for m in by if fits(x, m)]
        if sum(by[m].shape[1] for m in q) < LEAST: continue
        a = 0.0 if x not in ("edge gaps / inner gaps", "second half / first half") else float(np.concatenate([part(x, mixed[m]) for m in q], -1).mean())
        out["level", x, ""] = float(np.concatenate([part(x, by[m]) for m in q]).mean()), a
        if KEEP is not None: KEEP["zero", "level", x] = np.concatenate([part(x, mixed[m]) for m in q], -1).mean(-1)
    return out


def anylength(codas, rng, clicks=True, level=True):
    """One date (or one type of it), codas of 4 clicks or more. codas: list of gap tuples"""
    by = collections.defaultdict(list); out = {}
    for g in codas:
        if len(g) >= 3: by[len(g)].append(g)
    by = {m: np.array(v).T for m, v in sorted(by.items())}
    if level and by and not ONLY: out |= levels(by, ANY, rng)
    two = {m: G for m, G in by.items() if G.shape[1] >= 4}; Y = {m: E.deal(G, B, rng) for m, G in two.items()}
    for x in LONG:
        q = [m for m in by if fits(x, m)]; q2 = [m for m in two if fits(x, m)]
        if sum(by[m].shape[1] for m in q) < LEAST: continue
        f = lambda A, k: (np.concatenate([A[m].sum(-2) for m in k], -1), np.concatenate([part(x, A[m]) for m in k], -1)); r = float(E.rho(*f(by, q)))
        if sum(two[m].shape[1] for m in q2) >= LEAST: out["rho", "duration", x] = r, r - (float(E.rho(*f(two, q2))) - float(np.nanmean(E.rho(*f(Y, q2)))))
        else: out["rho", "duration", x] = r, np.nan
        if KEEP is not None:
            if sum(two[m].shape[1] for m in q2) >= LEAST: KEEP["dealt", "duration", x] = E.rho(*f(Y, q2))
            KEEP["free", "duration", x] = E.rho(E.shuffled(f(by, q)[0][None], B, rng)[:, 0], f(by, q)[1])
    if clicks and len(by) > 1 and not ONLY:
        L = {m: np.log(G) for m, G in by.items()}; pace = np.concatenate([a.mean(0) for a in L.values()]); dev = np.concatenate([((a - a.mean(0)) * np.sqrt(m / (m - 1))).T.ravel() for m, a in L.items()])
        P = np.take_along_axis(np.broadcast_to(pace, (B, len(pace))), rng.random((B, len(pace))).argsort(-1), -1); D = np.take_along_axis(np.broadcast_to(dev, (B, len(dev))), rng.random((B, len(dev))).argsort(-1), -1); M = {}; i = j = 0
        for m, a in L.items(): n = a.shape[1]; M[m] = np.exp(P[:, None, i:i + n] + D[:, j:j + n * m].reshape(B, n, m).swapaxes(1, 2)); i += n; j += n * m
        for x in CLICKS:
            q = [m for m in by if fits(x, m)]
            if len(q) < 2 or sum(by[m].shape[1] for m in q) < LEAST: continue
            c = np.concatenate([np.full(by[m].shape[1], m + 1.0) for m in q]); y = np.concatenate([part(x, by[m]) for m in q]); made = E.rho(c, np.concatenate([part(x, M[m]) for m in q], -1)); out["rho", "clicks", x] = float(E.rho(c, y)), float(np.nanmean(made))
            if KEEP is not None: KEEP["dealt", "clicks", x] = made; KEEP["free", "clicks", x] = E.rho(E.shuffled(c[None], B, rng)[:, 0], y)
    return out


def plain(c, name):
    if name == "clicks": return len(c.gaps) + 1.0
    if name == "duration": return sum(c.gaps)
    if name == "mean gap": return sum(c.gaps) / len(c.gaps)
    if name in ("first gap", "last gap"): return c.gaps[0 if name[0] == "f" else -1]
    if name == "second gap": return c.gaps[1]
    if name == "type 1+1+3 against 5R1": return {"1+1+3": 1.0, "5R1": 0.0}.get(c.type)
    if name == "label of the wearer": return c.more["focal"] if c.more["focal"] in (0, 1) else None
    if name in PEAKS: return PEAKS[name](c.more)
    v = c.more["ipi"]
    if name == "mean IPI": return sum(v) / len(v) if v else None
    if name == "median IPI": return float(np.median(v)) if v else None
    if len(v) < 3: return None
    return {"last minus first IPI": lambda: v[-1] - v[0], "ln last / first IPI": lambda: float(np.log(v[-1] / v[0]))}[name]() if name not in SPREAD else float(SPREAD[name](np.array(v)))


def pairs(codas, todo, rng):
    """Measures from other columns. No common part, so arithmetic gives 0, but for the spread of pulses, measured on more or fewer clicks"""
    out = {}
    for a, b in todo:
        v = [(x, y, c) for c in codas if (x := plain(c, a)) is not None and (y := plain(c, b)) is not None] if b else [(x, 0, c) for c in codas if (x := plain(c, a)) is not None]
        if len(v) < LEAST: continue
        x, y = np.array([q[:2] for q in v], float).T
        if not b: out["level", a, ""] = float(x.mean()), 0.0; continue
        if set(x) <= {0.0, 1.0} and min((x == 0).sum(), (x == 1).sum()) < 3: continue
        z = 0.0
        if b in SPREAD:
            P = [np.array(c.more["ipi"]) for *_, c in v]; o = np.argsort([len(p) for p in P], kind="stable"); dev = np.concatenate([(P[i] - P[i].mean()) * np.sqrt(len(P[i]) / (len(P[i]) - 1)) for i in o]); D = np.take_along_axis(np.broadcast_to(dev, (B, len(dev))), rng.random((B, len(dev))).argsort(-1), -1)
            Y = np.empty((B, len(P))); j = 0
            for i in o: n = len(P[i]); Y[:, i] = SPREAD[b](D[:, j:j + n] + P[i].mean()); j += n
            z = float(np.nanmean(E.rho(x, Y)))
        out["rho", a, b] = float(E.rho(x, y)), z
        if KEEP is not None: KEEP["zero", a, b] = E.rho(E.shuffled(x[None], B, rng)[:, 0], y)
    return out


def score(rows, filt, todo, rng):
    """All cells of one table and filter for a list of codas of one date"""
    if filt == "4+ clicks": return anylength([c.gaps for c in rows], rng)
    if filt == "all": return pairs(rows, todo, rng)
    return fixed(np.array([c.gaps for c in rows]).T, rng)


def inside(rows, filt, todo, rng):
    """Mean over the types of the date with 6 codas or more: reading 1, arithmetic"""
    by = collections.defaultdict(list); S = collections.defaultdict(list)
    for c in rows:
        if c.type: by[c.type].append(c)
    for v in by.values():
        if len(v) < LEAST: continue
        r = anylength([c.gaps for c in v], rng, clicks=False) if filt == "4+ clicks" else score(v, filt, [t for t in todo if t[0] not in ("type 1+1+3 against 5R1", "clicks")], rng)
        for k, x in r.items():
            if not np.isnan(x).any(): S[k].append(x)
    return {k: tuple(np.mean(v, 0)) for k, v in S.items()}


def filters(table, rows):
    """[(filter, codas, pairs of other columns)]"""
    out = [(f"{n} clicks", [c for c in rows if len(c.gaps) == n - 1], []) for n in range(3, 11)]
    if table == "S01": out += [(t, [c for c in rows if c.type == t and len(c.gaps) == 4], []) for t in ("1+1+3", "5R1")] + [("all", [c for c in rows if len(c.gaps) == 4], [("type 1+1+3 against 5R1", "duration")])]
    out.append(("4+ clicks", [c for c in rows if len(c.gaps) >= 3], []))
    if table == "S19A": out.append(("all", rows, IPI + [("label of the wearer", x) for x in ("duration", "clicks", "mean gap")] + [("ln last / first IPI", "")]))
    if table == "S03": out.append(("all", rows, [(x, p) for p in PEAKS if p != "vowel" for x in ("clicks", "duration", "first gap", "second gap", "last gap", "mean gap")] + [("first peak", "second peak")] + [("vowel", x) for x in ("duration", "clicks", "first gap", "mean gap", "spread of first peak")]))
    return out


def run(table, rows, rng, groups=True, types=True):
    """{cell: {"d": {date: [r1, a1, r3, a3]}, "g": {group: {date: [r1, a1]}}}}"""
    out = {}
    for filt, sel, todo in filters(table, rows):
        by = collections.defaultdict(list)
        for c in sel: by[c.date].append(c)
        for d, v in sorted(by.items()):
            if len(v) < LEAST: continue
            r = score(v, filt, todo, rng); t = inside(v, filt, todo, rng) if types and table != "S03" and filt not in ("1+1+3", "5R1") else {}
            for k, x in r.items():
                if not np.isnan(x[0]): out.setdefault((table, filt, *k), {"d": {}, "g": {}})["d"][d] = [*x, *t.get(k, (np.nan, np.nan))]
            if groups and v[0].place:
                q = collections.defaultdict(list)
                for c in v: q[c.place].append(c)
                for g, w in q.items():
                    if g in ("", "UNK", "ZZZ") or len(w) < LEAST: continue
                    for k, x in (r if len(w) == len(v) else score(w, filt, todo, rng)).items():
                        if not np.isnan(x).any(): out.setdefault((table, filt, *k), {"d": {}, "g": {}})["g"].setdefault(g, {})[d] = list(x)
    return {k: v for k, v in out.items() if len(v["d"]) >= DATES}


if __name__ == "__main__":
    import time, warnings; warnings.simplefilter("ignore"); out = {}; block = {}
    for table in T.FILES:
        rows = T.load(table, sys.argv[1]); t0 = time.time(); clean = [c for c in rows if not c.more.get("coarse")]
        block[table] = {c.date: f"{c.more.get('loc', c.place if table == 'S782M' else '')} {c.date[:4]}" for c in rows}
        for name, sel in ((table, clean), *([(table + " with the coarse days", rows)] if table == "S02" else [])):
            r = run(table, sel, np.random.default_rng([20261229, sum(map(ord, name))]), groups=name == table); print(name, len(sel), "codas", len(r), "cells", round(time.time() - t0), "s", flush=True)
            for k, v in r.items(): out[" | ".join((name, *k[1:]))] = v
    json.dump({"cells": out, "blocks": block}, open(sys.argv[2], "w"), default=float)
