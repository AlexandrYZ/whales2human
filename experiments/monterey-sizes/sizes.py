"""Do fast and slow clicking sperm whales come to Monterey in the same season? The plan is in plan.md

    python3 sizes.py plant TABLES IN OUT.csv [PROCESSES]   trains laid into every day: are they found as well in winter as in summer? Looks at no train of the sound
    python3 sizes.py count TABLES IN [PROCESSES]           the count, once. Writes days.csv

TABLES is the folder data/BLED of github.com/woestreich/cachalot_seasonal, commit 3b83f194c4, IN the folder with their presence.csv
"""

import pathlib
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import monterey_pace as m  # noqa: E402  the finder of trains of T-1651, unchanged

FAST, SLOW = 0.6, 0.8  # s, the borders of the paper: females and juveniles below, adult males above
WINTER = (11, 12, 1, 2, 3, 4)
PLANTS, CLICKS, STEP, LOST = 4, 30, 0.025, 0.05  # trains of each kind for a day, their clicks, change of the distance from click to click, clicks lost


def days(folder, all_years=False):
    """Every table but those of 2016, which were made with other settings"""
    return [f for f in sorted(folder.rglob("MARS-*.txt")) if all_years or f.name[5:9] != "2016"]


def name(f):
    return f"{f.name[5:9]}-{f.name[9:11]}-{f.name[11:13]}"


def found(t):
    """Trains that count: 20 clicks or more, even, alone, and no machine. Begin, end and median distance"""
    r = m.table(t, m.trains(t))
    return r[m.good(r) & ~m.machines(r)][:, [0, 1, 3]]


def one_count(f):
    r = found(m.load(f))
    fast, slow = int((r[:, 2] < FAST).sum()), int((r[:, 2] > SLOW).sum())
    return name(f), fast, len(r) - fast - slow, slow


def one_plant(f):
    """One train at a time, so that they do not meet. Found: a train that counts, at the same time and within 5% of the pace"""
    t = m.load(f)
    r = np.random.default_rng([1224, int(f.name[5:13])])
    out = [name(f)]
    for low, high in ((0.45, FAST), (SLOW, 1.2)):
        seen = 0
        for _ in range(PLANTS):
            pace = r.uniform(low, high)
            x = r.uniform(0, 86300) + np.cumsum(pace * np.exp(r.normal(0, STEP, CLICKS)))
            x = np.rint(x[r.random(CLICKS) >= LOST] / 0.001625) * 0.001625
            a, z = x[0] - 60, x[-1] + 60
            near = t[(t >= a * m.TICK) & (t <= z * m.TICK)]
            c = m.table(u := np.unique(np.r_[near, np.rint(x * m.TICK).astype(np.int64)]), m.trains(u))
            c = c[m.good(c)]
            seen += bool(((c[:, 0] < x[-1]) & (c[:, 1] > x[0]) & (np.abs(np.log(c[:, 3] / pace)) < 0.05)).any())
        out.append(seen / PLANTS)
    return tuple(out)


def halves(q, columns, winter=WINTER, summer=range(5, 11)):
    """The monthly means of winter and those of summer"""
    month = q.groupby(q.index.str[:7])[columns].mean()
    k = month.index.str[5:].astype(int)
    return month[k.isin(winter)], month[k.isin(summer)]


def limits(w, s, r, times=10000):
    """Winter over summer for each column, and the ratio of the second to the first, with 95% limits from drawing months anew"""
    a = w.to_numpy()[r.integers(0, len(w), (times, len(w)))].mean(axis=1)
    b = s.to_numpy()[r.integers(0, len(s), (times, len(s)))].mean(axis=1)
    q = np.c_[a / b, (a[:, 1] / b[:, 1]) / (a[:, 0] / b[:, 0])]
    x = w.mean().to_numpy() / s.mean().to_numpy()
    return np.r_[x, x[1] / x[0]], np.percentile(q, (2.5, 97.5), axis=0)


