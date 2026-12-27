#!/usr/bin/env python3
"""After the score: do the two groups of gaps in the summer of 2018 belong to two callers? Not foretold, changes no verdict.

  two_gaps.py tell              results/two-gaps.txt, and results/two-gaps-both.csv: recordings in which two rows with different gaps run at the same time
  two_gaps.py sample            results/two-gaps-sample.csv: those recordings read again from the archive, with name, SHA-256 and the time of every click of both rows, and results/two-gaps-sample.txt. Some 0.2 GB, none is kept
  two_gaps.py draw FIGURE.png   (needs matplotlib)
  two_gaps.py hear PIECES       results/two-gaps-pulses.csv.gz, which the others read: every double pulse of the 771 recordings, its sample at 8 kHz, its gap, and its gap by the envelope alone in the whole band and in two parts of it, in 1/64 ms"""
import csv
import gzip
import hashlib
import io
import pathlib
import sys
import urllib.parse
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from numba import njit

import after
import forecast as f
import warmth

BANDS = (1200, 3700), (1200, 2400), (2400, 3700)     # Hz
EXAMPLE = "20180812T052044Z"
APART, LEAST = 1.2, 8                                # s: closer than one caller ever clicks twice; double pulses in a row of one group
TRIALS = 1000
SAVED = f.OUT / "two-gaps-pulses.csv.gz"


def one(path):
    import soundfile
    import summer
    from scipy.signal import butter, hilbert, sosfiltfilt
    x, rate = soundfile.read(path, dtype="float32", always_2d=True); x = x[:, 0]; y, _, _ = summer.heard(x, rate); d = f.gaps(x, rate); at = np.round(d[:, 0] * summer.FS).astype(int)
    ms = np.arange(1000) / (summer.FS * f.FINE) * 1000; low, high = np.searchsorted(ms, (2.8, 6.6)); out = [d[:, 0], d[:, 1]]
    for b in BANDS:
        z = y if b == summer.BAND else sosfiltfilt(butter(4, b, "band", fs=summer.FS, output="sos"), x)
        w = np.stack([z[i - 80:i + 140] for i in at]) * np.r_[np.hanning(16)[:8], np.ones(196), np.hanning(32)[16:]]
        out.append(ms[low + abs(hilbert(np.fft.irfft(abs(np.fft.rfft(w, 1024, axis=1)) ** 2, 1024 * f.FINE, axis=1)[:, :1000], axis=1))[:, low:high].argmax(1)])
    return np.array(out).T


# ---- one line or two

def lines(x, y, groups, starts=(0.0, -2.5, -5.0, -7.5)):
    """Lines y = a + b x with one scatter for all, by expectation and maximisation from several slopes: log likelihood, a, b, shares, scatter"""
    best = None; n = len(x); X = np.c_[np.ones(n), x]
    for slope in starts:
        r = y - slope * x; a = np.quantile(r, [0.5] if groups == 1 else [0.2, 0.8]); b = np.full(groups, slope); w = np.full(groups, 1 / groups); s = r.std() / groups
        for _ in range(400):
            d = w * np.exp(-0.5 * ((y[:, None] - a - x[:, None] * b) / s) ** 2) / s + 1e-300; p = d / d.sum(1, keepdims=True); w = p.mean(0); old = np.r_[a, b]
            for k in range(groups): a[k], b[k] = np.linalg.solve((X.T * p[:, k]) @ X + 1e-9 * np.eye(2), X.T @ (p[:, k] * y))
            s = np.sqrt((p * (y[:, None] - a - x[:, None] * b) ** 2).sum() / n)
            if abs(np.r_[a, b] - old).max() < 1e-7: break
        like = np.log(d.sum(1) / np.sqrt(2 * np.pi)).sum(); k = np.argsort(a)
        if best is None or like > best[0]: best = like, a[k].copy(), b[k].copy(), w[k].copy(), s
    return best


