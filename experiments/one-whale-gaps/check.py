#!/usr/bin/env python3
"""T-4043, second program. Standard library, reads the tables itself, shares no code with score.py.

  python3 -I check.py DominicaCodas.csv      compares with result.txt next to it
"""

import csv
import datetime
import hashlib
import math
import pathlib
import random
import statistics as st
import sys

HERE = pathlib.Path(__file__).resolve().parent
data = pathlib.Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(data).hexdigest() == "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45"
table = list(csv.reader(data.decode("utf-8-sig").splitlines()))
at = {name: i for i, name in enumerate(table[0])}
codas = {}
for number, row in enumerate(table[1:], 2):
    if row[at["CodaType"]] == "1+1+3":
        assert row[at["nClicks"]] == "5"
        day = datetime.datetime.strptime(row[at["Date"]].replace("/", "-"), "%d-%m-%Y").date()
        whale = row[at["IDN"]] if len(row[at["IDN"]]) == 4 and row[at["IDN"]] != "9999" else None
        gap = [float(row[at[f"ICI{i}"]]) for i in (1, 4)]
        assert min(gap) > 0
        codas[number] = day, row[at["Unit"]], whale, gap

# rows of one coda as one group, the preferred row first
group = {n: {n} for n in codas}
later = set()
with (HERE.parents[1] / "tools/coda-pairs.csv").open(encoding="utf-8") as f:
    for p in csv.DictReader(f):
        if p["table"] == "DominicaCodas":
            a, b = int(p["line"]), int(p["other_line"])
            later.add(int(p["click_twice"] or 0) or max(a, b))
            if a in codas and b in codas:
                union = group[a] | group[b]
                for n in union:
                    group[n] = union


def one_row_each(numbers):
    numbers = set(numbers)
    return {min(group[n] & numbers, key=lambda x: (x in later, x)) for n in numbers}


def cells(numbers, key):
    out = {}
    for n in sorted(numbers):
        out.setdefault(key(codas[n]), []).append(n)
    return {k: v for k, v in out.items() if len(v) >= 10}


def value(numbers):
    first, last = ([math.log(codas[n][3][i]) for n in numbers] for i in (0, 1))
    return 0.5 * math.log(st.variance(last) / st.variance(first))


def by_day(scores):
    days = {}
    for k, v in scores:
        days.setdefault(k[0], []).append(v)
    return [st.fmean(v) for v in days.values()]


named = [n for n in codas if codas[n][2]]
unsure = {n for n in named if len({codas[m][2] for m in group[n]} - {None}) > 1}
single = cells(one_row_each(named) - unsure, lambda c: c[:3])
pooled = cells(one_row_each(codas), lambda c: c[:2])
score = {k: value(v) for k, v in single.items()}
total = {k: value(v) for k, v in pooled.items()}
early = [(k, v) for k, v in score.items() if k[0].year <= 2012]
late = [(k, v) for k, v in score.items() if k[0].year > 2012]
inside = {}
for k, v in single.items():
    mine = set().union(*(group[n] for n in v))
    if k[:2] in pooled and len(set(pooled[k[:2]]) - mine) >= 5:
        inside.setdefault(k[:2], []).append(score[k])
main = st.fmean(by_day(score.items()))
gap = st.fmean(by_day((k, total[k] - st.fmean(v)) for k, v in inside.items()))

codas_in = sum(map(len, single.values()))
lines = [
    f"One whale {len(single)} cells, {codas_in} codas, {len({k[0] for k in single})} dates, {len({k[2] for k in single})} whales",
    f"{len(pooled)} cells, {sum(map(len, pooled.values()))} codas, {len({k[0] for k in pooled})} dates, {st.fmean(by_day(total.items())):+.4f}",
    f"{len(single)} cells, {codas_in} codas, {len({k[0] for k in single})} dates, {main:+.4f}",
    f"2005-2012 {st.fmean(by_day(early)):+.4f}, 2014-2016 {st.fmean(by_day(late)):+.4f}",
    f"cells below zero {sum(v < 0 for v in score.values())} of {len(score)}",
    f"Matched, {len(inside)} pooled cells on {len({k[0] for k in inside})} dates",
    f"pooled minus one whale {gap:+.4f}",
]
result = (HERE / "result.txt").read_text(encoding="utf-8")
for line in lines:
    print("same" if line in result else "DIFFERENT", "·", line)

random.seed(9)
days = by_day(score.items())
draws = sorted(st.fmean(random.choices(days, k=len(days))) for _ in range(20000))
print(f"own draws of dates [{draws[500]:+.3f}, {draws[19499]:+.3f}]")
names = sorted({k[2] for k in score})
draws = sorted(st.fmean(by_day((k, score[k]) for w in random.choices(names, k=len(names)) for k in score if k[2] == w)) for _ in range(20000))
print(f"own draws of whales [{draws[500]:+.3f}, {draws[19499]:+.3f}]")
top = max(score, key=score.get)
print(f"highest cell: {top[0]}, whale {top[2]}, {len(single[top])} codas, {score[top]:+.2f}. SD of all cell scores {st.stdev(score.values()):.2f}")
sys.exit(any(line not in result for line in lines))
