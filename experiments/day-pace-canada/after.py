"""After the score, so exploratory: how near the edge is the answer, and do the six stations agree? python3 after.py TABLES"""

import collections
import concurrent.futures
import gzip
import json
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import day_pace as p
import daylight

DEALS = 5000
SEEDS = 200
LOCAL = 3.5  # hours by which the names would be behind world time if they were local


def difference(y, solar, group, n):
    day, evening = p.sides({"solar": solar})
    mean = lambda k: np.bincount(group[k], y[k], n) / np.maximum(np.bincount(group[k], minlength=n), 1)
    return mean(day) - mean(evening)


def line(name, r):
    print(f"{name:38s} {100 * np.expm1(r[0]):+5.1f}% ({100 * np.expm1(r[1][0]):+.1f} to {100 * np.expm1(r[1][1]):+.1f}), {r[2]} by day, {r[3]} in the evening, {r[4]} weeks")


def by_text(path):
    """The logarithm of the middle interval, as the plan says. The score took the middle of the logarithms."""
    out = {}
    with gzip.open(path, "rt") as lines:
        for r in map(json.loads, lines):
            whale = [q for q in r.get("pieces") or [] if q]
            if len(whale) >= p.MINUTES:
                out[p.when(r["file"])] = np.log(np.median(np.exp(np.concatenate([p.steady(np.array(q["tc"])) for q in whale]))))
    return out


def room(r, c):
    """How far the lower end is from the line of 5%. Below 0 it is "not clear"."""
    return r[1][0] + min(0, p.CROWD * c[1][0]) - p.MARGIN[1] - p.EDGE


def edge(d, folder):
    a, c = p.part(d, np.isfinite(d["pace"]) & d["calm"]), p.part(d, np.isfinite(d["company"]))
    y, second, quick = daylight.usual(a), daylight.usual(c, c["company"]), a["pace"] < np.log(1.4)
    score = lambda y, seed=0: (daylight.contrast(a, y, seed=seed), daylight.contrast(c, second, seed=seed), daylight.contrast(a, y, quick, seed=seed))
    r, m, slow = score(y)
    print("How near the edge")
    print(f"as scored: {r[0]:+.6f} ({r[1][0]:+.6f} to {r[1][1]:+.6f}), {p.answer(r, m, slow)}, room {room(r, m):.5f}, without the correction for company {room(r, (0, (0, 0))):.5f}")
    with concurrent.futures.ProcessPoolExecutor(2) as pool:
        text = {k: v for part in pool.map(by_text, sorted(pathlib.Path(folder).glob("*/*part-*.jsonl.gz"))) for k, v in part.items()}
    b = np.array([text[k] for k in zip(a["device"], a["t"])])
    r, m, slow = score(daylight.usual(dict(a, pace=b)))
    print(f"by the plan's text: {r[0]:+.6f} ({r[1][0]:+.6f} to {r[1][1]:+.6f}), {p.answer(r, m, slow)}, room {room(r, m):.5f}")
    many = [score(y, seed) for seed in range(SEEDS)]
    rooms = [room(r, m) for r, m, _ in many]
    print(f"{SEEDS} seeds: {dict(collections.Counter(p.answer(*v) for v in many))}, room {min(rooms):.5f} to {max(rooms):.5f}, middle {np.median(rooms):.5f}")


def main(folder):
    d = p.load(folder, True)
    edge(d, folder)
    d = p.part(d, np.isfinite(d["pace"]) & d["calm"])
    y = daylight.usual(d)
    d, y = p.part(d, np.isfinite(y)), y[np.isfinite(y)]
    print("\nEach deployment")
    for u in np.unique(d["unit"]):
        line(u, daylight.contrast(d, y, d["unit"] == u))
    at = d["station"] == "stn16"
    print("\nStation 16 and the other five")
    for name, k in (("station 16", at), ("  below 0.8 s", at & (d["pace"] < np.log(0.8))), ("  below 0.65 s", at & (d["pace"] < np.log(0.65))), ("the other five", ~at), ("the other five, below 0.8 s", ~at & (d["pace"] < np.log(0.8)))):
        line(name, daylight.contrast(d, y, k))
    late = dict(d, solar=(d["solar"] + LOCAL) % 24)
    for name, k in (("station 16", at), ("the other five", ~at), ("all six", at | ~at)):
        line(f"  {name}, if names were local time", daylight.contrast(late, y, k))
    for name, k in (("station 16", at), ("the other five", ~at)):
        print(f"{name} by solar hour, log:", " ".join(f"{h}-{h + 3}h {y[k & (d['solar'] // 3 == h // 3)].mean():+.3f}" for h in range(0, 24, 3)))
    stations, station = np.unique(d["station"], return_inverse=True)
    size = np.bincount(station)
    rest = stations != "stn16"

    def spread(v, k):
        return np.sqrt(np.average((v[k] - np.average(v[k], weights=size[k])) ** 2, weights=size[k]))

    real = difference(y, d["solar"], station, len(stations))
    print(f"\nChance: all hours of a day, or of a week, of a deployment turned by one random amount, {DEALS} times")
    for name, block in (("each day", d["day"]), ("each week", p.week(d))):
        _, b = np.unique(block, return_inverse=True)
        r = np.random.default_rng(0)
        deals = np.array([difference(y, (d["solar"] + r.uniform(0, 24, b.max() + 1)[b]) % 24, station, len(stations)) for _ in range(DEALS)])
        for label, k in (("six stations", rest | ~rest), ("without station 16", rest)):
            s = np.array([spread(v, k) for v in deals])
            print(f"  {name}, {label}: apart by {spread(real, k):.3f}, by chance {np.median(s):.3f}, 95% below {np.quantile(s, 0.95):.3f}, largest {s.max():.3f}, as far or farther {(s >= spread(real, k)).sum()}")


if __name__ == "__main__":
    main(sys.argv[1])
