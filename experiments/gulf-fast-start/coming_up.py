#!/usr/bin/env python3
"""Found after both counts, without a vote: do the deepest callers come up? Callers and hunting whales by the delay of their echo.

    python3 coming_up.py
"""
import csv, pathlib
import numpy as np
from collections import Counter
from score import delay, heard, key, readable
import second as q

HERE = pathlib.Path(__file__).resolve().parent


def share(X, unit, draws=20000):
    """Part coming up and 95% limits, by drawing whole units."""
    U = sorted({unit(x) for x in X}); a = np.array([[sum(x["way"] == "up" for x in X if unit(x) == u), sum(unit(x) == u for x in X)] for u in U], float); b = a[np.random.default_rng(1).integers(0, len(U), (draws, len(U)))].sum(1); low, high = np.percentile(b[:, 0] / b[:, 1], (2.5, 97.5))
    n = Counter(x["way"] for x in X); return f"{n['up']} of {len(X)} up ({n['up'] / len(X):.0%}, {low:.0%} to {high:.0%}), {n['level']} level, {n['down']} down, in {len(U)}"


def main():
    eye, _ = q.words(); C = [r for r in q.calls() if readable(r) and heard(r) and r["way"] in q.KNOWN and eye.get(key(r)) == "call"]; H = [r for r in q.rows("control.csv") if r["way"] in q.KNOWN]; again = [r for f in ("recount.csv", "whole-recount.csv") for r in q.rows(f) if r.get("way") in q.KNOWN and eye.get(r["call"]) == "call"]
    print("delay of the echo; 100 ms or more means at least 75 m deep")
    for low, high in ((21, 50), (50, 100), (100, 900)):
        X = [r for r in C if low <= delay(r) < high]; Y = [r for r in H if low <= float(r["own_ms"]) < high]; Z = {r["call"]: r for r in again if r["ms"] and low <= float(r["ms"]) < high}
        print(f"{low} to {high} ms\n  callers: {share(X, lambda r: r['encounter'])} encounters\n  hunting whales: {share(Y, lambda r: (r['deployment'], r['stretch'][:8]))} days\n  callers by the second program: {dict(Counter(r['way'] for r in Z.values()))}")
        for k in ("fast", "slower"): print(f"  {k} callers: {dict(Counter(r['way'] for r in X if r['kind'] == k))}")
    E = {}
    for r in C:
        if delay(r) >= 100: E.setdefault(r["encounter"], Counter())[r["way"]] += 1
    print("encounters with a caller at 100 ms or more:", len(E), "; in most of them the callers go", dict(Counter(c.most_common(1)[0][0] for c in E.values())))


if __name__ == "__main__": main()