def verdict(low, high):
    if low[0] > 1 and low[1] > 1:
        return "both are heard on more days in winter"
    if low[1] > 1 and high[0] < 1.2:
        return "only the slow ones are heard on more days in winter"
    if low[0] > 1 and high[1] < 1.2:
        return "only the fast ones are heard on more days in winter"
    return "open"


def tell(heard, title, columns=("fast", "slow"), **season):
    w, s = halves(heard, list(columns), **season)
    x, (low, high) = limits(w, s, np.random.default_rng(1224))
    print(f"\n{title}: {len(heard)} days, {len(w)} winter and {len(s)} summer months")
    for i, c in enumerate(columns):
        print(f"   {c}: {100 * w[c].mean():.1f}% of the days in winter, {100 * s[c].mean():.1f}% in summer, {x[i]:.2f} times ({low[i]:.2f} to {high[i]:.2f})")
    print(f"   {columns[1]} over {columns[0]}: {x[2]:.2f} ({low[2]:.2f} to {high[2]:.2f})")
    return verdict(low, high)


def count(q):
    heard = q > 0
    main = heard[heard.index.str[:4] != "2016"]
    d = pd.to_datetime(main.index)
    for c in ("fast", "middle", "slow"):
        on = d[main[c]]
        print(
            f"{c}: {int(q.loc[main.index, c].sum()):,} trains on {len(on)} days in {int((np.diff(on) > np.timedelta64(2, 'D')).sum()) + 1} visits, in {main[main[c]].index.str[:7].nunique()} of {main.index.str[:7].nunique()} months"
        )
    print("days with fast and slow trains:", int((main.fast & main.slow).sum()))
    print("BY THE RULE:", tell(main, "Main"))
    tell(main, "The middle beside the slow", ("middle", "slow"))
    tell(main, "December to March against June to September", winter=(12, 1, 2, 3), summer=(6, 7, 8, 9))
    tell(heard, "With 2016 as published")
    k = main.index.str[5:7].astype(int)
    year = main.index.str[:4].astype(int) + (k >= 5)  # May to April
    print("\nMay to April, share of days with fast and slow trains in winter and in summer")
    for y, g in main.groupby(year):
        w = g.index.str[5:7].astype(int).isin(WINTER)
        if w.sum() > 100 and (~w).sum() > 100:
            print(f"   {y - 1}/{y % 100}: fast {100 * g[w].fast.mean():.0f} and {100 * g[~w].fast.mean():.0f}%, slow {100 * g[w].slow.mean():.0f} and {100 * g[~w].slow.mean():.0f}%")


if __name__ == "__main__":
    step, folder, inputs = sys.argv[1], pathlib.Path(sys.argv[2]), pathlib.Path(sys.argv[3])
    last = sys.argv[-1]
    with Pool(int(last) if last.isdigit() else 4) as pool:
        if step == "plant":
            q = pd.DataFrame(pool.imap(one_plant, days(folder), chunksize=10), columns=["date", "fast", "slow"]).set_index("date")
            q.to_csv(sys.argv[4])
            w, s = halves(q, ["fast", "slow"])
            print(len(q), "days. Laid trains found, winter and summer: fast", w.fast.mean().round(3), s.fast.mean().round(3), "slow", w.slow.mean().round(3), s.slow.mean().round(3))
            x, (low, high) = limits(w, s, np.random.default_rng(1))
            print("winter over summer: fast %.3f (%.3f to %.3f), slow %.3f (%.3f to %.3f), slow over fast %.3f (%.3f to %.3f)" % tuple(np.c_[x, low, high].ravel()))
        else:
            q = pd.DataFrame(pool.imap(one_count, days(folder, all_years=True), chunksize=10), columns=["date", "fast", "middle", "slow"]).set_index("date")
            assert set(q.index) == set(pd.read_csv(inputs / "presence.csv").date)
            q.to_csv(HERE / "days.csv")
            count(q)
