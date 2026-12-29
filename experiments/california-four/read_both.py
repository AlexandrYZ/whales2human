#!/usr/bin/env python3
"""Reads each recording once and hears it with all versions of the echo tools: version 3 and version 4 (../echo-version-4/read4.py), then version 3 again and the mended version 4 (../mended-finder/read41.py). Nothing of these programs is changed.

    python3 read_both.py LIST OUT [PROCESSES]         OUT/four and OUT/mended, as those programs write them
    python3 read_both.py tables OUT FOLDER            the tables of both, FOLDER/four and FOLDER/mended

The place in the list stands in the column deployment (recorders.csv). The recorded sound is fetched once and not kept.
"""
import csv, pathlib, sys, time
from multiprocessing import get_context
import numpy as np
import places_here
import read4 as r, take_out4
FOUR = r.look, r.one_island, take_out4.finder4
import read41
MENDED = read41.look, read41.island, take_out4.finder4
LAST = {}


def fetch(name, size):
    if name not in LAST: LAST.clear(); LAST[name] = FAR(name, size)
    return LAST[name]


FAR, r.rh.fetch = r.rh.fetch, fetch


def one(j):
    row, out = j; o = []
    for k, (look, island, finder) in (("four", FOUR), ("mended", MENDED)):
        r.look, take_out4.finder4 = look, finder; f = pathlib.Path(out) / k; f.mkdir(parents=True, exist_ok=True); o.append(k + ": " + island((row, str(f))))
    LAST.clear(); return "  ".join(o)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "tables":
        for k in ("four", "mended"): p = pathlib.Path(a[2]) / k; p.mkdir(parents=True, exist_ok=True); r.tables(str(pathlib.Path(a[1]) / k), str(p))
        sys.exit()
    w = r.w; w.PREFIX, w.BUCKET = places_here.ISLANDS; r.r4.load(); w.PREFIX, w.BUCKET = places_here.HERE_; w.HEAD.clear(); w.LINE.clear(); J = [(q, a[1]) for q in csv.DictReader(open(a[0]))]; t = time.time()
    with get_context("fork").Pool(int(a[2]) if a[2:] else 4, maxtasksperchild=4) as p:
        for i, s in enumerate(p.imap_unordered(one, J, 1), 1): print(i, "of", len(J), s, "|", round(time.time() - t), "s in all", flush=True)
