#!/usr/bin/env python3
"""Counted after two reviewers had read the page. Nothing here was planned.

  later.py nights OUT            do trains of different nights come from one direction?
  later.py hours                 how much of the night and of the day is in the click tables at all
  later.py rows OUT              which rows of the table rule were heard, and the days that lose the mark "sperm"
  later.py pitch OUT SOUND CLICKS AUDIO_2 AUDIO_3    the sound from 100 Hz on, single clicks under the rule of test C, and the chorus the same way"""
import collections
import csv
import datetime
import gzip
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction

import numpy as np

import after
import ticks

VAC = ticks.SETS["virginia"]
KIND = lambda i: "slow" if ticks.SLOW[0] <= i < ticks.SLOW[1] else "usual" if ticks.USUAL[0] <= i < ticks.USUAL[1] else None


def nights(out, near=5, apart=7, draws=2000):
    """A night runs from 17 to 17 UTC. One train of each night is drawn, pairs of nights 1 to 7 apart are compared."""
    rng = np.random.default_rng(6); by = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in ticks.read(pathlib.Path(out) / "virginia-all.csv"):
        if KIND(r["interval"]): by[KIND(r["interval"]), r["recorder"]][(datetime.datetime.strptime(r["recording"], "%Y%m%dT%H%M%SZ") - datetime.timedelta(hours=17)).toordinal()].append(r["bearing"])
    def share(kind, again):
        hit = n = 0
        for rec in VAC:
            days = np.array(sorted(by[kind, rec])); days = rng.choice(days, len(days)) if again else days; b = np.array([rng.choice(by[kind, rec][d]) for d in days]); gap = abs(days[:, None] - days[None]); use = np.triu(gap, 1) > 0; use &= gap <= apart
            hit += (abs(ticks.turn(b[:, None], b[None])) <= near)[use].sum(); n += use.sum()
        return hit / n
    got = {k: (np.mean([share(k, False) for _ in range(300)]), np.array([share(k, True) for _ in range(draws)])) for k in ("slow", "usual")}
    for k, (m, d) in got.items(): print(f"{k}: trains of two nights 1 to {apart} apart come from within {near} degrees in {m:.1%} ({np.percentile(d, 2.5):.1%} to {np.percentile(d, 97.5):.1%}) of pairs. By chance {2 * near / 360:.1%}")
    d = got["slow"][1] - got["usual"][1]; print(f"difference {np.percentile(d, 2.5):.1%} to {np.percentile(d, 97.5):.1%}")
    print("the fullest direction, picked after looking: the stretch of 15 nights and the 10 degrees that hold most slow trains")
    for rec in VAC:
        B, best = by["slow", rec], (0,)
        for start in sorted(B):
            b = np.array([x for d in range(start, start + 15) for x in B.get(d, [])])
            for way in range(-180, 180, 2):
                k = int((abs(ticks.turn(b, way)) <= near).sum()); best = max(best, (k, start, way, len(b)))
        k, start, way, n = best; span = range(start, start + 15); inside = sum(any(abs(ticks.turn(x, way)) <= near for x in B.get(d, [])) for d in span); u = [x for d in span for x in by["usual", rec].get(d, [])]
        print(f"{rec}, {datetime.date.fromordinal(start)} and 14 nights more, direction {way % 360}: {k} of {n} slow trains, on {inside} of the {sum(bool(B.get(d)) for d in span)} nights with any; usual trains {sum(abs(ticks.turn(x, way)) <= near for x in u)} of {len(u)}")


