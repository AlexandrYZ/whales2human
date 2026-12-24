#!/usr/bin/env python3
"""One table of all calls from the files that scan.py wrote. looked: the whole call lies in a piece of the first look.

    python3 collect.py OUT calls.csv [deployment ...]
"""
import csv, json, pathlib, sys
import whale as w

COLUMNS = "deployment file start clock looked kind clicks gaps first4 level colour crowd ms rise db clutter top open back_ms back_rise back_db late_ms late_rise late_db late_clutter".split()


def main(out, table, only):
    n = 0
    with open(table, "w", newline="") as f:
        W = csv.writer(f, lineterminator="\n"); W.writerow(COLUMNS)
        for p in sorted(pathlib.Path(out).glob("*.calls.json")):
            d = json.loads(p.read_text())
            if only and d["deployment"] not in only: continue
            look = json.loads(p.with_name(p.name.replace(".calls.", ".look.")).read_text()); pieces = {n: [(t, t + long) for t, long, _, _ in o] for n, o in look.items() if not isinstance(o, str)}
            for c in d["calls"]: end = c["start"] + sum(c["gaps"]) / 1e3; c = dict(c, looked=int(any(a <= c["start"] and end <= b for a, b in pieces.get(c["file"], []))), deployment=d["deployment"], clock=round(w.clock(c["file"]) + c["start"], 3), gaps=" ".join(f"{g:g}" for g in c["gaps"]), file=w.stamp(c["file"])); W.writerow([c[k] for k in COLUMNS]); n += 1
    print(n, "calls in", table)


if __name__ == "__main__": main(sys.argv[1], sys.argv[2], sys.argv[3:])