def modes(x, h, grid): return (np.diff(np.sign(np.diff(np.exp(-0.5 * ((grid[:, None] - x) / h) ** 2).sum(1)))) < 0).sum()


def one_heap(x, rng, trials):
    """Silverman's test: the least smoothing that leaves one heap, and how often a sample of that one heap needs as much"""
    grid = np.linspace(x.min() - 3, x.max() + 3, 300); low, high = 0.05, 10.0
    for _ in range(25): h = (low + high) / 2; low, high = (h, high) if modes(x, h, grid) > 1 else (low, h)
    shrink = 1 / np.sqrt(1 + high**2 / x.var()); hit = 0
    for _ in range(trials): z = rng.choice(x, len(x)); hit += modes(x.mean() + shrink * (z - x.mean() + high * rng.normal(size=len(x))), high, grid) > 1
    return high, hit / trials


# ---- two rows at once

@njit(cache=True)
def chain(t, low, high, even):
    """For every pair of pulses the longest row that ends with them, and the pulse before the pair: the rule of the plan"""
    n = len(t); length = np.zeros((n, n), np.int16); before = np.full((n, n), -1, np.int16)
    for j in range(n):
        for i in range(j - 1, -1, -1):
            if t[j] - t[i] > 2 * high: break
            for m in (1, 2):
                s = (t[j] - t[i]) / m
                if s < low or s > high: continue
                b, a = 2, -1
                for h in range(i - 1, -1, -1):
                    if t[i] - t[h] > 2 * high: break
                    for k in (1, 2):
                        r = (t[i] - t[h]) / k
                        if length[h, i] and low <= r <= high and abs(r / s - 1) < even and m + k < 4 and length[h, i] + 1 > b: b, a = length[h, i] + 1, h
                if b > length[i, j]: length[i, j] = b; before[i, j] = a
    return length, before


def longest(t):
    """The clicks of the longest row"""
    if len(t) < 2: return t[:0]
    length, before = chain(t, 1.4, 3.1, 0.12); i, j = np.unravel_index(length.argmax(), length.shape)
    if length[i, j] == 0: return t[:0]
    got = [j, i]
    while before[got[-1], got[-2]] >= 0: got.append(before[got[-1], got[-2]])
    return t[got[::-1]]


def together(a, b):
    """Two rows at the same time: seconds they overlap, clicks of the first in it, how many of them have a click of the second closer than one caller ever clicks twice, and the delays to the next click of the second"""
    start, end = max(a[0], b[0]), min(a[-1], b[-1])
    if end <= start: return 0.0, 0, 0, np.zeros(0)
    x = a[(a >= start) & (a <= end)]; near = np.abs(x[:, None] - b).min(1) if len(x) else np.zeros(0); k = np.searchsorted(b, x); return end - start, len(x), int((near < APART).sum()), b[np.minimum(k, len(b) - 1)] - x


def pairs(pulses, group):
    """The two longest rows of one recording, one for each gap, if both are long enough and run together for 15 s with 6 clicks or more"""
    a, b = (longest(pulses[group == k, 0]) for k in (0, 1))
    if min(len(a), len(b)) < LEAST: return None
    got = together(a, b); return (a, b, *got) if got[0] >= 15 and got[1] >= 6 else None


# ---- the answers

def read():
    """Of every recording its double pulses: s, ms, and three gaps by the envelope in ms"""
    out = {}
    for r in csv.reader(io.TextIOWrapper(gzip.open(SAVED))): out.setdefault(r[0], []).append(r[1:])
    del out["recording"]; return {r: np.array(v, float) / np.array([8000, 64, 64, 64, 64]) for r, v in out.items()}


def summer_pieces():
    s = f.table(f.OUT / "new-pieces.csv", f.NEW, ("07", "09")); return s, np.interp(s["t"], *f.summer_water()) - f.WARM, 100 * s["gap"]


