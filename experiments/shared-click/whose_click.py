"""Does the table hint whose click a shared click is? Chosen after the plan. python3 whose_click.py S19A.csv, in the root of a checkout

1. Pulse interval. The click has one published interval, the same in both rows. We compare it with the middle interval of the other clicks of each
   coda, if both codas have two or more and the two middles differ by .20 ms or more. "Like" means within .10 ms, the limits of T-2524.
2. A second tag. Where another tag logged both codas (tools/coda-pairs.csv), the way of the sound differs, so the two codas are shifted against
   each other there. The click must move with its owner. Counted if the shift is 3 ms or more: which row still has a mark within 3 ms?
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
found, _ = sc.shared(head, rows)
taken, wearer = sc.clicks("S19A"), lambda n: rows[n][at["Focal"]] == "1.0"
pulses = lambda n: [float(rows[n][at[f"IPI{k}"]] or 0) for k in range(1, 41)]
voice, owner, tags = Counter(), Counter(), Counter()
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
print("shared clicks", len(found), dict(voice))
print("where one of the two is the wearer, it sounds like", dict(owner))


def shift(a, b, skip):
    """(clicks that agree, s to add) that lays most clicks of one row on the row of the other tag, the shared ones left out"""
    d, best = sorted(y - x for i, x in enumerate(a) if i not in skip for y in b), (0, 0.0)
    for i, x in enumerate(d):
        near = [y for y in d[i:] if y < x + .003]
        best = max(best, (len(near), statistics.median(near)))
    return best


twin, time = coda_pairs.other("S19A"), lambda n: sc.marks(head, rows[n])
for m, j, n, k, _ in found:
    for x in twin.get(m + 2, []):
        for y in twin.get(n + 2, []):
            if rows[x - 2][at["Tag"]] != rows[y - 2][at["Tag"]]:
                continue
            a, b, a2, b2 = map(time, (m, n, x - 2, y - 2))
            (na, sa), (nb, sb) = shift(a, a2, {i - 1 for i in taken[m + 2]}), shift(b, b2, {i - 1 for i in taken[n + 2]})
            if min(na, nb) < 2 or abs(sa - sb) < .003:
                tags["not usable: too few clicks, or a shift under 3 ms"] += 1
                continue
            has = [min(abs(z - t[i] - s) for z in t2) < .003 for t, i, s, t2 in ((a, j, sa, a2), (b, k, sb, b2))]
            tags[{(1, 0): "only the first coda has it", (0, 1): "only the second has it", (1, 1): "both", (0, 0): "neither"}[tuple(map(int, has))]] += 1
print("on a second tag:", dict(tags))
