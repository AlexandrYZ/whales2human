"""Second count for score.py, written another way: strangers are drawn as real whale-minutes of two
different days, and a planted error shows what the test would have seen.

python3 -I experiments/one-echo/check.py
"""
import csv, random
from collections import defaultdict
from pathlib import Path
from statistics import fmean, pstdev

A = Path(__file__).resolve().parent.parent / "adeon"
rng, cases = random.Random(11), []
for minutes, pairs in (("vertical-minutes.csv", "heading-pairs.csv"), ("season-minutes.csv", "season-pairs.csv")):
    rows = list(csv.DictReader(open(A / minutes)))
    site = lambda r: r["station_day"][:3]
    ofsite = defaultdict(list)
    for r in rows:
        ofsite[site(r)].append(float(r["depth"]))
    z = lambda r: (float(r["depth"]) - fmean_[site(r)]) / sd_[site(r)]
    fmean_, sd_ = {s: fmean(v) for s, v in ofsite.items()}, {s: pstdev(v) for s, v in ofsite.items()}
    for r in rows:
        r["z"], r["far"] = z(r), float(r["range"])
    at = {(r["recording"], r["whale"], r["minute"]): r for r in rows}
    whale = defaultdict(list)
    for r in rows:
        whale[r["recording"], r["whale"]].append(r)
    seen = {}

    def like(r):
        """whale-minutes of the same site on other days, range within 10%"""
        k = site(r), r["far"], r["station_day"]
        if k not in seen:
            seen[k] = [q for q in rows if site(q) == k[0] and q["station_day"] != k[2] and .9 * k[1] <= q["far"] <= 1.1 * k[1]]
        return seen[k]

    for p in csv.DictReader(open(A / pairs)):
        for a in whale[p["recording"], p["whale_a"]]:
            b = at.get((p["recording"], p["whale_b"], a["minute"]))
            if b and min(len(like(a)), len(like(b))) >= 20:
                s = []
                while len(s) < 40:
                    x, y = rng.choice(like(a)), rng.choice(like(b))
                    if x["station_day"] != y["station_day"]:
                        s.append(x["z"] * y["z"])
                cases.append((a["station_day"], float(p["degrees_apart"]), a["z"] * b["z"], fmean(s), a["z"] ** 2))


def line(name, c):
    days = defaultdict(list)
    for d, _, r, s, _ in c:
        days[d].append(r - s)
    v = list(days.values())
    boot = []
    for _ in range(3000):
        q = [x for _ in v for x in rng.choice(v)]
        boot.append(fmean(q))
    boot.sort()
    print(f"{name}: {len(c)} pair-minutes, {len(v)} days, real minus strangers {fmean(r - s for _, _, r, s, _ in c):+.3f} "
          f"({boot[75]:+.2f} to {boot[2924]:+.2f})")


line("all", cases)
wide, close = [c for c in cases if c[1] >= 20], [c for c in cases if c[1] < 10]
line("20 degrees and more", wide)
line("5 to 10 degrees", close)
line("30 degrees and more", [c for c in cases if c[1] >= 30])
print("planted in pairs under 10 degrees, on top of what is there: a share given the partner's depth")
for share in (.1, .3, .5):
    line(f"  {share:.0%}", [(d, g, zz if rng.random() < share else r, s, zz) for d, g, r, s, zz in close])
