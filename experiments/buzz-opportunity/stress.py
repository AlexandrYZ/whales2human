"""Post-score checks. Never use a future duration to issue a forecast."""

import sys
from pathlib import Path
from statistics import mean

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit import GROUPS, WINDOW, Track, eligible, forecast, paired, read


def fit(a, b, pairs):
    # Apply each restriction to both arms at exactly the same control time.
    counts = [0, 0, 0, 0]
    for p in pairs:
        t = b.first + p.issue * 1000
        u = b.first + p.control * 1000
        for arm, (origin, h) in enumerate(((t, p.exposed), (u, p.earlier))):
            if h >= p.limit:
                continue
            s = u + h
            copy = s >= t - 180000 and any(abs(s - x) <= 2000 for x in a.starts(t))
            end = min(y for x, y in b.buzz if x == origin + h)
            duration = end - origin - h
            fits = s + duration <= t - max(10000, p.age - 60000)
            if arm and (copy or not fits):
                raise ValueError("Actual control rejected")
            counts[arm] += not copy
            counts[arm + 2] += not copy and fits
    return counts


def errors(a, b):
    for x, y in ((a, b), (b, a)):
        past = []
        for r in eligible(x, y):
            if r.wait is not None:
                ps = forecast(r, past)[2]
                yield [(p - (r.wait < WINDOW)) ** 2 for p in ps]
                past.append(r)


def sweep(tracks, m, e):
    fixed = [list(errors(tracks[g + "a"], tracks[g + "b"])) for g in ("182", "186")]
    sizes, deltas, passes = [], [], 0
    for sec in range(151):
        a = Track(m["259a"], e["259a"], sec * 1000)
        changed = list(errors(a, tracks["259b"]))
        samples = fixed + [changed]
        sizes.append(sum(map(len, samples)))
        if not all(samples):
            raise ValueError("Revisit group support")
        scores = [list(map(mean, zip(*sample))) for sample in samples]
        deltas.append(mean(now - base for base, now, old in scores))
        passes += all(
            sum(row[1] - row[rival] for j, row in enumerate(scores) if j != omit) < 0
            for rival in (0, 2) for omit in (None, 0, 1, 2)
        )
    print("259a clock sweep: scored windows, recent minus history, full passes")
    print(min(sizes), max(sizes), f"{min(deltas):+.8f}", f"{max(deltas):+.8f}", passes)


if __name__ == "__main__":
    minutes, events = read(sys.argv[1])
    tracks = {i: Track(minutes[i], events[i]) for i in minutes}
    results = []
    print("A B pairs after_copy controls after_duration controls")
    for group in GROUPS:
        tags = group.split()
        for i, j in zip(tags, tags[1:] + tags[:1]):
            a, b = tracks[i], tracks[j]
            pairs = paired(a, b)[1]
            if pairs:
                results.append([len(pairs), *fit(a, b, pairs)])
                print(i, j, *results[-1])
    print("all", *map(sum, zip(*results)))
    sweep(tracks, minutes, events)
