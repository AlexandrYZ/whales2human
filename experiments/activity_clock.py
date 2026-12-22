"""T-801 correction. Apply the 078c limit before choosing control blocks."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gap_activity as ga
import gap_clock as gc


def before(t, shift):
    return (t+40-shift)*100-ga.OFF["078"] <= 1634600


def restrict(groups, shift=0):
    result = {}
    for tag, rows in groups.items():
        keep = [r for r in rows if tag[:3] != "078" or before(r.t, shift)]
        if tag[:3] == "078":
            for label, data in [("original", rows), ("retained", keep)]:
                long = sum(r.gap > 1.5 for r in data)
                print("pool", tag, label, long, len(data)-long)
        result[tag] = keep
    return result


def run(table, root, details):
    tracks = ga.read(table)
    norms = {tag: ga.sensors(root, tag)[1] for tag in ga.S06}
    for tag, (ticks, _) in sorted(tracks.items()):
        print("view", tag, len(ticks), ticks[0]/ga.S, ticks[-1]/ga.S, len(norms[tag]))
    full = ga.sample(tracks, root)
    print("original")
    old = ga.match(full)
    print("restricted")
    groups = restrict(full)
    main = ga.match(groups, details=details)
    gc.membership(old, main)
    print("prior controls")
    ga.match(groups, prior=True)
    print("match earlier growth")
    ga.match(groups, trend=True)
    print("omit April")
    ga.match({k: v for k, v in groups.items() if k[:3] != "091"})
    for shift in (-2, 2):
        print("rebuild", shift)
        new = ga.match(restrict(ga.sample(tracks, root, shift), shift), details=details)
        gc.membership(main, new)
    changes = gc.coda_shifts(root)
    for label, offsets in [("-2", dict.fromkeys(ga.OFF, -200)),
                           ("+2", dict.fromkeys(ga.OFF, 200)), ("coda", changes)]:
        print("move B", label)
        for (tag, _), pair in main.items():
            if tag == "078c":
                assert all(before(r.t, offsets["078"]/100) for r in pair)
        gc.fixed(main, norms, offsets, details)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    parser.add_argument("root", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    run(args.table, args.root, args.rows)
