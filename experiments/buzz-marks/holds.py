"""Which click lists of S429C hold the clicks of buzzes, and which leave them out?

python3 -I holds.py CLALL TAGS [holds.csv]

CLALL is clall.txt, TAGS is ListOfTagsUsed.txt (both S429C). A buzz is five or more gaps in a row under 0.2 s. Prints how many
lists hold which share of their clicks in buzzes, for each sea, and can write a row for each list. Needs NumPy and pandas, takes
ten seconds.
"""
import csv
import sys

import numpy as np
import pandas as pd

LONG, FAST = 5, .2                       # gaps in a row, seconds
CLASSES = ((0, .05, "leaves them out"), (.05, .1, "between"), (.1, 1.1, "holds them"))


def in_buzz(t):
    """For clicks in order of time: does each stand in a buzz? And how many buzzes are there?"""
    edges = np.flatnonzero(np.diff(np.r_[0, np.diff(t) < FAST, 0].astype(int)))
    inside, n = np.zeros(len(t), bool), 0
    for a, b in zip(edges[::2], edges[1::2]):
        if b - a >= LONG:
            inside[a:b + 1], n = True, n + 1
    return inside, n


def main(clicks, tags, out=None):
    rows = [[w.strip('"') for w in line.split()] for line in open(tags, errors="replace").readlines()[1:]]
    sea = {w[1]: w[2] for w in rows if len(w) >= 5}
    d = pd.read_csv(clicks, sep=" ", header=0, names=["row", "sss", "tag", "z"], usecols=["sss", "tag"], dtype={"tag": "category"})
    table = []
    for tag, g in d.dropna().groupby("tag", observed=True):
        inside, n = in_buzz(np.sort(g.sss.to_numpy()))
        kind = next(k for a, b, k in CLASSES if a <= inside.mean() < b)
        table.append((tag, sea.get(tag, "not listed, sonar"), len(inside), n, f"{inside.mean():.3f}", kind))
    for place in sorted({r[1] for r in table}):
        these = [r for r in table if r[1] == place]
        n = [sum(r[5] == k for r in these) for _, _, k in CLASSES]
        print(f"{place}: {len(these)} lists, {n[0]} leave them out, {n[1]} between, {n[2]} hold them")
    listed = [r for r in table if r[1] != "not listed, sonar"]
    for _, _, k in CLASSES:
        shares = [float(r[4]) for r in listed if r[5] == k]
        print(f"118 listed tags, {k}: {len(shares)}, with {min(shares):.3f} to {max(shares):.3f} of the clicks in buzzes")
    print("listed tags that hold them:", *(r[0] for r in listed if r[5] == "holds them"))
    if out:
        with open(out, "w", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows([("recording", "place", "clicks", "buzzes", "share_in_buzzes", "the_list"), *table])


if __name__ == "__main__":
    if len(sys.argv) not in (3, 4) or "--help" in sys.argv:
        sys.exit(__doc__)
    main(*sys.argv[1:])
