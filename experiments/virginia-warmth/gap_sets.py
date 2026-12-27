#!/usr/bin/env python3
"""After the score: the double clicks of the summer of 2018 come in more than one set of gaps. How many, do they sound at once, does each follow the temperature? Not foretold, changes no verdict.

  gap_sets.py tell              results/gap-sets.txt, from the two tables of pulses. Needs no sound
  gap_sets.py sample            results/gap-sets-sample.csv: every recording with two rows at once read again from the archive, with name, SHA-256 and the time of every click of both rows. Some 0.7 GB, none is kept
  gap_sets.py draw FIGURE.png   (needs matplotlib)
  gap_sets.py hear PIECES SOUND results/gap-sets-pulses.csv.gz and gap-sets-pulses-spring.csv.gz: every double pulse of the recordings that count, its sample at 8 kHz, its gap, and its gap by the envelope alone in the whole band and in two parts of it, in 1/64 ms

A row here is a row of the summer plan (summer.row_by_plan) in which the gap also changes by less than 2% from click to click. The longest is taken out, then the next, down to 8 clicks. So a recording can hold several."""
import csv
import gzip
import hashlib
import io
import itertools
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
LEAST, ALIKE = 8, 2.0                                # clicks of a row; % between the gaps of two clicks in a row
APART, TOGETHER, SHARED = 2.5, 15.0, 6               # two rows at once: % between their gaps, s they share, clicks of each in it
SPRINGS = {"spring 2019, the same spot": f.SAME, "spring 2020, 4 km away": "VAC2019-510"}
EXAMPLE = "20180812T052044Z"
SUMMER, SPRING = f.OUT / "gap-sets-pulses.csv.gz", f.OUT / "gap-sets-pulses-spring.csv.gz"


