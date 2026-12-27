"""How many runs of dates with whales in company does the course test of ../adeon/far.py need? From the pairs of our earlier seasons, before any sound of the box arrays.

    python3 runs_needed.py            # runs-needed.txt, a minute

A run: dates in a row with pairs at one recorder. n runs are drawn from one earlier group with replacement and scored as in far.py. Two ways to judge the score:
the drift of every whale is turned round or not at random, which keeps who was heard with whom, and the 95% interval from drawing runs again.
Wrongly: the same after such turning, so that whales share nothing."""
import datetime as dt
import sys
from pathlib import Path

import numpy as np

A = Path(__file__).resolve().parents[1] / "adeon"
sys.path.insert(0, str(A))
import far  # noqa: E402

GROUPS = {}
for season in ("far-first-test", "far-test", "far-development"):
    files = far.read(str(A / f"{season}.csv.gz"))[0]
    for (rec, day), whales in files.items():
        GROUPS.setdefault(day[:3], {})[(season + " " + rec, season + " " + rec.split(".")[0] + " " + day)] = whales
rng = np.random.default_rng(1)


def pairs(files):
    """per run of dates: [cos z z of each pair, number of the first whale, of the second]"""
    out = {}
    for (rec, day), whales in files.items():
        for i in range(len(whales)):
            for j in range(i):
                _, x = far.pairs({(rec, day): [whales[i], whales[j]]})
                for c, a, b, *_ in x:
                    out.setdefault((day[:-8], dt.date(int(day[-8:-4]), int(day[-4:-2]), int(day[-2:])).toordinal()), []).append((c * a * b, (rec, i), (rec, j)))
    group, last = [], None
    for k in sorted(out):
        if last is None or k[0] != last[0] or k[1] > last[1] + 1:
            group.append([])
        group[-1] += out[k]
        last = k
    done = []
    for g in group:
        who = {w: n for n, w in enumerate(sorted({w for p in g for w in p[1:]}))}
        done.append((np.array([p[0] for p in g]), np.array([who[p[1]] for p in g]), np.array([who[p[2]] for p in g]), len(who)))
    return done


def turned(g, n):
    """n sums of a run with the drift of every whale turned round or not at random"""
    y, a, b, w = g
    s = rng.choice([-1.0, 1.0], (n, w))
    return (s[:, a] * s[:, b]) @ y


def passed(R, n, shared, tries=1000, reps=1000):
    """how often are the real sums above 97.5% of the turned ones, and how often the lower end of the resampled interval above 0"""
    pool = [turned(g, 4000) for g in R]
    real, size = np.array([g[0].sum() for g in R]), np.array([abs(g[0]).sum() for g in R])
    exact = interval = 0
    for _ in range(tries):
        k = rng.integers(len(R), size=n)
        x = real[k] if shared else np.array([pool[i][rng.integers(4000)] for i in k])
        exact += (sum(pool[i][rng.integers(4000, size=reps)] for i in k) >= x.sum()).mean() < 0.025
        b = rng.integers(n, size=(reps, n))
        interval += np.percentile(x[b].sum(1) / np.maximum(size[k][b].sum(1), 1e-9), 2.5) > 0
    return exact / tries, interval / tries


for name, sites in (("Cape Hatteras", ["hat"]), ("Virginia canyons", ["vac"]), ("all shallow landers", list(GROUPS))):
    R = pairs({k: v for s in sites for k, v in GROUPS[s].items()})
    print(f"{name}: {len(R)} runs of dates, {sum(len(g[0]) for g in R)} pairs, score {sum(g[0].sum() for g in R) / sum(abs(g[0]).sum() for g in R):+.2f}")
    for n in (5, 8, 12, 16, 20, 30, 45):
        a, b = passed(R, n, True), passed(R, n, False)
        print(f"   {n:2d} runs: turned whales pass in {a[0]:.0%}, wrongly in {b[0]:.1%}   | resampled interval {a[1]:.0%}, wrongly {b[1]:.1%}", flush=True)
