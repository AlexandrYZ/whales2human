"""From the scores of each date to cells.csv: ranges, exact p, Holm, words, groups side by side. python3 words.py scores.json cells.csv [census.csv]     (NumPy)"""
import collections, csv, json, math, sys
import numpy as np
import engine as E

MARGIN = {"rho": 0.1, "level": 0.05}; SLACK = 0.05; LEAST = 8


def reading(v, slack):
    v = np.array(v, float); v = v[~np.isnan(v)]
    if len(v) < LEAST: return None
    m, lo, hi = E.span(v); return {"n": len(v), "mean": m, "lo": lo, "hi": hi, "p": E.beyond(v, slack), "same": float((v * m > 0).mean()), "v": v}


def own(cid): return cid.startswith("S19A") and " | all | " not in cid                     # gaps of S19A: the calls of S01 again, no part in the family


def word(r, kind, adj):
    if r is None: return ""
    return "there" if adj <= 0.05 else "little" if -MARGIN[kind] < r["lo"] and r["hi"] < MARGIN[kind] else "open"


def differ(cells):
    """p that groups with 8 dates or more do not differ, readings 1 and 2, by dealing the labels anew. Cells with the same dates share the deals"""
    sets = collections.defaultdict(list); out = {}
    for cid, c in cells.items():
        g = {k: v for k, v in c["g"].items() if len(v) >= LEAST}
        if len(g) >= 2: sets[tuple((k, d) for k in sorted(g) for d in sorted(g[k]))].append(cid)
    rng = np.random.default_rng(20261229)
    for key, ids in sets.items():
        names = sorted({k for k, _ in key}); lab = np.array([names.index(k) for k, _ in key]); size = np.bincount(lab); n = len(lab)
        V = np.array([[cells[i]["g"][k][d][0] - (cells[i]["g"][k][d][1] if j else 0) for k, d in key] for i in ids for j in (0, 1)]); V -= V.mean(1, keepdims=True); V = np.nan_to_num(V)
        stat = lambda L: sum((V @ (L == g).T) ** 2 / size[g] for g in range(len(names))); see = stat(lab[None])[:, 0]; hit = np.zeros(len(V)); done = 0; most = 20000
        while done < most:
            L = lab[rng.random((2000, n)).argsort(1)]; hit += (stat(L) >= see[:, None] - 1e-12).sum(1); done += 2000
            if done == 20000 and ((hit + 1) / 20001 < 0.002).any(): most = 200000
        for i, h in enumerate(hit): out.setdefault(ids[i // 2], []).append((h + 1) / (done + 1))
    return out


def table(data):
    cells = {k: v for k, v in data["cells"].items() if "with the coarse days" not in k}; late = {k: v for k, v in data["cells"].items() if "with the coarse days" in k}; R = {}
    def readings(cid, c):
        kind = cid.split(" | ")[2]; D = np.array(list(c["d"].values()), float); dealt = bool(np.nanmax(np.abs(D[:, 1])) > 0) if (~np.isnan(D[:, 1])).any() else True; s = SLACK if dealt and kind == "rho" else 0
        return kind, dealt, [reading(D[:, 0], 0), reading(D[:, 0] - D[:, 1], s) if dealt else None, reading(D[:, 2] - D[:, 3], s)], reading(D[:, 2], 0)
    for cid, c in cells.items(): R[cid] = readings(cid, c)
    fam = [(cid, j) for cid in R for j in range(3) if R[cid][2][j] and not own(cid)]; p = [R[c][2][j]["p"] for c, j in fam]; adj = dict(zip(fam, E.holm(p))); cut = max([x for x, a in zip(p, E.holm(p)) if a <= 0.05], default=0); N = len(fam)
    lone = {}
    for t in {c.split(" | ")[0] for c in R}: q = [(c, j) for c in R for j in range(3) if R[c][2][j] and c.split(" | ")[0] == t]; lone |= dict(zip(q, E.holm([R[c][2][j]["p"] for c, j in q])))
    dif = differ(cells); dk = [(c, j) for c in dif for j in (0, 1) if not own(c) and not (j and not R[c][1])]; da = dict(zip(dk, E.holm([dif[c][j] for c, j in dk]))); rows = []
    f = lambda x, k=3: "" if x is None or (isinstance(x, float) and math.isnan(x)) else (f"{x:+.{k}f}" if k == 3 else f"{x:.2g}")
    for cid, (kind, dealt, r, t1) in R.items():
        t, filt, _, a, b = [x.strip() for x in cid.split(" | ")]; W = [word(r[j], kind, adj.get((cid, j), 2.0 if own(cid) else 1)) for j in range(3)]
        if own(cid): W = [word(r[j], kind, 0 if r[j] and r[j]["p"] <= cut else 1) for j in range(3)]
        two = r[1] or r[0]; w2 = W[1] or W[0]; q = {"table": t, "codas": filt, "kind": {"rho": "relation", "level": "level"}[kind], "measure_a": a, "measure_b": b, "dates": r[0]["n"]}
        for j, k in enumerate(("as_it_is", "beyond", "in_type")):
            x = r[j]; q |= {k: f(x["mean"]) if x else "", k + "_low": f(x["lo"]) if x else "", k + "_high": f(x["hi"]) if x else "", k + "_p": f(x["p"], 2) if x else "", k + "_word": W[j]}
            if not j: q["arithmetic"] = f(r[0]["mean"] - two["mean"]) if dealt else "0"
        q |= {"in_type_dates": r[2]["n"] if r[2] else "", "in_type_before_arithmetic": f(t1["mean"]) if t1 else "", "same_sign_dates": f"{two['same']:.2f}",
              "holds": "yes" if w2 == W[2] == "there" and two["mean"] * r[2]["mean"] > 0 else "no" if r[2] else "no types" if t == "S03" else "one type" if filt in ("1+1+3", "5R1") else "", "small": "yes" if any(w == "there" and -MARGIN[kind] < x["lo"] and x["hi"] < MARGIN[kind] for w, x in zip(W, r) if x) else "",
              "cannot": "yes" if 2.0 ** (1 - r[0]["n"]) > 0.05 / N else "", "there_in_own_table": "/".join("yes" if lone.get((cid, j), 1) <= 0.05 else "no" if r[j] else "-" for j in range(3)), "family": "no" if own(cid) else "yes"}
        G = {k: v for k, v in cells[cid]["g"].items() if len(v) >= LEAST}; bw = lambda j: "; ".join(f"{k} {np.mean([x[0] - (x[1] if j else 0) for x in v.values()]):+.2f} ({len(v)})" for k, v in sorted(G.items(), key=lambda z: -len(z[1])))
        q |= {"groups_as_it_is": bw(0), "groups_beyond": bw(1) if dealt else "", "groups_differ_p": f(dif[cid][0], 2) if cid in dif else "", "groups_differ": ("yes" if da.get((cid, 0), 1) <= 0.05 else "not shown") if cid in dif else "",
              "groups_differ_beyond_p": f(dif[cid][1], 2) if cid in dif and dealt else "", "groups_differ_beyond": ("yes" if da.get((cid, 1), 1) <= 0.05 else "not shown") if cid in dif and dealt else ""}
        z = late.get(cid.replace("S02 |", "S02 with the coarse days |")) if t == "S02" else None
        if z: y = readings(cid, z)[2]; q |= {"with_coarse_days": "/".join(f(x["mean"]) if x else "-" for x in y), "with_coarse_words": "/".join(word(x, kind, 0 if x["p"] <= cut else 1) if x else "-" for x in y)}
        bl = data["blocks"][t]; D = collections.defaultdict(list)
        for d, x in cells[cid]["d"].items(): D[bl.get(d, d)].append(x[0] - (x[1] if dealt else 0))
        e = [np.nanmean(v) for v in D.values() if not np.isnan(v).all()]; q |= {"blocks": len(e), "blocks_p": f(E.beyond(e, SLACK if dealt and kind == "rho" else 0), 2)}; rows.append(q)
    return rows, N, cut


if __name__ == "__main__":
    rows, N, cut = table(json.load(open(sys.argv[1])))
    if len(sys.argv) > 3:
        by = collections.defaultdict(list)
        for r in csv.DictReader(open(sys.argv[3])):
            if r["cell"]: by[r["cell"]].append(r["pr"])
        for q in rows: q["pull_requests"] = " ".join("#" + x for x in by[" | ".join((q["table"], q["codas"], q["measure_a"], q["measure_b"])).strip(" |")])
    keys = list(dict.fromkeys(k for q in rows for k in q)); w = csv.DictWriter(open(sys.argv[2], "w", newline=""), keys, lineterminator="\n"); w.writeheader(); w.writerows(rows)
    c = collections.Counter(); print(len(rows), "cells;", N, "tests in the family; largest p that passes Holm:", f"{cut:.2g}")
    for k in ("as_it_is_word", "beyond_word", "in_type_word", "holds", "small", "cannot", "groups_differ", "groups_differ_beyond"):
        for kind in ("relation", "level"): print(f"  {k:22s} {kind:9s}", dict(collections.Counter(q[k] for q in rows if q["kind"] == kind and q["family"] == "yes")))
