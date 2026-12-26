#!/usr/bin/env python3
"""Counted after the page had been read by reviewers. Nothing here was planned.

  later.py nights OUT            do trains of different nights come from one direction?
  later.py hours                 how much of the night and of the day is in the click tables at all
  later.py rows OUT              which rows of the table rule were heard, and the days that lose the mark "sperm"
  later.py others OUT CLICKS SOUND    the slow trains that fail the rule of test C: again with an earlier window, and their early echoes
  later.py cases NEXT CLICKS SOUND [TABLE.csv]    are the slow trains in the forecasts of T-3642 the double click, and its slope without those; NEXT is experiments/next-way-elsewhere of #3642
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
EARLY = 160          # samples, 10 ms: where the window of test C begins if the time in the table is that of the second beat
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


def rule(y, t, lead=32):
    """Test C on one train: likeness of a second beat, its delay in ms, double or not"""
    same, apart, third = ticks.twin(y, t, lead); return same, apart, ticks.double(dict(twin=same, third=third))


def again(job):
    import soundfile
    folder, name, rec, times = job; x, _ = soundfile.read(pathlib.Path(folder) / f"{name}.{rec}.flac", dtype="float32", always_2d=True); y = ticks.filtered(x.T, ticks.BANDS["high"][0]); return [rule(y, t, EARLY)[2] for t in times]


def others(out, clicks, sound):
    name = lambda r: (r["recorder"], r["recording"], int(r["first"]), int(r["last"]), r["bearing"]); slow, early = {}, {}
    for f in ("virginia", "listed", "fresh"): slow.update({name(r): ticks.double(r) for r in ticks.read(pathlib.Path(out) / f"{f}-measured.csv") if r["role"] != "usual"})
    fail = {k for k, d in slow.items() if not d}; want = {k[:2] for k in fail}; jobs = []
    for n in VAC:
        for rec, end, c in ticks.tables(clicks, n):
            if (n, rec) in want: jobs.append(([k for v, _ in ticks.trains(end, c) for k in [(n, rec, v["first"], v["last"], v["bearing"])] if k in fail], (sound, n, rec, [t for v, t in ticks.trains(end, c) if (n, rec, v["first"], v["last"], v["bearing"]) in fail])))
    with ProcessPoolExecutor(4) as pool:
        for (names, _), got in zip(jobs, pool.map(again, [j for _, j in jobs])): early.update(zip(names, got))
    print(f"{len(slow)} different slow trains measured, {len(fail)} fail test C. With the window begun 10 ms before the click, not 2, {sum(early.values())} of {len(early)} of these pass")
    groups = collections.defaultdict(dict)
    for r in (r for s in ("virginia,listed", "fresh") for r in after.load(out, s)):
        k = name(r); g = ("usual" if r["role"] == "usual" else "double by test C" if slow[k] else "double with the earlier window only" if early[k] else "double with neither")
        e = np.convolve(r["after"], np.ones(80) / 80, "valid")[3200 + 240:3200 + 960 - 80]
        if r["role"] != "usual" or not ticks.double(r): groups[g][k] = 10 * np.log10(max(e.max(), 1e-5))
    for g, v in groups.items(): v = np.array(list(v.values())); print(f"  {g}: {len(v)} trains, loudest 5 ms from 15 to 60 ms after the click {np.median(v):.1f} dB (middle train), above -20 dB in {(v > -20).sum()}")


def scored(folder):
    """The scored forecasts of T-3642 at its seven other places, and those with a slow train"""
    sys.path.insert(0, folder); import live
    here = pathlib.Path(folder); every = [r for r in live.load(here / "forecasts", live.FAMILIES["seven other places"]) if r["next"] == r["next"]]
    return live, every, {key(r): r for r in csv.DictReader(open(here / "odd-trains.csv")) if max(float(r["own_s"]), float(r["slowest_neighbour_s"])) >= 1.5}


def key(r):
    return r["recorder"], r["recording"], int(r.get("c", r.get("half_minute"))), float(r["bearing"])


def heard_before(job):
    """Slow tracks of one recording: clicks of the four minutes before a forecast, as in find() of T-3642, and the rule of test C on them"""
    import live
    import soundfile
    folder, name, rec, end, t, b, loud, rows = job; x, _ = soundfile.read(pathlib.Path(folder) / f"{name}.{rec}.flac", dtype="float32", always_2d=True); y = ticks.filtered(x.T, ticks.BANDS["high"][0]); out = []; tracks = live.follow(t, b, loud, int(end // live.BIN))
    for r in rows:
        c = r["c"]; roles = [("whale", r["bearing"])] + [("neighbour", a) for a, _ in r["near"]]
        for tr in tracks:
            past = [k for k in tr["way"] if c - live.BACK <= k < c]
            if len(past) < 3: continue
            role = [n for n, a in roles if abs(ticks.turn(tr["way"][max(past)], a)) < 0.01]
            if not role: continue
            at, db = (np.concatenate(v) for v in zip(*[(a[m], d[m]) for a, d in tr["t"] for m in [(a >= (c - live.BACK) * live.BIN) & (a < c * live.BIN)]]))
            if live.steady(at, db)[0] < 1.5: continue
            keep = []
            for i in np.lexsort((at, -db)):
                if all(abs(at[i] - k) >= live.CLOSE for k in keep): keep.append(at[i])
            out.append((key(r), role[0], len(keep), *rule(y, np.sort(keep)), *rule(y, np.sort(keep), EARLY)))
    return out


def cases(folder, clicks, sound, table=None):
    live, every, odd = scored(folder); slow = [r for r in every if key(r) in odd]; by = collections.defaultdict(list); of = collections.defaultdict(list)
    print(f"{len(every)} forecasts of T-3642, {len(slow)} with a slow train, from {len({key(r)[:2] for r in slow})} recordings on {len({r['day'] for r in slow})} days")
    for r in slow:
        if r["recorder"] in VAC: by[r["recorder"], r["recording"]].append(r)
    jobs = [(sound, n, rec, end, t, b, loud, by[n, rec]) for n in VAC for rec, end, t, b, loud in live.tables(clicks, n) if (n, rec) in by]
    ticks.fetch("cases", by, sound)
    with ProcessPoolExecutor(4) as pool:
        for g in (x for v in pool.map(heard_before, jobs) for x in v): of[g[0]].append(g[1:])
    double, wider = ({k for k, v in of.items() if any(g[i] for g in v)} for i in (4, 7)); wider |= double
    if table:
        with open(table, "w") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(("recorder", "recording", "half_minute", "bearing", "double_click", "earlier_window")); w.writerows((*k, int(k in double), int(k in wider)) for k in sorted(of))
    print(f"  {sum(map(len, by.values()))} at the two recorders, all slow trains of {len(of)} heard, with the clicks before the forecast alone: double click in {len(double)}, from {len({k[:2] for k in double})} recordings, none in {len(of) - len(double)}, from {len({k[:2] for k in of if k not in double})}. Not heard, at other recorders: {len(slow) - len(of)}")
    print(f"  by that rule or with its window begun 10 ms before the click, not 2: double click in {len(wider)}, from {len({k[:2] for k in wider})} recordings, none in {len(of) - len(wider)}, from {len({k[:2] for k in of if k not in wider})}")
    for k, v in sorted(of.items()): print(f"  {k[0]} {k[1]} half minute {k[2]}, whale at {k[3]:.0f}: " + "; ".join(f"{g[0]} {g[1]} clicks, second beat {g[2]:.3f} after {g[3]:.2f} ms, {'double' if g[4] else 'no'}, with the earlier window {g[5]:.3f}, {'double' if g[7] else 'no'}" for g in v))
    print("slope of T-3642 by its own program")
    for name, out in (("all", ()), ("without the double clicks", double), ("without those of either window", wider), ("without all slow trains", odd)):
        T = live.Table([r for r in every if key(r) not in out]); live.say(f"  {name} ({len(T.next)})", live.slope(T.next.clip(-live.MOST, live.MOST), T.way, T.own + [T.spin], T.week))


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


if __name__ == "__main__": {"nights": nights, "hours": hours, "rows": rows, "others": others, "cases": cases, "pitch": pitch}[sys.argv[1]](*sys.argv[2:])
