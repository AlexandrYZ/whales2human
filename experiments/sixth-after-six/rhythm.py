"""Match the exact #4236 sample without consulting continuation outcomes."""
import csv
import subprocess
import sys
from collections import defaultdict
from decimal import Decimal
from math import comb
from pathlib import Path

output = subprocess.check_output([sys.executable, "-I", str(Path(__file__).with_name(
    "conditional.py")), sys.argv[1], "--rows"], text=True)
with open(sys.argv[1]) as source:
    data = dict(enumerate(csv.DictReader(source), 2))
groups = defaultdict(list)
prefix, long, outcome = {}, {}, {}
for line in output.splitlines():
    if line.startswith("group "):
        break
    tag, prev, cue, i, a, b = line.split()
    i = int(i)
    row = data[i]
    prefix[i] = tuple(Decimal(row[f"ICI{k}"]) for k in range(1, 5))
    if min(prefix[i]) <= 0:
        continue
    groups[tag, row["REC"], Decimal(data[int(prev)]["nClicks"])].append(i)
    long[i], outcome[i] = int(a), int(b)


def match(distance):
    net = defaultdict(int)
    pairs = []
    for (tag, rec, count), ids in groups.items():
        edges = sorted((distance(prefix[i], prefix[j]), i, j)
                       for i in ids if long[i] for j in ids if not long[j])
        nearest = {i: min((distance(prefix[i], prefix[j]), j)
                          for j in ids if long[i] != long[j])[1]
                   for i in ids if edges}
        seen = set()
        for d, i, j in edges:
            mutual = nearest[i] == j and nearest[j] == i
            assert mutual == (i not in seen and j not in seen)
            seen.update((i, j))
            if mutual:
                print(tag, i, j, d, outcome[i], outcome[j])
                pairs.append((outcome[i], outcome[j]))
                net[tag[:5]] += outcome[i] - outcome[j]
    wins = sum(v > 0 for v in net.values())
    n = sum(v != 0 for v in net.values())
    print(len(long), len(pairs), sum(x for x, y in pairs), sum(y for x, y in pairs),
          dict(net), sum(comb(n, k) for k in range(wins, n+1)) / 2**n)


match(lambda x, y: sum(abs(a-b) for a, b in zip(x, y)))
match(lambda x, y: abs(sum(x)-sum(y)))
