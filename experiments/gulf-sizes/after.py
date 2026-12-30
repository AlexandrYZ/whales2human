"""Looked at after the count, so no test: what is behind the shorter spacings, and what they hang on

python3 after.py > after.txt
"""

import numpy as np
import pandas as pd

import sizes

CLASSES = {"under 5 ms": (sizes.spacings.LONG, 5), "5 to 6.5 ms": (5, 6.5), "over 6.5 ms": (6.5, 9)}
PERIODS = {"April and May": (4, 5), "June and July": (6, 7), "August and September": (8, 9), "October": (10,), "November and December": (11, 12)}


def both(k):
    out = []
    for c in sizes.READINGS:
        d, low, _ = sizes.together(sizes.read(k, c))
        out.append(f"{d:+.2f} ms, {100 * low:.1f}% of the turns" if np.isfinite(d) else "too few weeks")
    return " | ".join(out)


def main():
    k = sizes.tracks()
    k["month"] = k.recording.str[4:6].astype(int)
    noise = pd.concat([pd.read_csv(sizes.HERE.parent / "whale-minutes/recordings" / f"{r}.csv.gz", dtype=dict(recording=str)).assign(recorder=r) for r in sizes.SEASONS])
    k = k.merge(noise[["recorder", "recording", "noise"]], on=["recorder", "recording"], how="left")
    test = k[k.recorder != "2022"]
    print("Which sizes? Of the tallest good peaks from 4.3 ms on, by season and time of the year. Then the days with such a peak out of all days with tracks")
    for r, g in k.groupby("recorder"):
        for title, months in PERIODS.items():
            q = g[g.month.isin(months)]
            t = q.tallest.dropna()
            if len(t):
                share = ", ".join(f"{name} {100 * ((t > a) & (t <= b)).mean():.0f}%" for name, (a, b) in CLASSES.items())
                days = ", ".join(f"{q.day[(q.tallest > a) & (q.tallest <= b)].nunique()}" for a, b in CLASSES.values())
                recorded = noise[(noise.recorder == r) & noise.recording.str[4:6].astype(int).isin(months)].recording.str[:8].nunique()
                print(f"  {r}, {title}: middle {t.median():.1f} ms of {len(t)} tracks. {share} | days {days} of {q.day.nunique()} with tracks, {recorded} recorded")
    print("Which months carry it? 2023 and 2024 without one month, the two readings")
    for m in range(4, 13):
        print(f"  without month {m}: {both(test[test.month != m])}")
    print("Which sizes carry it?")
    for title, f in (("without all up to 5 ms", lambda v: v > 5), ("without all over 6.5 ms", lambda v: v <= 6.5)):
        q = test.copy()
        for c in sizes.READINGS:
            q[c] = q[c].where(f(q[c]))
        print(f"  {title}: {both(q)}")
    print("One value for each recording, the middle of its tracks")
    one = test.groupby(["recorder", "recording"], as_index=False).agg(day=("day", "first"), tallest=("tallest", "median"), by_2310=("by_2310", "median"))
    print(f"  {both(one)}")
    print("Without the longest visit of each season (days in a row with tracks)")
    longest = test.groupby(["recorder", "visit"]).size().groupby("recorder").idxmax()
    print(f"  {both(test[~test.visit.isin([v for _, v in longest])])}, left out {', '.join(v for _, v in longest)}")
    print("The noise, in the same weeks: tallest good peak, weeks with three tracks or more in the quieter and in the louder half")
    for r, g in k.dropna(subset=["tallest"]).groupby("recorder"):
        g = g.assign(week=g.day // 7, loud_half=g.noise > g.drop_duplicates("recording").noise.median())
        w = g.groupby(["week", "loud_half"]).tallest.agg(["median", "size"]).query(f"size >= {sizes.LEAST}")["median"].unstack().dropna()
        late = sizes.inside(w.index.to_numpy() * 7 + 3)
        print(f"  {r}: {late.sum()} weeks of August to October and {(~late).sum()} others. Quieter half {w[False][late].mean() - w[False][~late].mean():+.2f} ms, louder half {w[True][late].mean() - w[True][~late].mean():+.2f} ms")
    print("As the words of the plan have it: the column `pulses` of T-2986 from 4.3 ms on, in place of the tallest good peak")
    sizes.say("pulses", test.assign(tallest=test.pulses.where(test.pulses > sizes.spacings.LONG)), "tallest")


if __name__ == "__main__":
    main()
