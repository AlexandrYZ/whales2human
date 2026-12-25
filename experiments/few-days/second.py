"""A second look at the results that change: leave out each day (or encounter) in turn (jackknife) and use the t distribution. No redraws, no helper.

  python3 second.py S19A.csv S01.csv        S19A.csv is dswp-2014-2016-retagged-maor-2025.csv, S01.csv is sperm-whale-dialogues.csv

Start it in the root of the checkout of main that was audited."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
from scipy.stats import t as student


def module(path):
    sys.path.insert(0, str(Path(path).parent))
    spec = importlib.util.spec_from_file_location(Path(path).stem + "_", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def band(f, days):
    """The value on all days and its 95% range, from the values without each day."""
    days, all_days = list(days), f(list(days))
    out = np.array([f([e for e in days if e != d]) for d in days])
    n = len(days)
    half = student.ppf(.975, n - 1) * np.sqrt((n - 1) / n * ((out - out.mean()) ** 2).sum())
    return f"{all_days:+.3f} ({all_days - half:+.3f} to {all_days + half:+.3f}), {n} units"


news = module("experiments/tempo-news/score.py")
pairs = news.pairs(news.load(sys.argv[1])[1])[0]
part = {arm: news.moments([p for p in pairs if p["arm"] == arm]) for arm in ("heard", "deaf")}
days = sorted(set(part["heard"]) | set(part["deaf"]))
print("T-2332, tempo heard in full           ", band(lambda k: news.slope(part["heard"], k), days))
print("T-2332, tempo that cannot be heard    ", band(lambda k: news.slope(part["deaf"], k), days))
print("T-2332, difference                    ", band(lambda k: news.slope(part["heard"], k) - news.slope(part["deaf"], k), days))

bound = module("experiments/rubato_bound.py")
rows = bound.opportunities(bound.load(Path(sys.argv[2])))[0]
days = sorted({r["date"] for r in rows})
print("T-34, following, as marked            ", band(lambda k: bound.fit([r for r in rows if r["date"] in k])[2], days))
for share in (.2, .25, .3, .35, .4, .5):
    for r in rows:
        r["planted"] = r["y"] + share * (r["h"] - r["y"])
    print(f"T-34, {share:.0%} following planted          ", band(lambda k: bound.fit([r for r in rows if r["date"] in k], "planted")[2], days))

turns = module("experiments/unseen-turns/check.py")
kept = {}
turns.spread = lambda units, make, *_: (kept.update(units=units, make=make), (0, 0))[1]        # keep the sums per encounter, skip the redraws
turns.shared([(turns.read(n), step, lags) for n, step, lags in turns.TABLES])
units, ratio = kept["units"], kept["make"]
for name, f in (("ratio", ratio), ("log of the ratio", lambda s: np.log(ratio(s)))):
    print(f"T-2229, first score, {name:22s}", band(lambda k: f([sum(units[u][i] for u in k) for i in range(4)]), sorted(units)))

windows = module("experiments/tempo-agreement-windows/score.py")


def by_day(rows, vals, _, records):
    """step of every day, for the t range"""
    out = {}
    for day, _, i, near, far in records:
        out.setdefault(day, []).append(np.mean([abs(vals[i] - vals[j]) for j in far]) - np.mean([abs(vals[i] - vals[j]) for j in near]))
    return {d: np.mean(v) for d, v in out.items()}


windows.score_contrast = by_day
for name, load, path in (("S01", windows.load_s01_keep_one, sys.argv[2]), ("S19A", windows.load_s19a_keep_one, sys.argv[1])):
    steps = windows.analyze_corpus(name, *load(Path(path)))
    for what in ("W_0_5", "W_5_10", "W_10_15", "W_5_15"):
        v = steps[what] if what in steps else steps["contrasts"][what]
        print(f"T-2068, {name:4s} {what[2:].replace('_', ' to '):8s} s against > 15 s  ", band(lambda k: np.mean([v[d] for d in k]), sorted(v)))
