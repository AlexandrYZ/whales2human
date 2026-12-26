"""T-3610. Does the exact previous ending improve the five-second ranking?"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import prod
from pathlib import Path
from random import Random
import runpy
from statistics import mean
import sys

# Use T-2989's pinned readers, matching, window arithmetic and forecasts.
parent = runpy.run_path(str(Path(__file__).resolve().parents[1] / "paired_increment.py"))
ctx, q, D = parent["ctx"], parent["q"], parent["D"]
sign, stretch = parent["sign"], parent["stretch"]
BONUS = D(".10")
SKIPS = {"078c": 16346, "091a": 6432}


@dataclass(frozen=True)
class Slot:
    tag: str
    run: int       # B line of the first link, which supplies no forecast
    case: parent["Case"]
    block: tuple   # whole run split by current ending
    flags: tuple   # this position's previous flags at offsets 0,1,...


def inventory(root):
    calls = ctx["markers"](root)
    depths = {tag: ctx["sensors"](root, tag) for tag in calls}
    runs, suspect = defaultdict(list), set()
    for x, y, offset in q["PAIRS"]:
        links = q["links"](calls[x], calls[y], D(offset), D(".5"))
        for tag in (x, y):
            other = y if tag == x else x
            directed = [(a, b) if tag == y else (b, a) for a, b in links
                        if (b if tag == y else a).role == "B"]
            prior = None
            counts = Counter()
            depth = depths[tag]
            for a, b in sorted(directed, key=lambda ab: (ab[1].start, ab[1].line)):
                t = ctx["tick"](b)
                history = [ctx["window"](depth[:t+1], t-k) for k in (100, 50, 0)]
                assert history == [ctx["window"](depth, t-k) for k in (100, 50, 0)]
                _, past, recent = history
                target = ctx["window"](depth, t+50)
                if stretch(a) != stretch(b):
                    reason = "disagree"
                elif None in history:
                    reason = "history"
                elif target is None:
                    reason = "followup"
                elif not past or not recent:
                    reason = "zero"
                else:
                    reason = parent["proximity"](prior, (a, b), 10)
                    if reason == "local":
                        case = parent["Case"](b.line, t, stretch(prior[1]), stretch(b),
                                              past, recent, target)
                        runs[tag, first].append(case)
                    else:
                        first = b.line
                    if any(k in SKIPS and m.end + 6 >= SKIPS[k]
                           for k, m in [(other, a), (tag, b)]):
                        suspect.add((tag, first))
                    print("link", tag, first, a.line, b.line, t, int(stretch(b)), reason)
                    prior = a, b
                counts[reason] += 1
            print("cohort", tag, len(directed), dict(counts))
    slots = defaultdict(list)
    for (tag, first), cases in runs.items():
        for current in (False, True):
            group = [c for c in cases if c.current == current]
            flags = tuple(c.previous for c in group)
            for i, case in enumerate(group):
                slots[tag].append(Slot(tag, first, case, (tag, first, current),
                                       flags[i:] + flags[:i]))
                print("case", tag, first, case, "S+P S", *case.forecasts(BONUS)[:2],
                      "loss", case.loss)
    print("runs with forecasts", len(runs), "post-skip", sorted(suspect & runs.keys()))
    return slots, suspect


@dataclass
class Pair:
    left: Slot
    right: Slot
    base: int        # twice the credit, so a tie is exactly 1
    actual: int
    near: bool
    orders: set
    credits: dict    # (offset in left list, offset in right list) -> twice credit

    @property
    def rotated(self):
        return Fraction(sum(self.credits.values()), len(self.credits))


def compare(x, y):
    a, b = x.case, y.case
    delta = a.forecasts(BONUS)[1] - b.forecasts(BONUS)[1]
    truth = sign(a.loss - b.loss)
    base = 1 + sign(delta) * truth
    # Positions in a shared list must move together, never independently.
    left, right = range(len(x.flags)), range(len(y.flags))
    shifts = zip(left, right) if x.block == y.block else product(left, right)
    orders, credits = set(), {}
    for i, j in shifts:
        order = sign(delta + BONUS * (x.flags[i] - y.flags[j]))
        orders.add(order)
        credits[i, j] = 1 + order * truth
    return Pair(x, y, base, credits[0, 0], abs(delta) <= BONUS, orders, credits)


def panels(slots):
    pairs, excluded = [], Counter()
    for tag, group in slots.items():
        for x, y in combinations(group, 2):
            a, b = x.case, y.case
            if sign(a.c) != sign(b.c):
                excluded[tag, "direction"] += 1
            elif abs(a.t-b.t) < 50:
                excluded[tag, "overlap"] += 1
            else:
                pairs.append(compare(x, y))
    print("excluded", dict(excluded))
    old = [p for p in pairs if p.left.case.previous != p.right.case.previous]
    fixed = [p for p in pairs if p.left.case.current == p.right.case.current]
    return old, pairs, fixed


def phase_tail(day, pairs):
    # Constant contributions cancel on both sides of the comparison.
    moving = [p for p in pairs if len(p.orders) > 1]
    keys = sorted({s.block: len(s.flags) for p in moving for s in (p.left, p.right)}.items())
    lengths = [n for _, n in keys]
    count = prod(lengths)
    if count <= 200_000:
        offsets = product(*(range(n) for n in lengths))
        method = "exact"
    else:
        rng = Random(2989 + int(day))
        offsets = (tuple(rng.randrange(n) for n in lengths) for _ in range(100_000))
        count, method = 100_000, "sample"
    index = {k: i for i, (k, _) in enumerate(keys)}
    lookups = [(index[p.left.block], index[p.right.block], p.credits) for p in moving]
    threshold = sum(p.actual for p in moving)
    hits = sum(sum(table[o[i], o[j]] for i, j, table in lookups) >= threshold for o in offsets)
    print("phase_tail", day, method, hits, count, hits/count)


def scores(rows):
    n = 2 * len(rows)
    return (Fraction(sum(p.base for p in rows), n),
            Fraction(sum(p.actual for p in rows), n), sum(p.rotated for p in rows)/n)


def dated(pairs):
    groups = defaultdict(list)
    for p in pairs:
        groups[p.left.tag[:3]].append(p)
    return groups


def equal_dates(groups):
    return tuple(mean(values) for values in zip(*(scores(g) for g in groups.values())))


def report(name, day, n, values):
    base, actual, rotated = values
    print(name, day, n, "movement actual rotated gain excess",
          *(f"{float(v):.9f}" for v in (*values, actual-base, actual-rotated)))


def panel(name, pairs):
    groups = dated(pairs)
    for day, rows in groups.items():
        report(name, day, len(rows), scores(rows))
        print("support", day, "calls near variable fixed spoiled",
              len({s.case.line for p in rows for s in (p.left, p.right)}),
              sum(p.near for p in rows), sum(len(p.orders)>1 for p in rows),
              sum(p.actual>p.base for p in rows), sum(p.actual<p.base for p in rows))
        if name == "primary":
            phase_tail(day, rows)
    values = equal_dates(groups)
    report(name, "equal", len(pairs), values)
    return values


def stress(slots, suspect, fixed):
    groups = dated(fixed)
    for day in groups:
        others = [p for p in fixed if p.left.tag[:3] != day]
        if others:
            report("omit_date", day, len(others), equal_dates(dated(others)))
    runs = sorted({(s.tag, s.run) for group in slots.values() for s in group})
    for label, drop in [("skip_screen", suspect)] + [(str(k), {k}) for k in runs]:
        kept = [p for p in fixed if all((s.tag, s.run) not in drop
                                        for s in (p.left, p.right))]
        if dated(kept).keys() != groups.keys():
            print("omit", label, "unsupported")
        else:
            report("omit", label, len(kept), equal_dates(dated(kept)))


def main(root):
    slots, suspect = inventory(root)
    old, all_pairs, fixed = panels(slots)
    movement, actual, _ = panel("replay", old)
    if len(old) != 288 or round(float(actual-movement), 6) != .018596:
        raise ValueError("T-2989 replay differs")
    panel("bridge", all_pairs)
    print("B tag, two B lines, P flags, C flag, delta S, delta adjusted,"
          " delta loss, twice credits (S, adjusted, mean shifted), possible orders")
    for p in fixed:
        a, b = p.left.case, p.right.case
        u, v = a.forecasts(BONUS), b.forecasts(BONUS)
        print("pair", p.left.tag, a.line, b.line, int(a.previous), int(b.previous),
              int(a.current), u[1]-v[1], u[0]-v[0],
              a.loss-b.loss, p.base, p.actual, p.rotated, sorted(p.orders))
    panel("primary", fixed)
    stress(slots, suspect, fixed)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
