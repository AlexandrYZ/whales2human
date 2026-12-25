"""T-2877. Recount derived decisions, with one recording date omitted at a time."""
import csv
from pathlib import Path
from statistics import mean

root = Path(__file__).parent
with (root / "curves.csv").open() as stream:
    curves = list(csv.DictReader(stream))
with (root / "margins.csv").open() as stream:
    rows = list(csv.DictReader(stream))

dates = sorted({r["date"] for r in curves})
for start in (None, "30", "60", "90"):
    pool = [r for r in curves if start is None or r["start"] == start]
    print("Cosines", start or "pooled", len(pool),
          *[round(mean(float(r[k]) for r in pool), 5)
            for k in ("mean", "persistence", "acoustic", "movement")])
daily = [mean(float(r["movement"]) - float(r["acoustic"])
              for r in curves if r["date"] == day) for day in dates]
print("Dates with higher cosine", sum(v > 0 for v in daily), "of", len(dates))

for flag in (None, "updated", "fitted", "observed"):
    group = [r for r in rows if flag is None or int(r[flag])]
    misses = [sum(float(r[k]) < 0 for r in group)
              for k in ("short", "static", "acoustic", "movement")]
    print(flag or "all", len(group), misses)
    if flag == "observed":
        assert misses == [2, 3, 2, 2]

changes = []
for r in rows:
    a, b = float(r["acoustic"]), float(r["movement"])
    assert a and b
    if a * b < 0:
        changes.append(r["date"])
    if int(r["observed"]):
        print(r["date"], "late", r["updated"], "acoustic", a, "motion", b)
days = sorted({r["date"] for r in rows})
counts = [sum(d != day for d in changes) for day in days]
print("Changed", len(changes), "of", len(rows), "dates", len(days))
print("Changes dropping one date", min(counts), max(counts))
assert len(rows) == 1209 and len(curves) == 1249 and not changes
