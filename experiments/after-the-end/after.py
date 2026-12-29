"""Counted after the answer was known: how firm it is. No sound is needed. The program of the plan, tally.py, does the counting.

python3 after.py rows.csv test-five.csv,test-more.csv > after.txt"""
import csv
import functools
import sys
from collections import Counter

import numpy as np

import tally

SEEN = 1.05, 1.1, 1.15, 1.2, 1.3, 1.4, 1.5                           # so many times more seldom than ours


def main(real, tags):
    every, laid = list(csv.DictReader(open(real))), tally.kinds(tags)
    eye = tally.eyes(every, laid)[2]
    # what was worked out once is kept. Units in a fixed order, so the draws can differ a little from result.txt
    FACTOR, DRAWN = tally.cover.factor, tally.drawn
    factor, drawn = functools.cache(lambda w: FACTOR(np.array(w))), functools.cache(lambda units, floor: DRAWN(units, floor))
    tally.cover.factor, tally.drawn = lambda w: factor(tuple(w)), lambda units, floor=0.: drawn(tuple(sorted(map(tuple, units))), floor)

    def answer(rows, laid=laid, seldom=1.):
        """W01 is right in at least so many of all rows and of the long ones, for any mixture of the five changes, and whether the difference stays"""
        part = {s: [r for r in rows if tally.length(r) == s] for s in tally.SIZES}
        after = {s: tally.drawn(tally.by_encounter(q, lambda r: tally.found(r, "after"))) for s, q in part.items()}
        sight = {k: {s: tuple(v / seldom for v in x) for s, x in tally.sight(laid, k, eye).items()} for k in tally.ASKED}
        low = tally.least({s: max(tally.at_most(after[s], x[s]) for x in sight.values()) for s in tally.SIZES}, {s: len(q) for s, q in part.items()})
        return low["all"], low["long"], tally.stays(low)

    show = lambda x: f"{x[0]:.0%} of all rows and {x[1]:.0%} of the long ones" + (", the difference stays" if x[2] else ", open")
    R = [r for r in every if r["word"] == "right"]
    print("After the end, before the start, of so many right forecasts")
    for name, q in (("long rows", [r for r in R if tally.length(r) == "long"]), ("short rows", [r for r in R if tally.length(r) == "short"]), ("all", R)):
        found = Counter(r["encounter"] for r in q if tally.found(r, "after"))
        print(f"   {name}: somebody goes on {sum(found.values())}, {sum(tally.found(r, 'before') for r in q)}, of {len(q)}. By the second measure {sum(tally.found(r, 'after', 'any') for r in q)}, {sum(tally.found(r, 'before', 'any') for r in q)}. "
              f"The rows with somebody after them come from {len(found)} encounters, most of them {[n for _, n in found.most_common(3)]}")
    print(f"   after the {sum(r['word'] == 'wrong' for r in every)} wrong forecasts: {sum(tally.found(r, 'after') for r in every if r['word'] == 'wrong')}")

    print("\nThe answer again: W01 is right in at least\n   " + show(answer(R)))
    print("If real lost whales are seen so many times more seldom than ours")
    for q in SEEN:
        print(f"   {q}: " + show(answer(R, seldom=q)))

    sizes = Counter(r["encounter"] for r in R)
    out = {e: answer([r for r in R if r["encounter"] != e]) for e in sizes}
    print(f"Without one encounter: the difference stays in {sum(x[2] for x in out.values())} of {len(out)} cases. The least is {min(x[0] for x in out.values()):.0%} of all rows and {min(x[1] for x in out.values()):.0%} of the long ones")
    for e, x in out.items():
        if not x[2]:
            print(f"   without encounter {e}, {sizes[e]} right forecasts, {sum(tally.length(r) == 'long' for r in R if r['encounter'] == e)} of them long: " + show(x))
    tags = sorted({r["tag"] for v in laid.values() for r in v})
    out = {t: answer(R, {k: [r for r in v if r["tag"] != t] for k, v in laid.items()}) for t in tags}
    print(f"Without one tag: the difference stays in {sum(x[2] for x in out.values())} of {len(out)} cases. The least is {min(x[0] for x in out.values()):.0%} of all rows and {min(x[1] for x in out.values()):.0%} of the long ones")


if __name__ == "__main__":
    main(*sys.argv[1:])
