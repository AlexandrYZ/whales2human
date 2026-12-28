"""Recount the page from echoes.csv. Standard library only: python3 -I experiments/echo-angles/check.py"""
import csv
from math import atan2, cos, degrees, hypot, radians, sin
from pathlib import Path

DEPTH, SPEED = 868.0, 1500.0
rows = list(csv.DictReader(open(Path(__file__).resolve().parent / "echoes.csv")))


def expected(elevation, delay_ms):
    """Elevation of the surface echo from the elevation of the click and the delay: straight rays, level sea floor."""
    s, c = sin(radians(elevation)), cos(radians(elevation))
    extra = lambda r: hypot(r * c, 2 * DEPTH - r * s) - r - SPEED * delay_ms / 1e3
    low, high = 1.0, 0.9999 * DEPTH / s if s > 0.01 else 60000.0
    for _ in range(200):
        mid = (low + high) / 2
        low, high = (mid, high) if extra(mid) > 0 else (low, mid)
    return degrees(atan2(2 * DEPTH - low * s, low * c)), DEPTH - low * s


right, near, off = [], [], []
for r in rows:
    if r["verdict"] == "not measured":
        continue
    e1, e2, turn = (float(r[k]) for k in ("elevation_click", "elevation_echo", "bearing_change"))
    want, r["depth"] = expected(e1, float(r["echo_delay_ms"]))
    r["miss"] = abs(e2 - want)
    good = e2 - e1 >= 5 and abs(turn) <= 15 and r["miss"] <= 10
    assert good == (r["verdict"] == "right"), r
    (right if good else near if r["miss"] <= 10 and e2 > e1 + 1 else off).append(r)
n = len(right) + len(near) + len(off)
print(f"groups with an echo: {len(rows)}, direction measured: {n}")
print(f"right by the rule: {len(right)}; fit in elevation only: {len(near)}; neither: {len(off)}")
miss = sorted(r["miss"] for r in right)
print(f"difference from the expected elevation, right ones: median {miss[len(miss) // 2]:.1f}, largest {miss[-1]:.1f} degrees")
moved = [r[k] for r in rows for k in ("moved_m45", "moved_m30", "moved_30", "moved_45")]
print(f"delay moved: {moved.count('right')} right of {len(moved) - moved.count('not measured')} measured")
both = lambda k: sum(int(r[k + "_before"]) >= 6 and int(r[k + "_after"]) >= 6 for r in rows)
print(f"inside steady clicking from the same direction: {both('same_direction_10s')} of {len(rows)}; mirrored direction: {both('mirrored_10s')}")
over = [r for r in near if float(r["elevation_click"]) > 75]
print(f"whale nearly overhead: {len(over)} groups, depth {over[0]['depth']:.0f} m at {over[0]['start_s']} s to {over[-1]['depth']:.0f} m at {over[-1]['start_s']} s")
for day in sorted({r["recording"][8:16] for r in rows}):
    count = lambda part: sum(r["recording"][8:16] == day for r in part)
    print(f"{day}: {count(rows)} groups, right {count(right)}, elevation only {count(near)}, neither {count(off)}")
