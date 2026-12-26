"""python3 after-check.py    what an independent check by Codex (codex/place-hour-check, 47584601d0d) found, counted again here. After the score, no vote"""
import csv

import numpy as np

import elsewhere as E

D = E.Data()
SEED = 20261226


def line(name, K, places):
    o = E.interval(*D.sums(D.s, K), np.random.default_rng(SEED))
    print(f"  {name:52s} {int(K.sum() // 2):6d} pairs, {o[3]:3d} encounters: {o[0]:+.3f}, widened {o[1]:+.3f} to {o[2]:+.3f}: {E.verdict(o, D.near(D.s, places))}", flush=True)


if __name__ == "__main__":
    A, B = D.pairs("HVJW", "hour"), D.pairs("H", "any")
    print("B, Cape Hatteras, any hour, one deployment left out")
    names = {2017: "HAT2017-509", 2017.5: "HAT2018-381", 2018: "HAT2018-501", 2019: "HAT2019-378"}
    for y, n in names.items():
        k = D.year != y
        line("without " + n, B & k[:, None] & k[None], "H")
    print("A as the plan says it: two deployments of Jacksonville in 2018 are different ones")
    rec = np.array([r[1:] for r in D.rec])
    late = (D.place == "J") & (D.year == 2018) & (D.h > 24 * 290)          # JAX2018-511 begins in November 2018, JAX2018-494 ends in August
    year = np.where(late, 2018.5, D.year)
    same = D.place[:, None] == D.place[None]
    use = np.isin(D.place, list("HVJW"))
    lit = same & (year[:, None] != year[None]) & (D.gap > 24 * 30) & use[:, None] & use[None] & (D.clock <= E.HOUR)
    line("as scored", A, "HVJW")
    line("as planned", lit, "HVJW")
    print("Only days surely of sperm whales (../whale-minutes/days.csv)")
    sure = {(x["recorder"], x["day"]) for x in csv.DictReader(open("../whale-minutes/days.csv")) if x["kind"] == "sperm"}
    code = {(p, y): n for n in E.NORTH for p, y in [(n[0], 2017.5 if n == "HAT2018-381" else int(n[3:7]))] if n != "JAX2018-511"}
    who = [("JAX2018-511" if l else code[p, y]) for p, y, l in zip(D.place, D.year, late)]
    ok = np.array([(w, r[:8]) in sure for w, r in zip(who, rec)])
    for name, K, pl in (("A", A, "HVJW"), ("B", B, "H")):
        i = np.isin(D.place, list(pl))
        line(f"{name}, {ok[i].sum()} of {i.sum()} whales", K & ok[:, None] & ok[None], pl)
    import years as Y
    Q = Y.Data(Y.load())
    V = {(r, i): q[0] for r in Q.R for i, q in Q.F[r].items()}
    a, s = Q.company(V)
    W, T = Q.strangers(V, Y.VOTE)
    use = np.flatnonzero(a + W.sum(0) > 0)
    rng = np.random.default_rng(SEED)
    k = np.stack([np.bincount(q, minlength=len(a)) for q in use[rng.integers(len(use), size=(4000, len(use)))]]).astype(float)
    c, t = (k @ s) / (k @ a), np.einsum("ni,ij,nj->n", k, T, k) / np.einsum("ni,ij,nj->n", k, W, k)
    c0, t0, f = s.sum() / a.sum(), T.sum() / W.sum(), max(Y.widening(a[a > 0]), Y.widening(W.sum(0)[W.sum(0) > 0]))
    print("Blake Escarpment: whales of other years against whales of one recording, both from the same drawn encounters")
    for name, v, x in (("their share", t0 / c0, t / c), ("half of company less the strangers", c0 / 2 - t0, c / 2 - t)):
        lo, hi = np.percentile(x, [2.5, 97.5])
        print(f"  {name:36s} {v:+.3f} ({lo:+.3f} to {hi:+.3f}), widened {v - f * (v - lo):+.3f} to {v + f * (hi - v):+.3f}")
