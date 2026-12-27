#!/usr/bin/env python3
"""Looks after the score of the forecast for the summer of 2018. None of them was foretold, none changes a verdict.

  forecast_after.py                results/forecast-after.txt
  forecast_after.py FIGURE.png     draws the figure (needs matplotlib)
  forecast_after.py sound PIECES   results/forecast-after-sound.txt: are the two groups of gaps made by our measure?"""
import csv
import datetime
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import after
import forecast as f
import warmth


def by_night(v, night): return np.array([v[night == n].mean() for n in np.unique(night)])


UPPER, GROUPS = 0.02, 0.06         # where we part the two groups of gaps, and how far apart they lie


def cut(s, k): return {n: np.asarray(v)[k] for n, v in s.items()}


def say(tag, s, c, y=None):
    y = s["gap"] if y is None else y; b, e = f.slope(y, c, warmth.season(s), s["night"]); print(f"  {tag}: {after.text(b, e)}, {len(c)} pieces on {len(set(s['night']))} nights")


def level(tag, s, c, line):
    v = by_night(s["gap"] - line - f.SLOPE * (c - f.WARM), s["night"]); print(f"  {tag}: {100 * v.mean():+.1f}%, {np.exp(line + v.mean()):.2f} ms at {f.WARM:.0f} degrees, {len(v)} nights")


def steps():
    """The step of the row in the published table of the summer plan, whose own rule found these rows"""
    return {r["recording"]: float(r["interval"]) for r in csv.DictReader(open(f.HERE.parent / "virginia-summer/results/night.csv")) if r["recorder"] == f.NEW and int(r["row"]) >= f.ROW}


def name(night): return (datetime.date(2018, 7, 1) + datetime.timedelta(int(night))).strftime("%d %B").lstrip("0")


