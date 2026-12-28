"""Would a whale that clicks fast still be found if it clicked half as fast? For each fast track of the tables: halved.csv. The rules are in halved-plan.md

    python3 halved.py table OUT PROCESSES     OUT: what listen.py kept, OUT/RECORDER/*.npz. No sound is needed
    python3 halved.py check MIXES CHOSEN.json the same on the mixes of found.py, where every second click was silenced in the sound: do both ways say the same?

    python3 halved.py entrance                the planned question, from halved.csv and the tables

Every second click of the track is taken out of the list of clicks, once the even and once the odd ones, with all else that comes from its bearing until its next click. Then the whales of the
recording are looked for as before"""

import csv
import gzip
import json
import multiprocessing
import pathlib
import sys

import found
import listen
import numpy as np
import pace
import tables
from listen import lander

FAST = 0.66  # s from click to click at most: halved it is as slow as the slow ones
LIMIT, CLOSE = 0.10, 0.15  # how near nothing both ends of a range have to lie: list against sound, faint against loud
BESIDE = 10  # degrees of bearing around the whale in which its clicks and their echoes off the surface come in


def without(d, cal, whale, first):
    """The clicks of the recording without every second one of this whale, and those of its own that are left"""
    s, g, t = whale
    slots, heard = found.every(t)
    usual = np.median(np.diff(slots))
    begin = slots - np.where(heard, 0.01, 0.2 * usual)
    end = np.minimum(np.r_[begin[1:], slots[-1] + usual], begin + 3 * usual)
    k = np.searchsorted(begin, d[:, 0], side="right") - 1
    inside = (k >= 0) & (d[:, 0] < end[np.maximum(k, 0)]) & (k % 2 == first)
    v = d[:, 2:5].astype(float) @ cal["T"].T
    side = lander.azel(v / np.maximum(np.linalg.norm(v, axis=1), 1e-9)[:, None], cal["up"])[0]
    way = np.interp(d[:, 0], s, np.unwrap(lander.azel(g, cal["up"])[0], period=360))
    gone = inside & (found.off(side, way) <= BESIDE)
    return d[~gone], slots[heard & (np.arange(len(slots)) % 2 != first)]


def again(d, cal, seconds, left):
    """Is a whale found of whose clicks half or more are these? And is it good for questions of pace?"""
    for *_, t in tables.alone(listen.whales(d, cal, seconds)):
        if len(left) > 1 and np.mean(np.abs(left[np.clip(np.searchsorted(left, t), 1, len(left) - 1)[:, None] - [1, 0]] - t[:, None]).min(1) < found.SAME_CLICK) >= 0.5:
            steady = pace.pace(t)[0]
            return True, len(steady) >= pace.LEAST and 0.5 <= tables.uneven(t, np.median(steady)) < 10
    return False, False


def one(job):
    recorder, name, path = job
    cal = listen.array(recorder, name.split(".")[1])
    with np.load(path) as z:
        d, seconds = z["d"], len(z["noise"])
    rows = []
    for i, whale in enumerate(tables.alone(listen.whales(d, cal, seconds))):
        usual = np.median(steady) if len(steady := pace.pace(whale[2])[0]) else np.inf
        if usual <= FAST:
            says = np.array([again(*(lambda e, left: (e, cal, seconds, left))(*without(d, cal, whale, first))) for first in (0, 1)])
            rows.append([recorder, name.split(".")[1], i, f"{usual:.3f}", *says.sum(0)])
    return rows


def table(out, processes):
    jobs = []
    for recorder, r in listen.recorders().items():
        with gzip.open(listen.HERE / "whales" / f"{recorder}.csv.gz", "rt") as f:
            names = sorted({w["recording"] for w in csv.DictReader(f) if w["interval"] and float(w["interval"]) <= FAST})
        jobs += [(recorder, f"{r['amar']}.{n}", str(pathlib.Path(out) / recorder / f"{r['amar']}.{n}.npz")) for n in names]
    with multiprocessing.Pool(int(processes)) as pool, open(listen.HERE / "halved.csv", "w", newline="") as f:
        o = csv.writer(f, lineterminator="\n")
        o.writerow("recorder recording whale interval found_at_half paced_at_half".split())
        for rows in pool.imap(one, jobs, chunksize=8):
            o.writerows(rows)


def compare(job):
    path, kind = job
    recorder, stamp = pathlib.Path(path).stem.split("_")
    cal, rows = listen.array(recorder, stamp), []
    with np.load(path) as z:
        seconds = int(z["seconds"])
        for level in found.LEVELS:
            whole, t = z[f"d all {level}"], z["true all"]
            share = lambda w: np.mean(np.abs(t[np.clip(np.searchsorted(t, w[2]), 1, len(t) - 1)[:, None] - [1, 0]] - w[2][:, None]).min(1) < found.SAME_CLICK)
            whale = next((w for w in tables.alone(listen.whales(whole, cal, seconds)) if share(w) >= 0.5), None)
            by_list = [again(*(lambda e, left: (e, cal, seconds, left))(*without(whole, cal, whale, first))) for first in (1, 0)] if whale else [(False, False)] * 2
            for version, says in zip(("half", "other half"), by_list):
                rows.append([recorder, stamp, level, whale is not None, *says, *again(z[f"d {version} {level}"], cal, seconds, z[f"true {version}"])])
    return rows


