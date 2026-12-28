"""Looks after the count, none of them planned

    python3 after.py height               does the slope hang on how high above the horizon a whale is heard, and is that the place or the angle?
    python3 after.py pull CLICKS OUT      take every second click away from half of the half minutes: soft ones drop out. How much slope does that alone make?"""

import glob
import sys

import numpy as np
import pandas as pd
import softer as S

KEY = ["recorder", "recording", "whale"]


def every():
    t = pd.read_csv(S.HERE / "blocks.csv.gz", dtype={"recorder": str})
    return t[t.recorder != S.TRIAL]


def height():
    rng = np.random.default_rng(1)
    k = S.tracks(S.counted(every())).merge(S.whales()[[*KEY, "height", "pulses", "interval"]], on=KEY)
    for a, b in ((-90, -2), (-2, 2), (2, 5), (5, 10), (10, 20), (20, 40), (40, 90)):
        S.tell(f"heard from {a} to {b} degrees", k[(k.height > a) & (k.height <= b)], rng)
    low, high = k[k.height.abs() <= S.LEVEL], k[k.height > S.LEVEL]
    print("tracks above 10 degrees by place:", high.recorder.str[:2].value_counts().to_dict())
    for place in ("BL", "VA", "SA"):
        S.tell(f"{S.PLACE[place]}, within 10 degrees", low[low.recorder.str[:2] == place], rng)
        S.tell(f"{S.PLACE[place]}, above", high[high.recorder.str[:2] == place], rng)
    week = np.unique(np.concatenate([S.weeks(low), S.weeks(high)]))
    g = [x.groupby(S.weeks(x))[["xy", "xx"]].sum().reindex(week, fill_value=0).to_numpy() for x in (low, high)]
    i = rng.integers(len(week), size=(10000, len(week)))
    d = [x[i].sum(1) for x in g]
    d = d[0][:, 0] / d[0][:, 1] - d[1][:, 0] / d[1][:, 1]
    print(f"  within 10 degrees less above: {S.slope(low, rng)[0] - S.slope(high, rng)[0]:+.2f} dB ({np.percentile(d, 2.5):+.2f} to {np.percentile(d, 97.5):+.2f})")


def pull(clicks, out, draws=200):
    """A half minute that is thinned out keeps the level it had. So any slope comes from which ones are left"""
    rng = np.random.default_rng(489)
    flat = S.whales()[[*KEY, "height"]].query("abs(height) <= 10")
    t = S.counted(every()).merge(flat[KEY])
    parts = []
    for recorder, r in t.groupby("recorder"):
        c = pd.read_parquet(f"{clicks}/{recorder}.parquet", columns=["recording", "second", "whale"]).astype({"recording": str})
        own = {k: d.second.to_numpy(float) for k, d in c[c.whale >= 0].merge(r[["recording", "whale"]].drop_duplicates()).groupby(["recording", "whale"])}
        for key, k in r.groupby(["recording", "whale"]):
            s, thin = own[key], []
            for h in k.half:
                x = s[(s >= s[0] + h * S.HALF) & (s < s[0] + (h + 1) * S.HALF)]
                ok = []
                for first in (0, 1):
                    y = x[first::2]
                    g = S.steady(y)
                    ok.append(len(g) >= 5 and S.HEARD[0] <= len(y) * np.median(g) / S.HALF <= S.HEARD[1])
                thin.append(ok)
            parts.append((k.half.to_numpy(float), k.level.to_numpy(), k.gap.to_numpy(), np.array(thin)))
    slopes = []
    for _ in range(draws):
        xy = xx = 0
        for h, level, gap, thin in parts:
            can = np.isfinite(gap) & (gap <= 1)  # twice that is the longest gap that counts
            pick = can & (rng.random(len(h)) < 0.5)
            left = np.isfinite(gap) & (~pick | thin[np.arange(len(h)), rng.integers(2, size=len(h))])
            if left.sum() < S.LEAST:
                continue
            x = np.c_[pick[left].astype(float), level[left]]
            base = np.c_[np.ones(left.sum()), h[left]]
            e = x - base @ np.linalg.lstsq(base, x, rcond=None)[0]
            xy, xx = xy + e[:, 0] @ e[:, 1], xx + e[:, 0] @ e[:, 0]
        slopes.append(xy / xx)
    share = np.mean(np.concatenate([p[3].mean(1)[np.isfinite(p[2]) & (p[2] <= 1)] for p in parts]))
    print(f"half minutes that still count with every second click gone: {share:.0%}. Slope that this alone makes: {np.mean(slopes):+.2f} dB ({np.percentile(slopes, 2.5):+.2f} to {np.percentile(slopes, 97.5):+.2f}, {draws} draws)")


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    height() if step == "height" and not rest else pull(*rest) if step == "pull" and len(rest) == 2 else sys.exit(__doc__)
