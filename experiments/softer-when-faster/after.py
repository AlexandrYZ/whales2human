"""Looks after the count, none of them planned

    python3 after.py height               does the slope hang on how high above the horizon a whale is heard, and is that the place or the angle?
    python3 after.py size                 how much of the ups and downs of the level goes with pace
    python3 after.py pull CLICKS          take every second click away from half of the half minutes: soft ones drop out. How much slope does that alone make?"""

import glob
import pathlib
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
    m = pd.concat([pd.read_csv(f).assign(recorder=pathlib.Path(f).name[:-7]) for f in sorted(glob.glob(str(S.HERE.parent / "whale-minutes/minutes/*.csv.gz")))])
    m = m[m.height.notna()].groupby(KEY).height.agg(["max", "min"]).reset_index()
    for name, x in (("within 10 degrees", low), ("above", high)):
        S.tell(f"{name}, height the same within 1.5 degrees in all minutes", x.merge(m[m["max"] - m["min"] < 1.5][KEY], on=KEY), rng)
    for name, x, y in (("all places", low, high), ("Blake Escarpment alone", *(q[q.recorder.str[:2] == "BL"] for q in (low, high)))):
        week = np.unique(np.concatenate([S.weeks(x), S.weeks(y)]))
        i = rng.integers(len(week), size=(10000, len(week)))
        d = [q.groupby(S.weeks(q))[["xy", "xx"]].sum().reindex(week, fill_value=0).to_numpy()[i].sum(1) for q in (x, y)]
        d = d[0][:, 0] / d[0][:, 1] - d[1][:, 0] / d[1][:, 1]
        print(f"  within 10 degrees less above, {name}: {S.slope(x, rng)[0] - S.slope(y, rng)[0]:+.2f} dB ({np.percentile(d, 2.5):+.2f} to {np.percentile(d, 97.5):+.2f})")


def size():
    """How much whales change their pace inside a track, and how much of the ups and downs of the level goes with it"""
    t = S.counted(every())
    k = S.tracks(t).merge(S.whales()[[*KEY, "height"]].query("abs(height) <= 10"), on=KEY)
    g = t.merge(k[KEY]).groupby(KEY).gap
    span = np.log2(g.max() / g.min())
    print(f"{len(k)} tracks, slowest over fastest half minute: middle {2 ** span.median():.2f} times, twice or more in {(span >= 1).sum()}")
    print(f"level round its straight line: sd {(k.yy.sum() / k.n.sum()) ** 0.5:.1f} dB. Of its square {k.xy.sum() ** 2 / k.xx.sum() / k.yy.sum():.1%} goes with pace")
    one = k.groupby(S.weeks(k))[["xy", "xx"]].sum()
    print(f"weeks with 3 tracks or more and a slope above zero: {((one.xy > 0) & (S.weeks(k).value_counts() >= 3)).sum()} of {(S.weeks(k).value_counts() >= 3).sum()}")


def pull(clicks, draws=200):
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
    if step in ("height", "size") and not rest:
        {"height": height, "size": size}[step]()
    elif step == "pull" and len(rest) == 1:
        pull(*rest)
    else:
        sys.exit(__doc__)