def check(mixes, chosen):
    fast = {(c["recorder"], c["recording"].split(".")[1]) for c in json.loads(pathlib.Path(chosen).read_text()) if c["kind"] == "fast"}
    jobs = [(str(p), "fast") for p in sorted(pathlib.Path(mixes).glob("*.npz")) if tuple(p.stem.split("_")) in fast]
    with multiprocessing.Pool(6) as pool:
        rows = np.array([r[2:] for x in pool.imap(compare, jobs) for r in x], float)
        whales = np.array([k for k in range(len(jobs)) for _ in range(2 * len(found.LEVELS))])
    print(f"{len(jobs)} fast whales. Found with every second click taken out of the list, and with every second one silenced in the sound")
    for level in found.LEVELS:
        r = rows[rows[:, 0] == level]
        print(f"   {level:2d} dB: found whole {r[:, 1].mean():4.0%} | halved in the list {r[:, 2].mean():4.0%}, in the sound {r[:, 4].mean():4.0%}, the same answer in {np.mean(r[:, 2] == r[:, 4]):.0%} | good for pace {r[:, 3].mean():4.0%}, {r[:, 5].mean():4.0%}")
    k = np.isin(rows[:, 0], found.MARK)
    draw = np.random.default_rng(1).integers(len(jobs), size=(10000, len(jobs)))
    for name, a, b in (("found", 2, 4), ("good for pace", 3, 5)):
        by = np.array([(rows[k & (whales == w)][:, a] - rows[k & (whales == w)][:, b]).mean() for w in range(len(jobs))])
        low, high = np.percentile(by[draw].mean(1), [2.5, 97.5])
        print(f"{', '.join(map(str, found.MARK))} dB together, {name}: in the list {rows[k][:, a].mean():.1%}, in the sound {rows[k][:, b].mean():.1%}, difference {by.mean():+.1%} ({low:+.1%} to {high:+.1%}): " + ("the list does as the sound" if -LIMIT < low and high < LIMIT else "NOT SHOWN that the list does as the sound"))


def entrance():
    import datetime

    halves = {(r["recorder"], r["recording"], r["whale"]): int(r["paced_at_half"]) for r in csv.DictReader(open(listen.HERE / "halved.csv"))}
    other = {(r["recorder"], r["day"]) for r in csv.DictReader(open(listen.HERE / "days.csv")) if r["kind"] == "other"}
    rows = []  # loudness, week, fast as found, fast as if it clicked half as fast, slow
    for recorder in ("2022", "2023", "2024"):
        fit = {r["recording"]: float(r["fit"] or 0) for r in found.read("recordings", recorder)}
        for w in found.read("whales", recorder):
            if (recorder, w["recording"][:8]) in other or fit[w["recording"]] < 70 or not w["interval"] or int(w["steady"]) < 60 or not 0.5 <= float(w["uneven"] or 99) < 10:
                continue
            interval, year_week = float(w["interval"]), datetime.datetime.strptime(w["recording"][:8], "%Y%m%d").strftime("%G%V")
            fast = interval <= 0.6
            rows.append([float(w["loud"]), int(year_week), fast, halves[recorder, w["recording"], w["whale"]] / 2 if fast else 0, interval >= 0.8])
    rows = np.array(rows, float)
    weeks, at = np.unique(rows[:, 1], return_inverse=True)
    draw = np.random.default_rng(1).integers(len(weeks), size=(10000, len(weeks)))
    print(f"Entrance of the Gulf of Maine, {len(rows)} whales of a recording good for questions of pace, in {len(weeks)} weeks. Share of fast ones (0.6 s or less) among fast and slow (0.8 s or more)")
    shares = {}
    for name, low, high in (("up to 18 dB", 0, 18), ("18 to 22 dB", 18, 22), ("over 22 dB", 22, 99)):
        k = (rows[:, 0] > low) & (rows[:, 0] <= high)
        sums = np.stack([np.bincount(at[k], rows[k, c], len(weeks)) for c in (2, 3, 4)], 1)
        for how, c in (("as found", 0), ("made as hard to find as slow ones", 1)):
            drawn = sums[draw].sum(1)
            v, b = sums[:, c].sum() / (sums[:, c] + sums[:, 2]).sum(), drawn[:, c] / np.maximum(drawn[:, c] + drawn[:, 2], 1e-9)
            shares[name, how] = v, b
            print(f"   `loud` {name}, {how}: {v:.0%} ({np.percentile(b, 2.5):.0%} to {np.percentile(b, 97.5):.0%}), {sums[:, c].sum():.0f} fast, {sums[:, 2].sum():.0f} slow")
    for how in ("as found", "made as hard to find as slow ones"):
        (v, b), (u, c) = shares["up to 18 dB", how], shares["over 22 dB", how]
        low, high = np.percentile(b - c, [2.5, 97.5])
        reads = "the faint ones are fast more often" if low > 0 else "the difference was our program" if -CLOSE < low and high < CLOSE else "cannot be told"
        print(f"faint less loud, {how}: {v - u:+.0%} ({low:+.0%} to {high:+.0%})" + (f". By the plan: {reads}" if how != "as found" else ""))


if __name__ == "__main__":
    if sys.argv[1:2] == ["table"] and len(sys.argv) == 4:
        table(*sys.argv[2:])
    elif sys.argv[1:2] == ["check"] and len(sys.argv) == 4:
        check(*sys.argv[2:])
    elif sys.argv[1:] == ["entrance"]:
        entrance()
    else:
        sys.exit(__doc__)
