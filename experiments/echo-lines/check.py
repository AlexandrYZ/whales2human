"""Recount every number of theories/current/echo-lines.md from the tables. Python standard library only."""
import csv, pathlib, random
D = pathlib.Path(__file__).parent; R = lambda n: list(csv.DictReader(open(D / n)))
w = [r for r in R("windows.csv") if r["used_for_tuning"] == "0"]
a, b = (sum(int(r[k]) for r in w) for k in ("with_line", "with_line_shaken"))
print(f"stretches not used for tuning {len(w)}: windows with an echo line {a}, after shaking {b} ({100 * b / a:.1f}%)")
L = R("lines.csv")
days = {r["stretch"].rsplit("_", 1)[1][:8] for r in L}
print(f"clean echo lines {len(L)} in {len({r['stretch'] for r in L})} stretches on {len(days)} days, clicks {sum(int(r['clicks']) for r in L)}")
C = R("counts.csv")
s = lambda k, rows: sum(float(r[k]) for r in rows)
def report(name, rows, f, seed=0):
    by = {}
    for r in rows: by.setdefault(r["day"], []).append(r)
    g = random.Random(seed); keys = list(by)
    b = sorted(f([r for d in g.choices(keys, k=len(keys)) for r in by[d]]) for _ in range(2000))
    print(f"{name}: {100 * f(rows):.1f}%, range over days {100 * b[50]:.1f} to {100 * b[1949]:.1f}%")
for r in C: r["day"] = r["stretch"].rsplit("_", 1)[1][:8]
print(f"counted {s('counted', C):.0f} in {len(C)} stretches, at the line {s('at_line', C):.0f}, beside it {s('beside_line', C):.0f}")
report("echo share of counted clicks", C, lambda R: (s("at_line", R) - s("beside_line", R)) / s("counted", R))
Q = list(csv.DictReader(open(D / "slices.csv")))
for h in ("choose", "confirm", "atlantic"):
    for k in ("quiet_loud", "rest"):
        R = [r for r in Q if r["half"] == h and r["slice"] == k]
        report(f"{h} {k}: real share of {s('at_line', R):.0f} matches (short gaps {100 * s('short_gaps', R) / s('gaps', R):.1f}%)", R, lambda R: 1 - s("beside_line", R) / max(1, s("at_line", R)))