def hours():
    made, heard, month = collections.Counter(), collections.Counter(), collections.defaultdict(lambda: [0, 0])
    for n in VAC:
        for r in csv.DictReader(gzip.open(ticks.MINUTES / f"hours/{n}.csv.gz", "rt")):
            dark = after.sun(r["hour"] + "3000Z", 0) < -0.8; a, b = int(r["recordings"]), int(r["listened"]); month[n, r["hour"][:6]][0] += a; month[n, r["hour"][:6]][1] += b
            if "03" <= r["hour"][4:6] <= "07": made[dark] += a; heard[dark] += b
    print(f"March to July: {sum(made.values())} recordings made, {made[True] / sum(made.values()):.0%} of them by night. {sum(heard.values())} in the tables, {heard[True] / sum(heard.values()):.0%} by night: {heard[True] / made[True]:.0%} of the night recordings and {heard[False] / made[False]:.0%} of the day recordings")
    for n in VAC: print(f"{n}, in the tables of all made, by month: " + ", ".join(f"{m[:4]}-{m[4:]} {b}/{a}" for (k, m), (a, b) in sorted(month.items()) if k == n))


def rows(out):
    known = collections.defaultdict(list); days = {(r["recorder"], r["day"]): r for r in csv.DictReader(open(ticks.MINUTES / "days.csv"))}; count = collections.Counter(); marked = lambda v: bool(v) and sum(r["pulses"] != "" for r in v) / len(v) >= 0.15
    for f in ("virginia", "listed", "fresh"):
        for r in ticks.read(pathlib.Path(out) / f"{f}-measured.csv"): known[r["recorder"], r["recording"]].append(r)
    like = lambda r: bool(r["interval"] and r["low"]) and float(r["interval"]) >= 1.4 and float(r["low"]) >= 0.9
    for n in VAC:
        by = collections.defaultdict(list)
        for r in csv.DictReader(gzip.open(ticks.MINUTES / f"whales/{n}.csv.gz", "rt")):
            if r["interval"]: by[r["recording"][:8]].append(r)
        for day, v in sorted(by.items()):
            hit = [r for r in v if like(r)]; heard = []
            for r in hit:
                k = [k for k in known[n, r["recording"]] if abs(ticks.turn(float(r["bearing"]), k["bearing"])) <= 10 and abs(np.log(float(r["interval"]) / k["interval"])) < 0.15]; heard.append("not heard" if not k else "double" if ticks.double(k[0]) else "no double click")
            count.update(heard)
            if hit and days.get((n, day), {}).get("kind") == "sperm" and not marked([r for r in v if not like(r)]):
                all_day = [k for (a, b), x in known.items() if a == n and b[:8] == day for k in x if k["role"] != "usual"]; print(f"{n} {day}: loses the mark. Its rows: {', '.join(heard)}. Slow trains heard that day: {len(all_day)}, double {sum(map(ticks.double, all_day))}. Share of its hours marked for sperm whales by JASCO: {days[n, day]['jasco_sperm'] or 'not in the list'}")
    print("rows of the rule:", ", ".join(f"{a} {b}" for a, b in sorted(count.items())))


EDGES = ((100, 300), (300, 600), (600, 1000), (1000, 1500), (1500, 2000), (2000, 2500), (2500, 3500), (3500, 4300), (4300, 5500), (5500, 7500))


