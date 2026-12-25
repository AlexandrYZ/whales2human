#!/usr/bin/env python3
"""Independent recount for experiments/ornament_echo.py (standard library only).

Written separately from the scorer: a single forward pass per recording keeps
running state instead of searching lists. Rebuilds the eligible turns from the
plan's rules (experiments/ornament-echo-plan.md), prints the exclusion counts,
the cue-by-outcome table per date, the mirror and wearer tables, and repeats
the abstain decision of the plan.
"""
import argparse
import csv
import pickletools
from collections import Counter, defaultdict

DEP_DATE = {  # from the plan (copied from experiments/ornament_change.py)
    "sw061b": "2015-03-02", "sw078a": "2015-03-19", "sw078b": "2015-03-19", "sw078c": "2015-03-19",
    "sw085a": "2015-03-26", "sw090a": "2015-03-31", "sw090b": "2015-03-31", "sw091a": "2015-04-01",
    "sw091b": "2015-04-01", "sw097a": "2015-04-07", "sw100a": "2015-04-10", "sw100b": "2015-04-10",
    "sw106a": "2014-04-16", "sw106b": "2014-04-16", "sw114a": "2014-04-24", "sw114b": "2014-04-24",
    "sw115b": "2016-04-24", "sw119a": "2014-04-29", "sw119b": "2014-04-29", "sw133a": "2016-05-12",
    "sw133b": "2016-05-12", "sw134a": "2016-05-13",
}


def labels_from(path):
    out = []
    for op, arg, _ in pickletools.genops(open(path, "rb").read()):
        if op.name in ("GLOBAL", "STACK_GLOBAL", "REDUCE", "BUILD", "INST", "OBJ", "NEWOBJ"):
            raise SystemExit("refusing: pickle builds objects")
        if op.name == "BININT1":
            out.append(arg)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dialogues", required=True)
    ap.add_argument("--ornaments", required=True)
    a = ap.parse_args()
    lab = labels_from(a.ornaments)
    recs = defaultdict(list)
    with open(a.dialogues, newline="") as f:
        for k, r in enumerate(csv.DictReader(f)):
            s = float(r["TsTo"])
            recs[r["REC"]].append((s, k, s + float(r["Duration"]), int(r["Whale"]), lab[k]))
    ex = Counter()
    turns = []
    for rec, cs in recs.items():
        cs.sort()
        date = DEP_DATE[rec[:6]]
        for j, (s, k, e, w, o) in enumerate(cs):
            ex["targets"] += 1
            # heard cue: other-role coda with the latest end <= s
            h = None
            for c in cs:
                if c[3] != w and c[1] != k and c[2] <= s:
                    if h is None or (c[2], c[0]) > (h[2], h[0]):
                        h = c
            if h is None:
                ex["no other-role coda ended before"] += 1
                continue
            if s - h[2] > 10.0:
                ex["heard coda > 10 s before"] += 1
                continue
            if any(c[3] == w and h[0] < c[0] < s for c in cs):
                ex["B called between H and T"] += 1
                continue
            if any(c[3] != w and c[0] < s < c[2] for c in cs):
                ex["other voice running at T start"] += 1
                continue
            p = None
            for c in cs[:j]:
                if c[3] == w and c[0] < h[0]:
                    p = c
            if p is None or s - p[0] > 60.0:
                ex["no own coda before H within 60 s"] += 1
                continue
            fut = [c for c in cs if c[3] == h[3] and c[0] > s and c[0] - e <= 10.0]
            fo = min(fut)[4] if fut else None
            turns.append(dict(date=date, y=o, x=h[4], f=fo, wear=(w == 1 or h[3] == 1)))
    ex["eligible"] = len(turns)
    print("eligibility:", dict(ex))

    def tab(ts, cue, name):
        t = Counter((u[cue], u["y"]) for u in ts)
        n = len(ts)
        ncue = t[(1, 0)] + t[(1, 1)]
        nout = t[(0, 1)] + t[(1, 1)]
        exp = ncue * nout / n if n else 0
        print(f"{name}: n {n}, cue+ {ncue}, outcome+ {nout}, both {t[(1, 1)]} (pooled expectation {exp:.2f})")
        return ncue, t[(1, 1)]

    ncue, both = tab(turns, "x", "primary")
    by = defaultdict(list)
    for u in turns:
        by[u["date"]].append(u)
    for d in sorted(by):
        tab(by[d], "x", f"  {d}")
    mir = [u for u in turns if u["f"] is not None]
    tab(mir, "x", "mirror units, heard")
    tab(mir, "f", "mirror units, unheard")
    tab([u for u in turns if u["wear"]], "x", "wearer subset")
    abst = ncue < 20 or both < 5
    print(f"abstain rule (cue+ >= 20 and cue+&outcome+ >= 5 needed): {'ABSTAIN' if abst else 'score'}")


if __name__ == "__main__":
    main()
