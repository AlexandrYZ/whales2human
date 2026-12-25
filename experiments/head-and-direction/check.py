"""Recounts the result from the tables here, without sound. python3 -I check.py   (Python only, about a second)"""
import collections, csv, gzip, math, os
H = os.path.dirname(os.path.abspath(__file__)); read = lambda n: csv.DictReader(gzip.open(os.path.join(H, n), "rt"))
G = collections.defaultdict(list)
for r in read("groups.csv.gz"): G[r["minute"], r["line"]].append(r)
slow = lambda q: [g for g in q if float(g["gap_s"]) >= .2]
def passes(q):
    ms = [float(g["head_ms"]) for g in slow(q) if float(g["head_score"]) > 3.5]
    return any(sum(abs(a - b) <= .2 + 1e-9 for b in ms) >= 2 for a in ms)
def upper(k, n):   # exact two-sided 95% range of k in n
    tail = lambda p, a, b: sum(math.comb(n, i) * p**i * (1 - p)**(n - i) for i in range(a, b))
    def solve(f):
        a, b = 0., 1.
        for _ in range(60): m = (a + b) / 2; a, b = (m, b) if f(m) else (a, m)
        return a
    return (0. if k == 0 else solve(lambda p: tail(p, k, n + 1) < .025)), (1. if k == n else solve(lambda p: tail(p, 0, k + 1) > .025))
def show(name, L):
    c = [q for q in L if len(slow(q)) >= 2]; day = lambda q: q[0]["minute"][:13]; d, p = {day(q) for q in c}, {day(q) for q in c if passes(q)}; a = upper(len(p), len(d)) if d else (0, 1)
    print(f"{name:34s} lines {len(L):5d} | could pass {len(c):4d}, pass {sum(map(passes, c)):4d} | days that could {len(d):2d}, with a passing line {len(p)} ({a[0]:.3f} to {a[1]:.3f})")
whale = [q for q in G.values() if q[0]["seen"] == "Sperm whale"]; mixed = [q for q in G.values() if "Sperm whale" in q[0]["seen"] and q[0]["seen"] != "Sperm whale"]; other = [q for q in G.values() if "Sperm whale" not in q[0]["seen"]]
show("sperm whales, all", whale + mixed); show("  alone", whale); show("  with others", mixed); show("other animals", other); show("  days that did not set the rule", [q for q in other if q[0]["in_practice_day"] == "0"])
for n in ("Short-finned pilot whale", "Risso's dolphin", "False killer whale"): show("  " + n + " alone", [q for q in other if q[0]["seen"] == n])
print("passing sperm whale lines by day", dict(collections.Counter(q[0]["minute"][:13] for q in whale + mixed if passes(q)).most_common()))
med = lambda v: (lambda s: (s[len(s) // 2] + s[(len(s) - 1) // 2]) / 2)(sorted(v))
print("share of lines that pass, by level (could pass only)")
for a, b in ((0, 12), (12, 16), (16, 20), (20, 25), (25, 99)):
    print(f"  {a:2d} to {b:2d} dB:", *[f"{n} {sum(map(passes, z)) / max(1, len(z)):.3f} of {len(z)}" for n, L in (("sperm whales", whale + mixed), ("other animals", other)) for z in [[q for q in L if len(slow(q)) >= 2 and a <= med([float(g["level_dB"]) for g in q]) < b]]], sep="  ")
T = collections.defaultdict(list); [T[r["minute"], r["line"]].append(float(r["t_s"])) for r in read("whale_clicks.csv.gz")]
print("clicks in passing whale lines", sum(map(len, T.values())), "| without another of the line in the 90 ms before", sum(1 for t in map(sorted, T.values()) for i, x in enumerate(t) if i == 0 or x - t[i - 1] >= .09), "| lines", len(T), "| the same lines as above:", {k for k, q in G.items() if "Sperm whale" in q[0]["seen"] and passes(q)} == set(T))