def look(x, rate, at):
    """Spectrum of clicks at the times `at`: dB over the sound 40 to 120 ms before, by band, and the centre of the energy from 1 to 4.3 kHz with the background taken off"""
    n = int(0.032 * rate); w = np.hanning(n); f = np.fft.rfftfreq(n, 1 / rate); p = lambda i: abs(np.fft.rfft(x[i:i + n] * w)) ** 2
    at = [int(t * rate) - n // 4 for t in at]; at = [i for i in at if i - int(0.12 * rate) > 0 and i + n < len(x)]
    if len(at) < 5: return None
    click = np.median([p(i) for i in at], 0); quiet = np.median([p(i - int(d * rate)) for i in at for d in (0.04, 0.08, 0.12)], 0); band = lambda s, a, b: s[(f >= a) & (f < b)].mean(); use = (f >= 1000) & (f < 4300); e = np.maximum(click - quiet, 0)[use]
    return [10 * np.log10(band(click, a, b) / band(quiet, a, b)) if b <= rate / 2 else np.nan for a, b in EDGES], (e * f[use]).sum() / e.sum() / 1000


def alone(y, at):
    """The rule of test C on single clicks of one hydrophone, 1.5 to 4.3 kHz, as chorus.py uses it"""
    r = np.array([ticks.twin(np.stack([y] * 4), np.array([t])) for t in at if 0.02 < t < len(y) / ticks.FS - 0.05]).reshape(-1, 3); d = (r[:, 0] > ticks.TWIN) & (r[:, 2] < ticks.THIRD); return len(r), int(d.sum()), int((d & (r[:, 1] >= 4) & (r[:, 1] <= 4.5)).sum())


def train(job):
    import soundfile
    from scipy.signal import butter, sosfiltfilt
    (n, rec, bearing), at, path = job; x = soundfile.read(path, always_2d=True)[0][:, 0]; y = sosfiltfilt(butter(4, [1500, 4300], "band", fs=ticks.FS, output="sos"), x); return look(x, ticks.FS, at), alone(y, at[np.linspace(0, len(at) - 1, min(20, len(at))).astype(int)])


def pitch(out, sound, clicks, *chorus):
    import soundfile
    from scipy.signal import butter, find_peaks, hilbert, resample_poly, sosfiltfilt
    show = lambda name, got: print(f"{name}: dB over the background " + ", ".join(f"{a}-{b} Hz {v:.0f}" for (a, b), v in zip(EDGES, np.nanmedian([g[0] for g in got], 0)) if v == v) + f". Centre from 1 to 4.3 kHz {np.median([g[1] for g in got]):.2f} kHz")
    data = ticks.read(pathlib.Path(out) / "virginia-measured.csv")
    for n in VAC:
        want = {r["recording"] for r in data if r["recorder"] == n}; times = {(rec, v["first"], v["last"], v["bearing"]): t for rec, end, c in ticks.tables(clicks, n) if rec in want for v, t in ticks.trains(end, c)}
        for name, ok in (("double", lambda r: r["role"] == "slow" and ticks.double(r)), ("usual", lambda r: r["role"] == "usual" and not ticks.double(r))):
            day = {}
            for r in sorted((r for r in data if r["recorder"] == n and ok(r)), key=lambda r: r["loud"]): day[r["recording"][:8]] = r
            use = sorted(day.values(), key=lambda r: -r["loud"])[:14]; jobs = [((n, r["recording"], r["bearing"]), times[r["recording"], int(r["first"]), int(r["last"]), r["bearing"]], pathlib.Path(sound) / f"{n}.{r['recording']}.flac") for r in use]
            with ProcessPoolExecutor(3) as pool: got = list(pool.map(train, jobs))
            show(f"{n}, {name}, loudest train of {len(jobs)} days", [g[0] for g in got if g[0]]); s = np.sum([g[1] for g in got], 0); print(f"   single clicks by the rule of test C: {s[1]} of {s[0]} double ({s[1] / s[0]:.0%}), {s[2]} with a delay of 4.0 to 4.5 ms ({s[2] / s[0]:.0%})")
    for path in chorus:
        x, rate = soundfile.read(path, always_2d=True); x = x[:, 0]; q = Fraction(ticks.FS, int(rate)).limit_denominator(4000); y = sosfiltfilt(butter(4, [1500, 4300], "band", fs=ticks.FS, output="sos"), resample_poly(x, q.numerator, q.denominator)); e = np.convolve(abs(hilbert(y)), np.ones(16) / 16, "same")
        show(f"New Jersey, {pathlib.Path(path).name}, loud pulses", [look(x, rate, find_peaks(e, height=8 * np.median(e), distance=320)[0] / ticks.FS)])


if __name__ == "__main__": {"nights": nights, "hours": hours, "rows": rows, "pitch": pitch}[sys.argv[1]](*sys.argv[2:])