def parted(p, a, b, u):
    """The line to which each pulse belongs, 0 the shorter gap, 1 the longer, -1 neither within 2%"""
    far = np.abs(100 * np.log(p[:, 1])[:, None] - a - b * u); return np.where(far.min(1) < 2, far.argmin(1), -1)


def tell():
    pulses = read(); s, x, y = summer_pieces(); n = s["night"]; rng = np.random.default_rng(1)
    show = lambda a, b, w: ", ".join(f"{np.exp(p / 100):.2f} ms at {f.WARM:.0f} degrees, {q:+.1f}% per degree, {r:.0%} of the pieces" for p, q, r in zip(a, b, w))
    one, two = lines(x, y, 1), lines(x, y, 2); print(f"summer 2018, {len(y)} pieces. Lines with free slopes, no season taken out\n  one: {show(*one[1:4])}, scatter {one[4]:.1f}%\n  two: {show(*two[1:4])}, scatter {two[4]:.1f}%, log likelihood better by {two[0] - one[0]:.0f}")
    _, week = np.unique((n + 3) // 7, return_inverse=True); by = [np.flatnonzero(week == k) for k in range(week.max() + 1)]; got = []
    for _ in range(TRIALS // 5): k = np.concatenate([by[j] for j in rng.integers(0, len(by), len(by))]); got.append(lines(x[k], y[k], 2, (0.0, -5.0))[2])
    q = np.percentile(got, (2.5, 97.5), 0); print(f"  slopes with whole weeks drawn again, {len(got)} times, 95%: {q[0][0]:.1f} to {q[1][0]:.1f} and {q[0][1]:.1f} to {q[1][1]:.1f}")
    _, a, b, w, sd = two; d = w * np.exp(-0.5 * ((y[:, None] - a - x[:, None] * b) / sd) ** 2); up = d[:, 1] / d.sum(1); sure = np.maximum(up, 1 - up) > 0.9; print(f"  {sure.sum()} pieces belong to one line with more than 90%. Among them the slope as in the plan, hour and date taken out:")
    for tag, k in (("shorter gap", sure & (up < 0.5)), ("longer gap", sure & (up > 0.5))): z = {m: np.asarray(v)[k] for m, v in s.items()}; print(f"    {tag}: {after.text(*f.slope(z['gap'], x[k], warmth.season(z), z['night']))}, {k.sum()} pieces on {len(set(z['night']))} nights")

    print(f"  nearer to the line of the longer gap: {(up[n < 26] > 0.5).mean():.0%} of the pieces of 1 to 26 July, {(up[n >= 26] > 0.5).mean():.0%} of those from 27 July on")
    print("is there a hollow between the two? Distance from a line with the mean slope of the two, Silverman's test for one heap"); water = after.water(f.OUT); sets = {"summer 2018": (x, y, n)}
    for tag, name in (("spring 2019, the same spot", f.SAME), ("spring 2020, 4 km away", "VAC2019-510")): o = f.table(f.OUT / "known-pieces.csv", name); sets[tag] = np.interp(o["t"], *water[name]) - f.WARM, 100 * o["gap"], o["night"]
    for tag, (u, v, m) in sets.items():
        l1, l2 = lines(u, v, 1), lines(u, v, 2); r = v - u * (l2[2] @ l2[3]); h, p = one_heap(r, rng, TRIALS); few = [one_heap(np.array([rng.choice(r[m == k]) for k in np.unique(m)]), rng, 200)[1] for _ in range(20)]
        print(f"  {tag}: {len(v)} pieces, chance of such a hollow with one heap {p:.3f}, with one piece drawn from each of {len(set(m))} nights {np.median(few):.3f} in the middle of 20 draws. Two lines better than one by {l2[0] - l1[0]:.1f}: {show(*l2[1:4])}, scatter {l2[4]:.1f}%")

    print("the envelope alone, in three bands: middle gap of the pieces of each line, less what the temperature explains")
    for j, band in enumerate(BANDS): g = np.array([100 * np.log(np.median(pulses[r][:, 2 + j])) for r in s["recordings"]]) - x * (b @ w); m = [np.median(g[sure & k]) for k in (up < 0.5, up > 0.5)]; print(f"  {band[0]} to {band[1]} Hz: {np.exp(m[0] / 100):.2f} and {np.exp(m[1] / 100):.2f} ms, {m[1] - m[0]:.1f}% apart")

    group = {}
    for r, u in zip(s["recordings"], x): group[r] = parted(pulses[r], a, b, u)
    both = {r: pairs(pulses[r], group[r]) for r in s["recordings"]}; both = {r: v for r, v in both.items() if v}; count = np.array([sum(pairs(pulses[r], rng.permutation(group[r])) is not None for r in s["recordings"]) for _ in range(100)])
    print(f"two rows at once, each of {LEAST} clicks or more within 2% of its line, together for 15 s or more: in {len(both)} recordings. With the gaps dealt out anew among the clicks of each recording {count.mean():.1f} (at most {count.max()} in 100 tries)")
    print(f"  in the time they share {sum(v[4] for v in both.values())} of {sum(v[3] for v in both.values())} clicks of the shorter gap have one of the longer gap less than {APART} s away. One caller leaves 1.4 s or more")
    drift = {r: np.subtract(*np.percentile(v[5], (90, 10))) for r, v in both.items()}; print(f"  the delay from one to the other wanders by {min(drift.values()):.2f} to {max(drift.values()):.2f} s (10 to 90%), {np.median(list(drift.values())):.2f} in the middle. An echo would keep it")
    with open(f.OUT / "two-gaps-both.csv", "w", newline="") as t:
        t = csv.writer(t, lineterminator="\n"); t.writerow("recorder recording clicks_shorter step_shorter gap_shorter clicks_longer step_longer gap_longer seconds_together clicks_together closer_than_1.2_s delay_wanders_s".split())
        for r, v in both.items(): g = [np.median(pulses[r][np.isin(pulses[r][:, 0], q), 1]) for q in v[:2]]; t.writerow([f.NEW, r, len(v[0]), f"{np.median(np.diff(v[0])):.2f}", f"{g[0]:.3f}", len(v[1]), f"{np.median(np.diff(v[1])):.2f}", f"{g[1]:.3f}", f"{v[2]:.0f}", v[3], v[4], f"{drift[r]:.2f}"])


def draw(target):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    BLUE, RUST, INK, SOFT = "#2a78d6", "#eb6834", "#1a1a1a", "#666666"
    plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": "#cccccc", "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "axes.titlesize": 11})
    s, x, y = summer_pieces(); _, a, b, _, _ = lines(x, y, 2); up = np.abs(y[:, None] - a - x[:, None] * b).argmin(1) == 1
    fig, (l, r) = plt.subplots(1, 2, figsize=(12, 4.4), width_ratios=(1, 1.5)); u = np.linspace(x.min(), x.max(), 50)
    for k, colour in ((0, BLUE), (1, RUST)): l.scatter(x[up == k] + f.WARM, np.exp(y[up == k] / 100), s=11, color=colour, alpha=0.5, lw=0); l.plot(u + f.WARM, np.exp((a[k] + b[k] * u) / 100), color=INK, lw=2)
    l.set(title="Every recording of the summer: two lines", xlabel="temperature at the sea floor, °C", ylabel="gap between the two beats, ms")
    p = read()[EXAMPLE]; group = parted(p, a, b, x[list(s["recordings"]).index(EXAMPLE)]); rows = [longest(p[group == k, 0]) for k in (0, 1)]
    r.scatter(p[:, 0], p[:, 1], s=14, color="#c4c4c4", lw=0, label="other double clicks")
    for q, colour, tag in zip(rows, (BLUE, RUST), ("shorter gap", "longer gap")): k = np.isin(p[:, 0], q); r.scatter(p[k, 0], p[k, 1], s=26, color=colour, edgecolor="white", lw=0.6, zorder=3, label=f"row with the {tag}, a click every {np.median(np.diff(q)):.2f} s")
    r.set(title="One recording, 12 August 2018, 05:20 UTC: two rows at once", xlabel="seconds", ylabel="gap between the two beats, ms", ylim=(4.05, 5.15)); r.legend(frameon=False, fontsize=9, loc="upper right"); plt.tight_layout(); plt.savefig(target, dpi=110)


def swing(sound, p):
    """One swing of the sound of the double pulses in % of their gap, from the middle of their spectrum"""
    import soundfile
    import summer
    x, rate = soundfile.read(sound, dtype="float32", always_2d=True); y = summer.heard(x[:, 0], rate)[0]; q = sum(abs(np.fft.rfft(y[i - 80:i + 140], 1024)) ** 2 for i in np.round(p[:, 0] * summer.FS).astype(int)); return 100 * 1000 * q.sum() / (q * np.fft.rfftfreq(1024, 1 / summer.FS)).sum() / np.median(p[:, 1])


def sample():
    import summer
    s, x, y = summer_pieces(); _, a, b, _, _ = lines(x, y, 2); u = dict(zip(s["recordings"], x)); ours = list(csv.DictReader(open(f.OUT / "two-gaps-both.csv"))); files = {r["recording"]: r["file"] for r in csv.DictReader(gzip.open(f.HERE.parent / "virginia-summer/recordings.csv.gz", "rt")) if (r["set"], r["recorder"]) == ("night", f.NEW)}; out, swings = [], []
    for r in ours:
        rec = r["recording"]; sound = urllib.request.urlopen(summer.BUCKET + urllib.parse.quote(files[rec]), timeout=180).read(); p = one(io.BytesIO(sound)); swings.append(swing(io.BytesIO(sound), p)); g = parted(p, a, b, u[rec])
        for k, tag in ((0, "shorter"), (1, "longer")): row = longest(p[g == k, 0]); gap = np.median(p[np.isin(p[:, 0], row), 1]); out.append([f.NEW, files[rec], len(sound), hashlib.sha256(sound).hexdigest(), tag, f"{gap:.3f}", len(row), " ".join(f"{q:.3f}" for q in row), "yes" if (str(len(row)), f"{gap:.3f}") == (r[f"clicks_{tag}"], r[f"gap_{tag}"]) else "no"])
    with open(f.OUT / "two-gaps-sample.csv", "w", newline="") as t: w = csv.writer(t, lineterminator="\n"); w.writerow("recorder object bytes sha256 row gap_ms clicks times_s same_in_our_table".split()); w.writerows(out)
    print(len(ours), "recordings,", len(out), "rows, the same as in our table:", sum(r[-1] == "yes" for r in out)); print(f"one swing of the sound is {np.median(swings):.1f}% of the gap in the middle of these recordings, half a swing {np.median(swings) / 2:.1f}%")


def hear(folder):
    rec = f.table(f.OUT / "new-pieces.csv", f.NEW, ("07", "09"))["recordings"]
    with ProcessPoolExecutor(4) as pool: got = list(pool.map(one, [pathlib.Path(folder) / f"{f.NEW}.{r}.flac" for r in rec], chunksize=8))
    text = io.StringIO(); w = csv.writer(text, lineterminator="\n"); w.writerow("recording sample gap envelope envelope_low envelope_high".split())
    for r, p in zip(rec, got): w.writerows([r, *q] for q in np.round(p * [8000, 64, 64, 64, 64]).astype(int))
    with open(SAVED, "wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as z: z.write(text.getvalue().encode())
    print(len(rec), "recordings,", sum(map(len, got)), "double pulses")


if __name__ == "__main__":
    {"hear": hear, "tell": tell, "sample": sample, "draw": draw}[sys.argv[1]](*sys.argv[2:])
