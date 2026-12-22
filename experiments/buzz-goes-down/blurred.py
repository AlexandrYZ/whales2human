"""After the score: power when the estimated moment of leaving is wrong by up to some minutes, one error for each rest. blurred.py clall.txt"""
import sys

import numpy as np

import buzz_goes_down as m

tags, rng = m.load(sys.argv[1]), np.random.default_rng(3)
T = m.table(tags)
X, y = m.own(T), np.concatenate([p["y"] for p in T])
base = m.logistic(X, y)[1]
rest = [np.cumsum(np.r_[0, np.diff(p["m"]) != 1]) for p in T]
for wrong in (0, 1, 2, 3):
    for odds in (1.4, 1.74):
        hit = []
        for _ in range(120):
            s = m.slides(T, rng)
            x = []
            for i, p in enumerate(T):                       # the whale reacts to buzzes at the true time, we look `e` minutes off
                e = rng.integers(-wrong, wrong + 1, rest[i].max() + 1)[rest[i]]
                x.append(m.cue(dict(p, m=p["m"] + e), s[i])[0])
            x = np.concatenate(x)
            new = (rng.random(len(y)) < np.clip(base * odds ** (x - x.mean()), 0, .95)).astype(float)
            real = m.slope(T, X, new, s)[1]
            null = [m.slope(T, X, new, [a + b for a, b in zip(s, m.slides(T, rng))])[1] for _ in range(99)]
            hit.append((1 + sum(v >= real for v in null)) / 100 <= .05)
        print(f"  times wrong by up to {wrong} min, odds x{odds}: found in {np.mean(hit):.0%}", flush=True)
