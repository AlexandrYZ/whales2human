"""Recount every number of theories/current/echo-lines.md from the three tables. Python standard library only."""
import csv, pathlib, random
D = pathlib.Path(__file__).parent; R = lambda n: list(csv.DictReader(open(D / n)))
w = [r for r in R("windows.csv") if r["used_for_tuning"] == "0"]
a, b = (sum(int(r[k]) for r in w) for k in ("with_line", "with_line_shaken"))
print(f"stretches not used for tuning {len(w)}: windows with an echo line {a}, after shaking {b} ({100 * b / a:.1f}%)")
L = R("lines.csv")
days = {r["stretch"].rsplit("_", 1)[1][:8] for r in L}
print(f"clean echo lines {len(L)} in {len({r['stretch'] for r in L})} stretches on {len(days)} days, clicks {sum(int(r['clicks']) for r in L)}")
C = [r for r in R("counts.csv") if int(r["echo_lines"])]
s = lambda k, rows=C: sum(int(r[k]) for r in rows)
by = {}
for r in C: by.setdefault(r["stretch"].rsplit("_", 1)[1][:8], []).append(r)
for name, n, e, m in (("clicks reported by the detector and counted as separate", "counted", "counted_echoes", "counted_echoes_moved"), ("wide net of possible clicks, separate ones", "candidates_separate", "candidate_echoes", "candidate_echoes_moved")):
    f = lambda rows: (s(e, rows) - s(m, rows)) / s(n, rows)
    g = random.Random(0); keys = list(by)
    boot = sorted(f([r for d in g.choices(keys, k=len(keys)) for r in by[d]]) for _ in range(2000))
    print(f"{name}: {s(n)} in {len(C)} stretches, echoes {s(e)}, with lines moved {s(m)}; share {100 * f(C):.1f}%, range over days {100 * boot[50]:.1f} to {100 * boot[1949]:.1f}%")
