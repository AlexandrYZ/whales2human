"""After the score, no vote: how sure is "at least half of the published gain is left"?  python half.py (repository root not needed)"""
import numpy as np
import again
tables = {n: again.load(n) for n in again.SUMS}
for m in ("course", "depth", "pace"):
    sides = [again.Side(tables[n], m) for n in ("development", "test")]
    r = again.steps(*sides, *(tables[n][m][s.rows][:, None] for n, s in zip(("development", "test"), sides)))
    week = np.unique(np.asarray(sides[1].t["week"])[sides[1].scored], return_inverse=True)[1]; n = week.max() + 1
    w = np.random.default_rng(1).multinomial(n, np.full(n, 1 / n), size=10000)
    g = {k: 1 - (w @ np.bincount(week, r[k]["error"][:, 0], n)) / (w @ np.bincount(week, r[k]["square"][:, 0], n)) for k in ("G0", "G2")}
    share = again.gain(r["G2"]["error"], r["G2"]["square"])[0] / again.gain(r["G0"]["error"], r["G0"]["square"])[0]
    lost = np.percentile(g["G0"] - g["G2"], [2.5, 97.5]) * 100
    print(f"{m}: {share:.0%} of the gain is left; at least half in {(g['G2'] >= g['G0'] / 2).mean():.0%} of redraws of weeks; lost {lost[0]:+.1f} to {lost[1]:+.1f} points")
