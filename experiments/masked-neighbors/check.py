"""T-2878. Audit paired window losses. No libraries outside Python required."""
import csv
from pathlib import Path
from statistics import mean

with Path(__file__).with_name("losses.csv").open() as stream:
    rows = list(csv.DictReader(stream))
collections = sorted({r["collection"] for r in rows})
for name in ["all"] + collections:
    group = [r for r in rows if name == "all" or r["collection"] == name]
    scores = [mean(float(r[k]) for r in group)
              for k in ("net", "neighbors", "median", "reassigned")]
    exact = [sum(int(r[k]) for r in group) for k in ("net_exact", "neighbors_exact")]
    print(name, len(group), [round(x, 2) for x in scores], exact)
    matched = [r for r in group if r["within"]]
    if matched:
        print("  same recording", len(matched),
              *[round(mean(float(r[k]) for r in matched), 2) for k in ("net", "within")])
    if name == "all":
        assert len(group) == 836 and len(matched) == 611 and exact == [130, 190]
        assert [round(x, 2) for x in scores] == [80.62, 67.30, 113.65, 88.73]

gaps = []
for name in collections:
    delta = mean(float(r["net"]) - float(r["neighbors"])
                 for r in rows if r["collection"] != name)
    gaps.append(delta)
    print("Omit", name, round(delta, 2))
print("Range in ms", round(min(gaps), 2), round(max(gaps), 2))
assert min(gaps) > 0
