"""A second count of the table of the tags in plan.md. Written from the words of the plan in plain loops, it shares nothing with tags.py.

python3 second_tags.py CODAS.csv CLICKS.txt       codas of S19A, clicks of S429C. Counts only"""
import bisect, collections, csv, math, statistics, sys
if "--help" in sys.argv or len(sys.argv) != 3: print(__doc__); raise SystemExit

codas, clicks = collections.defaultdict(list), collections.defaultdict(list)
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")):
    if r["Focal"] != "": codas[r["Tag"]].append((float(r["TsTo"]), float(r["TsTo"]) + float(r["Duration"]), float(r["Focal"]) == 1))
with open(sys.argv[2]) as f:
    next(f)
    for line in f:
        _, t, tag, _ = line.split()[:4]; tag = tag.strip('"')
        if tag[:4] in ("sw14", "sw15", "sw16") and tag != "sw16_134a": clicks["sw" + tag[5:].replace("134ad", "134a")].append(float(t))     # 134a is a whale off Norway, 134ad the one off Dominica


def steady(t, end):
    """The whole seconds from which on 15 s hold eight or more regular intervals."""
    kept = [x for i, x in enumerate(t) if i == 0 or x - t[i - 1] > .12]; gaps = [b - a for a, b in zip(kept, kept[1:])]; first, last = [], []
    for i, g in enumerate(gaps):
        m = statistics.median(gaps[max(0, i - 5):i + 6])
        if .3 < m < 2 and abs(g / m - 1) < .25: first.append(kept[i]); last.append(kept[i + 1])
    return {s for s in range(int(end) - 14) if (k := bisect.bisect_left(first, s)) + 7 < len(last) and last[k + 7] < s + 15}


def bouts(rows):
    out = []
    for a, z in sorted(rows):
        if out and a - out[-1][1] < 60: out[-1][1] = max(z, out[-1][1])
        else: out.append([a, z])
    return out


def beside(tag, a, z):
    """Out of silence, a hunt begins, silent after, a hunt had ended."""
    if a < 45 or z + 45 > end[tag]: return 0, 0, 0, 0
    on = [s for s in range(math.ceil(a) - 46, math.floor(z) + 47) if s in hunts[tag]]; before = any(a - 45 <= s and s + 15 <= z + 2 for s in on); after = any(s >= a - 2 and s + 15 <= z + 45 for s in on)
    return not before, not before and any(z + 2 <= s <= z + 30 for s in on), not after, not after and any(a - 30 <= s + 15 <= a - 2 for s in on)


hunts, end, own, other = {}, {}, {}, {}
for tag, rows in codas.items():
    t = sorted(clicks[tag]); t = [x if x < 6432 else x - 11.23 for x in t if x < 6432 or x > 6443.23] if tag == "sw091a" else t
    t = [x for x in t if not any(a - .05 <= x <= z + .05 for a, z, _ in rows)]; end[tag] = max(t[-1], *(z for _, z, _ in rows)); hunts[tag] = steady(t, end[tag])
    own[tag], other[tag] = bouts([(a, z) for a, z, o in rows if o]), bouts([(a, z) for a, z, o in rows if not o])


def show(name, calls):
    true = [sum(x) for x in zip(*(beside(g, a, z) for g, a, z in calls))]; far = [d for d in range(-600, 601) if abs(d) >= 60]; usual = [sum(x) for x in zip(*(beside(g, a + d, z + d) for g, a, z in calls for d in far))]
    print(f"{name:52s}{true[1]:3d} of {true[0]:3d}, usual {usual[1] / usual[0]:.1%} |{true[3]:3d} of {true[2]:3d}, usual {usual[3] / usual[2]:.1%}")


mine, theirs = ([(g, a, z) for g in calls for a, z in calls[g]] for calls in (own, other)); alone = lambda g, a, z, them: all(y <= a - 60 or x >= z + 60 for x, y in them[g])
print(len(mine), "calls of the wearers of", len(own), "tags. A hunt begins within 30 s after | a hunt had ended within 30 s before")
show("the wearer's own calls", mine); show("  with no call of another whale within a minute", [c for c in mine if alone(*c, other)]); show("calls of other whales", theirs); show("  with no call of the wearer within a minute", [c for c in theirs if alone(*c, own)])