def one(path):
    import soundfile
    import summer
    from scipy.signal import butter, hilbert, sosfiltfilt
    x, rate = soundfile.read(path, dtype="float32", always_2d=True, frames=summer.PIECE * soundfile.info(path).samplerate) if isinstance(path, pathlib.Path) else soundfile.read(path, dtype="float32", always_2d=True); x = x[:, 0]
    y, _, _ = summer.heard(x, rate); d = f.gaps(x, rate); at = np.round(d[:, 0] * summer.FS).astype(int); out = [d[:, 0], d[:, 1]]; ms = np.arange(1000) / (summer.FS * f.FINE) * 1000; low, high = np.searchsorted(ms, (2.8, 6.6))
    if rate != summer.FS: x = summer.resample_poly(x, summer.FS, rate) if rate % summer.FS else summer.resample_poly(x, 1, rate // summer.FS)
    for b in BANDS:
        z = y if b == summer.BAND else sosfiltfilt(butter(4, b, "band", fs=summer.FS, output="sos"), x)
        w = np.stack([z[i - 80:i + 140] for i in at]) * np.r_[np.hanning(16)[:8], np.ones(196), np.hanning(32)[16:]]
        out.append(ms[low + abs(hilbert(np.fft.irfft(abs(np.fft.rfft(w, 1024, axis=1)) ** 2, 1024 * f.FINE, axis=1)[:, :1000], axis=1))[:, low:high].argmax(1)])
    return np.array(out).T


def read(path):
    """Of every recording its double pulses: s, ms, and three gaps by the envelope in ms"""
    out = {}
    for r in csv.reader(io.TextIOWrapper(gzip.open(path))): out.setdefault((r[0], r[1]), []).append(r[2:])
    del out["recorder", "recording"]; return {r: np.array(v, float) / np.array([8000, 64, 64, 64, 64]) for r, v in out.items()}


# ---- rows of one gap

@njit(cache=True)
def longest(t, g):
    """Places of the clicks of the longest row"""
    n = len(t); length = np.zeros((n, n, 3), np.int16); before = np.full((n, n, 3), -1, np.int32); top, end = 0, (0, 0, 0)
    for j in range(n):
        for i in range(j - 1, -1, -1):
            if t[j] - t[i] > 6.2: break
            if abs(g[j] - g[i]) >= ALIKE: continue
            for m in (1, 2):
                s = (t[j] - t[i]) / m
                if s < 1.4 or s > 3.1: continue
                b, a = 2, -1
                for h in range(i - 1, -1, -1):
                    if t[i] - t[h] > 6.2: break
                    for k in (1, 2):
                        q = (t[i] - t[h]) / k
                        if length[h, i, k] and m + k < 4 and abs(s - q) <= 0.12 * q and length[h, i, k] + 1 > b: b, a = length[h, i, k] + 1, 3 * h + k
                length[i, j, m] = b; before[i, j, m] = a
                if b > top: top, end = b, (i, j, m)
    if top == 0: return np.zeros(0, np.int64)
    i, j, m = end; out = [j, i]
    while before[i, j, m] >= 0: a = before[i, j, m]; i, j, m = a // 3, i, a % 3; out.append(i)
    return np.array(out[::-1])


def rows(p):
    left, out = np.arange(len(p)), []
    while len(left) >= LEAST:
        k = longest(p[left, 0], 100 * np.log(p[left, 1]))
        if len(k) < LEAST: break
        out.append(left[k]); left = np.delete(left, k)
    return out


def at_once(p, found, alike=False):
    """Pairs of rows with different gaps, or with gaps less than 1% apart if `alike`, that sound at the same time: the places of their clicks, the shorter gap first"""
    out = []
    for a, b in itertools.combinations(sorted(found, key=lambda k: np.median(p[k, 1])), 2):
        s, e = max(p[a[0], 0], p[b[0], 0]), min(p[a[-1], 0], p[b[-1], 0]); inside = lambda k: ((p[k, 0] >= s) & (p[k, 0] <= e)).sum()
        far = 100 * np.log(np.median(p[b, 1]) / np.median(p[a, 1]))
        if e - s >= TOGETHER and min(inside(a), inside(b)) >= SHARED and (far < 1 if alike else far >= APART): out.append((a, b))
    return out


def table(pulses, recorder, water, months):
    """All rows: night, degrees above 11, 100 times the log of the gap, clicks, seconds, recording, scatter of the gap in it, and the gaps by the envelope"""
    names = sorted(r for n, r in pulses if n == recorder and months[0] <= r[4:6] <= months[1]); s = f.at(names); x = np.interp(s["t"], *water) - f.WARM; out = []
    for i, r in enumerate(names):
        p = pulses[recorder, r]
        for k in rows(p): out.append([s["night"][i], x[i], 100 * np.log(np.median(p[k, 1])), len(k), np.ptp(p[k, 0]), i, 100 * np.log(p[k, 1]).std(), *100 * np.log(np.median(p[k, 2:], 0))])
    return np.array(out), names


# ---- lines

def fit(x, y, sets, own=False, tries=8, turns=300, near=None):
    """Lines y = a + b x, one scatter, by expectation and maximisation from several starts: log likelihood, a, b, shares, scatter. b is common unless `own`. With `near` it starts from that answer only"""
    rng = np.random.default_rng(1); best = None
    for i in range(tries if near is None else 1):
        b = np.full(sets, (-4.7, 0.0, -2.5, -7.5)[i % 4]); r = y - b[0] * x; a = np.quantile(r, (np.arange(sets) + 0.5) / sets) if i < 4 else np.sort(rng.choice(r, sets, replace=False)); w = np.full(sets, 1 / sets); s = max(1.0, r.std() / sets)
        if near is not None: _, a, b, w, s = near
        for _ in range(turns):
            d = w * np.exp(-0.5 * ((y[:, None] - a - x[:, None] * b) / s) ** 2) / s + 1e-12; p = d / d.sum(1, keepdims=True); n = p.sum(0); w = n / len(y); mx, my = x @ p / n, y @ p / n; old = np.r_[a, b]
            up, down = (p * (x[:, None] - mx) * (y[:, None] - my)).sum(0), (p * (x[:, None] - mx) ** 2).sum(0) + 1e-9; b = up / down if own else np.full(sets, up.sum() / down.sum()); a = my - b * mx
            s = max(0.3, np.sqrt((p * (y[:, None] - a - x[:, None] * b) ** 2).sum() / len(y)))
            if abs(np.r_[a, b] - old).max() < 1e-6: break
        like = np.log(d.sum(1) / np.sqrt(2 * np.pi)).sum(); k = np.argsort(a)
        if best is None or like > best[0]: best = like, a[k], b[k], w[k], s
    return best


def likelihood(q, x, y): return np.log((q[3] * np.exp(-0.5 * ((y[:, None] - q[1] - x[:, None] * q[2]) / q[4]) ** 2) / q[4] / np.sqrt(2 * np.pi) + 1e-6).sum(1)).sum()


def left_out(x, y, week, sets, near):
    """How well the lines from the other weeks foretell each week: the sum of the log likelihoods"""
    return sum(likelihood(fit(x[week != w], y[week != w], sets, near=near), x[week == w], y[week == w]) for w in np.unique(week))


def weeks(night): return (np.asarray(night) + 3) // 7


def steps_of(a, b, s, e, tied=False):
    """Steps of the first row while both sound, and the step of the second around the same moment, each less its own straight line. `tied` puts the first row, half a step later, in place of the second: one caller who clicks twice in each round"""
    if tied: b = a + 0.5 * np.median(np.diff(a))
    out = []
    for u, v in zip(a[:-1], a[1:]):
        k = np.searchsorted(b, (u + v) / 2)
        if u >= s and v <= e and 0 < k < len(b) and abs((v - u) / np.median(np.diff(a)) - 1) < 0.3 and abs((b[k] - b[k - 1]) / np.median(np.diff(b)) - 1) < 0.3: out.append((v - u, b[k] - b[k - 1]))
    if len(out) < 5: return np.zeros((0, 2))
    out = np.array(out); n = np.arange(len(out)); out = out - np.array([np.polyval(np.polyfit(n, c, 1), n) for c in out.T]).T; return out / out.std(0)


def tell():
    rng = np.random.default_rng(1); pulses = read(SUMMER); a, names = table(pulses, f.NEW, f.summer_water(), ("07", "09")); night, x, y, clicks = a[:, 0], a[:, 1], a[:, 2], a[:, 3]; week = weeks(night)
    print(f"summer 2018: {len(a)} rows of {LEAST} clicks or more in {len(set(a[:, 5]))} of {len(names)} recordings, {clicks.sum():.0f} clicks")
    long = a[clicks >= 20]; print(f"  rows of 20 clicks or more: {len(long)}, they last {np.median(long[:, 4]):.0f} s in the middle, the longest {long[:, 4].max():.0f} s, and the gap scatters by {np.median(long[:, 6]):.1f}% inside a row")
    print("how many sets? Lines with one slope for all. Weeks left out: log likelihood of each week by the lines of the others, higher is better"); q = {}
    for k in range(1, 7):
        q[k] = fit(x, y, k, tries=40); out = left_out(x, y, week, k, q[k])
        print(f"  {k}: weeks left out {out:.0f}, {q[k][2][0]:+.1f}% per degree, scatter {q[k][4]:.1f}%, gaps at {f.WARM:.0f} degrees " + ", ".join(f"{np.exp(m / 100):.2f} ms ({w:.0%})" for m, w in zip(q[k][1], q[k][3])))
    own = fit(x, y, 3, own=True, near=q[3]); got = []
    for _ in range(200): k = np.concatenate([np.flatnonzero(week == w) for w in rng.choice(np.unique(week), len(np.unique(week)))]); got.append(fit(x[k], y[k], 3, own=True, near=own)[2])
    low, high = np.percentile(got, (2.5, 97.5), 0); print("three sets, each with its own slope, weeks drawn again 200 times: " + ", ".join(f"{b:+.1f}% ({l:.1f} to {h:.1f})" for b, l, h in zip(own[2], low, high)))
    _, m, b, w, s = q[3]; which = (np.log(w) - 0.5 * ((y[:, None] - m - x[:, None] * b) / s) ** 2).argmax(1); dist = np.diff(m); print(f"  they lie {dist[0]:.1f} and {dist[1]:.1f}% apart, the outer two {dist.sum():.1f}%")
    z = dict(night=night, hour=f.at(names)["hour"][a[:, 5].astype(int)]); print(f"  each set at its own level, hour and date taken out: {after.text(*f.slope((y - m[which]) / 100, x, warmth.season(z), night))}")
    line = 100 * f.forecast()[0]; e = y - line - 100 * f.SLOPE * x; edge = np.arange(-6, 8.01, 0.5); print("clicks in rows by how far the row lies from the foretold line, % (lower end of each half)\n" + " " * 22 + " ".join(f"{v:4.1f}" for v in edge[:-1]))
    for tag, u, v in (("1 to 20 July", 0, 20), ("21 to 24 July", 20, 24), ("25 July to 4 August", 24, 35), ("5 to 31 August", 35, 62)): k = (night >= u) & (night < v); print(f"  {tag:20s}" + " ".join(f"{n:4.0f}" for n in np.histogram(e[k], edge, weights=clicks[k])[0]))
    print("the envelope alone: distance of the first and of the third set from the middle one, %")
    for j, band in enumerate(BANDS): g = a[:, 7 + j] - x * b[0]; v = [np.median(g[which == k]) for k in range(3)]; print(f"  {band[0]} to {band[1]} Hz: {v[0] - v[1]:+.1f} and {v[2] - v[1]:+.1f}. Weeks left out with 1, 2, 3 sets of these gaps: " + ", ".join(f"{left_out(x, a[:, 7 + j], week, k, fit(x, a[:, 7 + j], k, tries=40)):.0f}" for k in (1, 2, 3)))

    found = {r: rows(pulses[f.NEW, r]) for r in names}; pairs = {r: at_once(pulses[f.NEW, r], v) for r, v in found.items()}; both = {r: v for r, v in pairs.items() if v}; when = dict(zip(names, f.at(names)["night"])); dealt = []
    for _ in range(20):
        n = 0
        for r in names: p = pulses[f.NEW, r].copy(); p[:, 1] = rng.permutation(p[:, 1]); n += bool(at_once(p, rows(p)))
        dealt.append(n)
    three = [r for r, v in both.items() if any(len({k.tobytes() for q in c for k in q}) == 3 and min(pulses[f.NEW, r][k[-1], 0] for q in c for k in q) - max(pulses[f.NEW, r][k[0], 0] for q in c for k in q) >= TOGETHER for c in itertools.combinations(v, 3))]
    print(f"two rows with gaps {APART}% or more apart at once for {TOGETHER:.0f} s or more: in {len(both)} of {len(names)} recordings, on {len({when[r] for r in both})} nights. With the gaps dealt out anew among the clicks of each recording: {np.mean(dealt):.1f}, at most {max(dealt)} in 20 tries. Three at once: {len(three)} ({', '.join(three)})")
    same = [r for r, v in found.items() if at_once(pulses[f.NEW, r], v, True)]; print(f"  two rows at once with gaps less than 1% apart: in {len(same)} recordings on {len({when[r] for r in same})} nights. So one set can hold more than one caller")
    real, tied, shared, clicks_, chance = [], [], 0, 0, 0
    for r, v in both.items():
        t = pulses[f.NEW, r][:, 0]
        for i, j in v:
            s, e = max(t[i[0]], t[j[0]]), min(t[i[-1]], t[j[-1]]); real.append(steps_of(t[i], t[j], s, e)); tied.append(steps_of(t[i], t[j], s, e, True)); u = t[i][(t[i] >= s) & (t[i] <= e)]; most = lambda d: max(((d >= c - 1e-9) & (d <= c + 0.030)).sum() for c in d)
            step = np.median(np.diff(t[j])); late = lambda q: (t[j][np.minimum(np.searchsorted(t[j], q), len(j) - 1)] - q).clip(0) % step; shared += most(late(u)); clicks_ += len(u); chance = chance + np.array([most(rng.uniform(0, step, len(u))) for _ in range(200)])
    real, tied = np.concatenate(real), np.concatenate(tied); print(f"  an echo would come at one delay. The best delay (30 ms wide) holds {shared} of {clicks_} clicks, by chance {chance.mean():.0f} (95% up to {np.quantile(chance, 0.95):.0f})")
    print(f"  do the steps of the two rows change together? Correlation {np.corrcoef(real.T)[0, 1]:+.2f} over {len(real)} steps. If one caller clicked twice in each round, the same count gives {np.corrcoef(tied.T)[0, 1]:+.2f}")

    print("the springs, from the recordings opened for T-3654"); old, water = read(SPRING), after.water(f.OUT)
    for tag, n in SPRINGS.items():
        c, _ = table(old, n, water[n], ("03", "07")); print(f"  {tag}: {len(c)} rows")
        for k in (1, 2, 3): v = fit(c[:, 1], c[:, 2], k, tries=40); print(f"    {k}: weeks left out {left_out(c[:, 1], c[:, 2], weeks(c[:, 0]), k, v):.0f}, " + ", ".join(f"{np.exp(m / 100):.2f} ms ({w:.0%})" for m, w in zip(v[1], v[3])))


def sample():
    import summer
    files = {r["recording"]: r["file"] for r in csv.DictReader(gzip.open(f.HERE.parent / "virginia-summer/recordings.csv.gz", "rt")) if (r["set"], r["recorder"]) == ("night", f.NEW)}; todo = {r: at_once(p, rows(p)) for (_, r), p in read(SUMMER).items()}; out = []
    ours = read(SUMMER)
    for r in sorted(r for r, v in todo.items() if v):
        b = urllib.request.urlopen(summer.BUCKET + urllib.parse.quote(files[r]), timeout=300).read(); p = one(io.BytesIO(b)); again = at_once(p, rows(p)); text = lambda p, k: " ".join(f"{t:.3f}" for t in p[k, 0])
        for n, pair in enumerate(todo[r]):
            for tag, k, new in zip(("shorter", "longer"), pair, again[n] if n < len(again) else (None, None)): q = ours[f.NEW, r]; out.append([f.NEW, files[r], len(b), hashlib.sha256(b).hexdigest(), n + 1, tag, f"{np.median(q[k, 1]):.3f}", len(k), f"{np.median(np.diff(q[k, 0])):.2f}", text(q, k), "yes" if new is not None and text(p, new) == text(q, k) else "no"])
    with open(f.OUT / "gap-sets-sample.csv", "w", newline="") as t: w = csv.writer(t, lineterminator="\n"); w.writerow("recorder object bytes sha256 pair row gap_ms clicks step_s times_s same_when_read_again".split()); w.writerows(out)
    print(len({r[1] for r in out}), "recordings,", len(out) // 2, "pairs of rows, the same when read again:", sum(r[-1] == "yes" for r in out), "of", len(out), "rows")


def draw(target):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    COLOURS, INK, SOFT = ("#2a78d6", "#1baf7a", "#eb6834"), "#1a1a1a", "#666666"
    plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": "#cccccc", "axes.spines.top": False, "axes.spines.right": False, "axes.titlelocation": "left", "axes.titlesize": 11})
    pulses = read(SUMMER); a, names = table(pulses, f.NEW, f.summer_water(), ("07", "09")); x, y = a[:, 1], a[:, 2]; _, m, b, w, s = fit(x, y, 3); belongs = lambda x, y: (np.log(w) - 0.5 * ((y[:, None] - m - np.reshape(x, (-1, 1)) * b) / s) ** 2).argmax(1); which = belongs(x, y); fig, (l, r) = plt.subplots(1, 2, figsize=(12, 4.6), width_ratios=(1, 1.4)); u = np.linspace(x.min(), x.max(), 50)
    for k, c in enumerate(COLOURS): l.scatter(x[which == k] + f.WARM, np.exp(y[which == k] / 100), s=9, color=c, alpha=0.5, lw=0); l.plot(u + f.WARM, np.exp((m[k] + b[k] * u) / 100), color=INK, lw=1.5)
    l.set(title=f"All {len(a):,} rows of the summer", xlabel="temperature at the sea floor, °C", ylabel="gap between the two beats, ms"); p = pulses[f.NEW, EXAMPLE]; here = x[a[:, 5] == names.index(EXAMPLE)][0]; r.scatter(p[:, 0], p[:, 1], s=12, color="#c4c4c4", lw=0, label="double clicks in no row")
    for q in sorted(rows(p), key=lambda q: np.median(p[q, 1])): c = COLOURS[belongs(np.array([here]), np.array([100 * np.log(np.median(p[q, 1]))]))[0]]; r.plot(p[q, 0], p[q, 1], "o-", ms=4.5, lw=0.8, color=c, mec="white", mew=0.4, label=f"{np.median(p[q, 1]):.2f} ms, {len(q)} clicks, one every {np.median(np.diff(p[q, 0])):.2f} s")
    r.set(title="One recording, 12 August 2018, 05:20 UTC: its rows", xlabel="seconds", ylabel="gap between the two beats, ms", ylim=(4.2, 5.25)); r.legend(frameon=False, fontsize=9, loc="upper right", ncols=2); plt.tight_layout(); plt.savefig(target, dpi=110)


def hear(pieces, sound):
    known = [(r["recorder"], r["recording"]) for r in csv.DictReader(open(f.OUT / "known-pieces.csv")) if r["recorder"] in SPRINGS.values() and int(r["row"]) >= f.ROW and "03" <= r["recording"][4:6] <= "07"]; new = [(f.NEW, r) for r in f.table(f.OUT / "new-pieces.csv", f.NEW, ("07", "09"))["recordings"]]
    for target, folder, todo in ((SUMMER, pieces, new), (SPRING, sound, sorted(known))):
        with ProcessPoolExecutor(4) as pool: got = list(pool.map(one, [pathlib.Path(folder) / f"{n}.{r}.flac" for n, r in todo], chunksize=8))
        text = io.StringIO(); w = csv.writer(text, lineterminator="\n"); w.writerow("recorder recording sample gap envelope envelope_low envelope_high".split())
        for (n, r), p in zip(todo, got): w.writerows([n, r, *q] for q in np.round(p * [8000, 64, 64, 64, 64]).astype(int))
        with open(target, "wb") as raw, gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as z: z.write(text.getvalue().encode())
        print(target.name, len(todo), "recordings,", sum(map(len, got)), "double pulses")


if __name__ == "__main__":
    {"hear": hear, "tell": tell, "sample": sample, "draw": draw}[sys.argv[1]](*sys.argv[2:])
