"""Optimistic timing coverage only. See coverage-plan.md."""

import csv
from datetime import timedelta
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from match import CAMERA, EXPERIMENTS, boat_files, checked, rows, start


def extra_names(root):
    kinds = {}
    for _, r in rows(root / "S120/IPI_dataset.xlsx"):
        if r.get("A") == "2016":
            kinds.setdefault(r["D"].strip(), set()).add(r.get("B", ""))
    unknown = extra = 0
    for name, labels in kinds.items():
        if any(label.startswith("1") for label in labels):
            continue
        try:
            dt = start(name)
        except (ValueError, TypeError):
            unknown += 1
            continue
        extra += dt.date() in {day.date() for day, _ in CAMERA.values()}
    print("2016 names, other undated, other on the two dates:", len(kinds), unknown, extra)


def bounds(options):
    # Each state holds the dives that distinct files could already cover.
    possible = {frozenset()}
    for choices in options:
        possible |= {used | {dive} for used in possible for dive in choices}
    return sorted(set().union(*options)), max(map(len, possible))


def main(root):
    extra_names(root)
    files = list(boat_files(root))
    with checked(EXPERIMENTS / "labels-use/dives.csv").open() as f:
        dives = list(csv.DictReader(f))
    for tag, (origin, _) in CAMERA.items():
        periods = [(int(r["start_s"]), int(r["end_s"])) for r in dives
                   if r["tag"] == tag and int(r["max_depth_m"]) >= 200]
        for margin, full in ((120, False), (300, False), (120, True)):
            options = []
            for dt, times in files:
                if dt.date() == origin.date() and times:
                    seconds = (dt + timedelta(seconds=times[0]) - origin).total_seconds()
                    options.append({i for i, (a, b) in enumerate(periods, 1)
                                    if a - margin <= seconds <= (b if full else a + 600) + margin})
            reachable, maximum = bounds(options)
            print(tag, margin, "full" if full else "opening", "reachable, maximum:",
                  reachable, maximum)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