def level_error(v, block=7):
    """Standard error of the mean over the nights from blocks of 7 nights, the middle one of the 7 nights a block can begin with"""
    got = []
    for first in range(block): b = by_night(v, (np.arange(len(v)) + first) // block); got.append(b.std(ddof=1) / np.sqrt(len(b)))
    return np.median(got)


def single_pulses(path):
    """Gap of one piece by the plan and by the envelope alone, the middle frequency of its double pulses, and how many of them have its gap or one 6% shorter or longer"""
    import soundfile
    import summer
    from scipy.signal import hilbert
    x, rate = soundfile.read(path, dtype="float32", always_2d=True); x = x[:, 0]; y, _, _ = summer.heard(x, rate); d = f.gaps(x, rate); g = d[:, 1] / np.median(d[:, 1])
    power = abs(np.fft.rfft(np.stack([y[i - 80:i + 140] for i in np.round(d[:, 0] * summer.FS).astype(int)]) * np.r_[np.hanning(16)[:8], np.ones(196), np.hanning(32)[16:]], 1024, axis=1)) ** 2
    ms = np.arange(1000) / (summer.FS * f.FINE) * 1000; low, high = np.searchsorted(ms, (2.8, 6.6)); swing = abs(hilbert(np.fft.irfft(power, 1024 * f.FINE, axis=1)[:, :1000], axis=1)); q = power.sum(0)
    return np.median(d[:, 1]), np.median(ms[low + swing[:, low:high].argmax(1)]), (q * np.fft.rfftfreq(1024, 1 / summer.FS)).sum() / q.sum(), *[(abs(np.log(g) - off) < 0.02).mean() for off in (-GROUPS, 0, GROUPS)]


def sound(s, c, line, folder):
    with ProcessPoolExecutor(4) as pool: a = np.array(list(pool.map(single_pulses, [pathlib.Path(folder) / f"{f.NEW}.{r}.flac" for r in s["recordings"]], chunksize=8)))
    told = line + f.SLOPE * (c - f.WARM); up = s["gap"] - told > UPPER; print("pieces by how far they lie from the foretold line, %\n  " + " " * 24 + " ".join(f"{b:+4d}" for b in range(-5, 9)))
    for tag, v in (("by the plan", a[:, 0]), ("by the envelope alone", a[:, 1])): h = np.bincount(np.clip(np.round(100 * (np.log(v) - told)).astype(int) + 5, 0, 13), minlength=14); print(f"  {tag:24s}" + " ".join(f"{x:4d}" for x in h))
    for tag, k in ((f"pieces up to {100 * UPPER:.0f}% above the line", ~up), ("the others", up)): m = np.median(a[k], 0); print(f"  {tag}: {k.sum()}, one swing of the sound is {100000 / m[2] / m[0]:.0f}% of the gap. Of the double pulses {m[4]:.0%} have the gap of the piece, {m[3]:.0%} one {100 * GROUPS:.0f}% shorter, {m[5]:.0%} one {100 * GROUPS:.0f}% longer (each within 2%)")


def draw(s, c, line, target):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    BLUE, INK, SOFT = "#2a78d6", "#1a1a1a", "#666666"
    plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": "#cccccc", "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "axes.titlesize": 11})
    n = s["night"]; day = [datetime.datetime(2018, 7, 2, 5) + datetime.timedelta(int(k)) for k in np.unique(n)]; told = np.exp(by_night(line + f.SLOPE * (c - f.WARM), n)); seen = np.exp(by_night(s["gap"], n))
    fig, (a, b) = plt.subplots(1, 2, figsize=(12, 4.4), width_ratios=(1.5, 1), sharey=True)
    a.fill_between(day, told * (1 - f.FAR), told * (1 + f.FAR), color="#dddddd", lw=0); a.plot(day, told, color=INK, lw=2); a.scatter([datetime.datetime(1970, 1, 1) + datetime.timedelta(float(t)) for t in s["t"]], np.exp(s["gap"]), s=11, color=BLUE, alpha=0.55, lw=0, zorder=3)
    a.set(title="Summer of 2018, every recording with a row of double clicks", ylabel="gap between the two beats, ms"); a.set_xticks([datetime.datetime(2018, m, d) for m, d in ((7, 1), (7, 15), (8, 1), (8, 15), (8, 31))], ["1 July", "15 July", "1 August", "15 August", "31 August"])
    old = f.table(f.OUT / "known-pieces.csv", f.SAME); w = np.interp(old["t"], *after.water(f.OUT)[f.SAME]); x = np.linspace(9.7, 14, 50); y = np.exp(line + f.SLOPE * (x - f.WARM))
    b.fill_between(x, y * (1 - f.FAR), y * (1 + f.FAR), color="#dddddd", lw=0); b.plot(x, y, color=INK, lw=2, label="foretold, and 2% to either side"); b.scatter(by_night(w, old["night"]), np.exp(by_night(old["gap"], old["night"])), s=26, facecolor="none", edgecolor="#999999", label="nights of spring 2019, known before"); b.scatter(by_night(c, n), seen, s=40, color=BLUE, edgecolor="white", lw=0.8, zorder=3, label="nights of summer 2018, measured after")
    b.set(title="The same nights against the temperature", xlabel="temperature at the sea floor, °C"); b.legend(frameon=False, fontsize=9, loc="upper right"); b.tick_params(labelleft=True); plt.tight_layout(); plt.savefig(target, dpi=110)


if __name__ == "__main__":
    s = f.table(f.OUT / "new-pieces.csv", f.NEW, ("07", "09")); series = f.summer_water(); c = np.interp(s["t"], *series); line, _ = f.forecast(); n = s["night"]; long = {r["recording"]: int(r["row"]) for r in csv.DictReader(open(f.OUT / "new-pieces.csv"))}
    if sys.argv[1:2] == ["sound"]: sys.exit(sound(s, c, line, sys.argv[2]))
    if len(sys.argv) > 1: sys.exit(draw(s, c, line, sys.argv[1]))
    early, warm, rows = n < 31, c > np.median(c), np.array([long[r] for r in s["recordings"]]); mean = lambda v: np.array([v[n == i].mean() for i in n])
    print("the change"); say("all", s, c)
    for tag, k in (("the first 31 nights", early), ("the other nights", ~early), (f"water above {np.median(c):.1f} degrees", warm), ("below", ~warm), ("rows of 20 or more", rows >= 20), ("rows of 12 to 14", rows <= 14)): say(tag, cut(s, k), c[k])
    say("inside one night, each night less its mean", s, c - mean(c), s["gap"] - mean(s["gap"])); say("the means of the nights only", s, mean(c), mean(s["gap"]))
    pace = steps(); k = np.array([r in pace for r in s["recordings"]]); say("the step of the row instead of the gap", cut(s, k), c[k], np.log([pace[r] for r in np.array(s["recordings"])[k]]))
    print("the slope with the temperature read some hours too early or too late, % per degree\n  " + ", ".join(f"{h:+d} h {100 * f.slope(s['gap'], np.interp(s['t'] + h / 24, *series), warmth.season(s), n)[0]:.1f}" for h in (-48, -24, -12, -6, -3, -2, -1, 0, 1, 2, 3, 6, 12, 24, 48)))
    print("the level, how far above the foretold line"); level("all", s, c, line)
    for tag, k in (("the first 31 nights", early), ("the other nights", ~early), ("the warmer half", warm), ("the colder half", ~warm), ("rows of 20 or more", rows >= 20)): level(tag, cut(s, k), c[k], line)
    print(f"  one standard error of this level from blocks of 7 nights: {100 * level_error(by_night(s['gap'] - line - f.SLOPE * (c - f.WARM), n)):.1f}%, that of the foretold line not counted")
    e = s["gap"] - line - f.SLOPE * (c - f.WARM); v = by_night(e, n); m = len(v); best = max(range(7, m - 6), key=lambda k: (v[k:].mean() - v[:k].mean()) ** 2 * k * (m - k))
    print(f"the largest step between two nights: before the night of {name(best)}, from {100 * v[:best].mean():+.1f}% to {100 * v[best:].mean():+.1f}% above the foretold line. The nights scatter by {100 * v[:best].std():.1f}% before and {100 * v[best:].std():.1f}% after it")
    for tag, k in ((f"before {name(best)}", n < best), ("from then on", n >= best)): say(f"change {tag}", cut(s, k), c[k]); say("  inside one night", cut(s, k), (c - mean(c))[k], (s["gap"] - mean(s["gap"]))[k])
    print("pieces by how far they lie from the foretold line, %\n  " + " " * 24 + " ".join(f"{b:+4d}" for b in range(-5, 9)))
    for a, b in ((0, best), (best, best + 1), (best + 2, best + 9), (best + 9, m)): h = np.bincount(np.clip(np.round(100 * e[(n >= a) & (n < b)]).astype(int) + 5, 0, 13), minlength=14); print(f"  {name(a) + ' to ' + name(b - 1):24s}" + " ".join(f"{x:4d}" for x in h))
    up = e > UPPER; print(f"two groups: {(~up).sum()} pieces lie up to {100 * UPPER:.0f}% above the line, {100 * np.median(e[~up]):+.1f}% in the middle, {up.sum()} above that, {100 * np.median(e[up]):+.1f}% in the middle. Nights with at least 2 pieces of each: {sum(min(up[n == i].sum(), (~up)[n == i].sum()) > 1 for i in np.unique(n))}")
    for tag, q in (("spring of 2019, the same spot", f.SAME), ("spring of 2020, 4 km away", "VAC2019-510")):
        old = f.table(f.OUT / "known-pieces.csv", q); w = 100 * (old["gap"] - line - f.SLOPE * (np.interp(old["t"], *after.water(f.OUT)[q]) - f.WARM)); print(f"  {tag}, 10/25/50/75/90% of {len(w)} pieces: " + " ".join(f"{x:+.1f}" for x in np.percentile(w, (10, 25, 50, 75, 90))))
