"""The pass rule of PLAN.md, and what it does on made-up studies.  python -P rule.py power"""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent; sys.path[:0] = [str(H)]
import numpy as np
DAYS = ["2018-05-23", "2022-07-09", "2023-03-10", "2023-03-13", "2023-03-15"]
def share(A, B, days):
    """arm less control in one seed, every click counts the same; A, B: rows (day, marked, found with luck off)"""
    f = lambda R: sum(r[2] for r in R if r[0] in days) / sum(r[1] for r in R if r[0] in days); return f(A) - f(B)
def marks(own, same):
    """own, same: [(arm rows, control rows)] for seeds 1 and 2, at each network's own strict cut and at the control's number of reports"""
    g = [share(a, c, DAYS) for a, c in own]; left = [np.mean([share(a, c, [d for d in DAYS if d != x]) for a, c in own]) for x in DAYS]; s = [share(a, c, DAYS) for a, c in same]
    return dict(m1=bool(np.mean(g) >= .05 and min(g) > 0), m2=bool(min(left) > 0), m3=bool(np.mean(s) >= -.02)), dict(gain=g, left=left, same=s)
def rows(n, cut):
    import read as R; return [(a[0], a[2], a[2] * (a[3] / a[2] - a[4]) / (1 - a[4])) for a in R.count(n, cut)]
def power():
    import read as R; sys.path[:0] = [str(H.parents[2] / "five-questions")]; from five_questions import try_rule, remarks
    R.CUT.update(planted1=(.77, .9955), planted2=(.77, .9963)); old = {n: rows(n, R.CUT[n][1]) for n in ("control1", "control2", "planted1", "planted2")}; tot = {n: sum(r[2] for r in v) / sum(r[1] for r in v) for n, v in old.items()}; print("found, strict:", {k: round(v, 3) for k, v in tot.items()})
    for a, b in (("control2", "control1"), ("planted1", "control1"), ("planted2", "control2"), ("planted2", "planted1")): print(f"  {a} less {b}: {share(old[a], old[b], DAYS):+.3f}", {d[5:]: round(share(old[a], old[b], [d]), 2) for d in DAYS})
    sd = float(np.std(list(tot.values()), ddof=1)); base = np.array([[r[2] / r[1] for r in old[n]] for n in ("control1", "control2")]); n = np.array([r[1] for r in old["control1"]]); day = [r[0] for r in old["control1"]]; print("training luck of one network, sd", round(sd, 3))
    def study(effect, perfect=False, same=0.):
        def make(rng):
            g = np.random.default_rng(rng.getrandbits(32)); out = []; sm = []; pick = np.concatenate([g.choice(i, len(i)) for d in DAYS for i in [np.flatnonzero(np.array(day) == d)]]); dd = {d: g.normal(0, .5 * effect) for d in DAYS}
            for k in (0, 1):
                m = n[pick]; p0 = np.clip(base[k][pick] + g.normal(0, sd), .02, .99); e = np.array([effect + dd[day[i]] for i in pick]) + g.normal(0, sd) + g.normal(0, .05, len(pick)); p1 = np.ones(len(pick)) if perfect else np.clip(p0 + e, .02, .99)
                f = lambda p: [(day[i], a, float(g.binomial(a, q))) for i, a, q in zip(pick, m, p)]; out.append((f(p1), f(p0))); sm.append((f(np.ones(len(pick)) if perfect else np.clip(p0 + same + (e - effect), .02, .99)), f(p0)))
            return out, sm
        return make
    W = {"perfect": study(.1, True), "nothing": study(0.), "real": study(.10, same=.03)} | {f"real {e}": study(e, same=e / 3) for e in (.04, .07, .15)}
    q = try_rule(lambda s: all(marks(*s)[0].values()), W, 2000); [print(f"  {k}: passes {v[0]:.3f} ({v[1]:.3f} to {v[2]:.3f})") for k, v in q.items()]; print(remarks(q))
if __name__ == "__main__": power()
