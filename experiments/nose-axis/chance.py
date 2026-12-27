#!/usr/bin/env python3
"""Between two stays of the nose axis: how often would a tag in ANY place pass the check of rule 23? Asked by @crimeacs in #3765, after the result.

  python3 chance.py               reads gaps.csv and stays.csv beside it. Needs NumPy, no recordings. A second
Rule 23 lets a gap pass if level lies between the readings of the two noses, 10 degrees wider on each side. Two noses far apart hold it easily.
Here the tag sits in a random place and direction on a level whale, so the direction straight up is any point of a sphere.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE, WIDE, STEPS = Path(__file__).resolve().parent, np.sin(np.radians(10)), 200_000


def chance(apart):
    """Share of all places in which level lies between the readings of two noses this many degrees apart, 10 degrees wider on each side."""
    first = WIDE + (np.arange(STEPS) + .5) / STEPS * (1 - WIDE)                 # sine of the first reading, above 10 degrees. Even on a sphere
    reach = np.sqrt(1 - first ** 2) * np.sin(np.radians(apart))
    also = np.arccos(np.clip((WIDE - first * np.cos(np.radians(apart))) / reach, -1, 1)) / np.pi  # share of the circle on which the second is above it, too
    return 1 - 2 * float(also.mean()) * (1 - WIDE) / 2                          # both up or both down: the gap fails


def main():
    rows = {name: list(csv.DictReader(open(HERE / name, newline=""))) for name in ("gaps.csv", "stays.csv")}
    nose = lambda r: np.array([float(r["forward_" + k]) for k in "xyz"])
    odds, passed = np.array([1.0]), 0
    print("tag        from_s   to_s  noses apart  any place passes  passed  readings of a calm whale")
    for g in rows["gaps.csv"]:
        s = [r for r in rows["stays.csv"] if r["tag"] == g["tag"]]
        before, after = next(r for r in s if r["to_s"] == g["from_s"]), next(r for r in s if r["from_s"] == g["to_s"])
        apart = float(np.degrees(np.arccos(np.clip(nose(before) @ nose(after), -1, 1))))
        p, ok = chance(apart), float(g["holds_level"]) >= .5
        odds, passed = np.convolve(odds, [1 - p, p]), passed + ok
        far = "   neither within 10 of level" if ok and min(abs(int(g["before"])), abs(int(g["after"]))) > 10 else ""
        print(f"{g['tag']} {g['from_s']:>7} {g['to_s']:>6} {apart:12.0f} {p:17.0%} {'yes' if ok else 'no':>7} {int(g['before']):+6d} {int(g['after']):+4d}{far}")
    n = np.arange(len(odds))
    print(f"\n{passed} of {len(odds) - 1} gaps passed. Tags in random places would pass in {odds @ n:.1f}, and as often as this with p = {odds[passed:].sum():.0e}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        sys.exit(print(__doc__))
    main()
