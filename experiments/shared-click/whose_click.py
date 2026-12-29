"""One click or two? And whose? What the table itself says about its shared marks. python3 whose_click.py S19A.csv, in the root of a checkout

1. Distances between the marks of two whales whose codas overlap. If clicks that come too close together get one mark, near marks must be missing.
   The rate at 40 to 80 ms tells how many we would expect.
2. A second tag. Where another tag logged both codas (tools/coda-pairs.csv), does it show one click for each of them at the place of the mark?
   Compared if each coda has as many clicks there as here. Adapted from a check of the first version of our page, which had read this the wrong way.
3. Pulse interval. The mark has one published interval, the same in both rows. We compare it with the middle interval of the other clicks of each
   coda, if both codas have two or more and the two middles differ by .20 ms or more. "Like" means within .10 ms, the limits of T-2524.
"""
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import coda_pairs  # noqa: E402
import shared_clicks as sc  # noqa: E402

head, rows, _ = sc.read(Path(sys.argv[1]).read_bytes())
at = {k: n for n, k in enumerate(head)}
time = [sc.marks(head, r) for r in rows]
found, pairs = sc.shared(head, rows)

print("1. Distances between marks of two whales whose codas overlap")
d = [abs(x - y) * 1e3 for m, n in pairs for x in time[m] for y in time[n]]
between = lambda a, b: sum(a <= x < b for x in d)
rate = between(40, 80) / 40
print(f"up to 0.1 ms: {between(0, .1001)}, from there to 1 ms: {between(.1001, 1)}, 0.1 to 20 ms: {between(.1001, 20)}, expected {19.9 * rate:.0f} "
      f"at the rate of 40 to 80 ms, {rate:.1f} per ms")
print("by 2 ms from 0:", *(between(k, k + 2) for k in range(0, 20, 2)), f"expected {2 * rate:.0f} each")

print("2. The same two codas on a second tag")
twin, kinds, apart = coda_pairs.other("S19A"), Counter(), []
for m, j, n, k, _ in found:
    for x in twin.get(m + 2, []):
        for y in twin.get(n + 2, []):
            if rows[x - 2][at["Tag"]] != rows[y - 2][at["Tag"]]:
                continue
            a, b = time[x - 2], time[y - 2]
            if len(a) != len(time[m]) or len(b) != len(time[n]):
                kinds["a coda has a click more or fewer there"] += 1
            elif abs(a[j] - b[k]) < .001:
                kinds["one mark there too"] += 1
            else:
                kinds["one click for each coda"] += 1
                apart.append(abs(a[j] - b[k]) * 1e3)
                if m + 2 in (2100, 2101):
                    print(f"   lines {m + 2} and {n + 2}, clicks {j + 1} and {k + 1}: on {rows[x - 2][at['Tag']]}, lines {x} and {y}, {apart[-1]:.1f} ms apart")
print(dict(kinds), f"- the clicks of the two codas are {min(apart):.1f} to {max(apart):.1f} ms apart, middle {statistics.median(apart):.1f}")

print("3. Which coda does the mark sound like?")
taken, wearer = sc.clicks("S19A"), lambda n: rows[n][at["Focal"]] == "1.0"
pulses = lambda n: [float(rows[n][at[f"IPI{k}"]] or 0) for k in range(1, 41)]
voice, owner = Counter(), Counter()
for m, j, n, k, _ in found:
    a, b = ([x for i, x in enumerate(pulses(r), 1) if x and i not in taken[r + 2]] for r in (m, n))
    if len(a) < 2 or len(b) < 2:
        voice["too few clicks to tell"] += 1
        continue
    a, b, x = statistics.median(a), statistics.median(b), pulses(m)[j]
    if abs(a - b) < .2:
        voice["the two voices are alike"] += 1
        continue
    like = [abs(x - a) <= .1, abs(x - b) <= .1]
    voice["like neither" if like[0] == like[1] else "like the coda that starts first" if like[0] else "like the coda that starts second"] += 1
    if like[0] != like[1] and wearer(m) != wearer(n):
        owner["the wearer" if wearer(m if like[0] else n) else "the other whale"] += 1
print("shared marks", len(found), dict(voice))
print("where one of the two is the wearer, it sounds like", dict(owner))
