"""Recount every number of T-CLICK-LETTERS that comes from clicks.csv.gz. Needs numpy. About a minute."""
import csv, gzip
from collections import Counter, defaultdict
import numpy as np
from check_tools import centres
from letters import HERE, NAMES, PITCH, nearest, vector

R = list(csv.DictReader(gzip.open(HERE / "clicks.csv.gz", "rt")))
Z = np.array([[int(v) for v in r["shape"].split()] for r in R]) / 50; L = np.array([NAMES.index(r["letter"]) for r in R])
SEA = {"S04": "Dominica", "S62R": "Dominica", "S07": "Dominica", "S08": "Hawaii", "SanctSound": "Hawaii", "SADEON": "US Atlantic"}
sea = np.array([SEA[r["source"]] for r in R]); rng = np.random.default_rng(0); K = PITCH[:23] / 1000
print(f"{len(R)} clicks; letters given again from the rounded shapes: {(nearest(Z) == L).mean():.3f} the same")

print("\n1. Every sea uses all five letters: share of clicks, %")
print("   " + " " * 12 + "".join(f"{n:>6}" for n in NAMES))
for s in ("Dominica", "US Atlantic", "Hawaii"): print(f"   {s:12s}" + "".join(f"{v:6.0f}" for v in np.bincount(L[sea == s], minlength=5) / (sea == s).sum() * 100))
print("   strongest pitch, kHz")
for s in ("Dominica", "US Atlantic", "Hawaii"): print(f"   {s:12s}" + "".join(f"{K[Z[(sea == s) & (L == j)].mean(0).argmax()]:6.1f}" for j in range(5)))

print("\n2. Known callers off Dominica: how much of a call's mix of letters does the whale explain? Shuffled inside a day")
G = defaultdict(list)
for i, r in enumerate(R):
    if r["whale"]: G[r["recording"], r["call"], r["whale"], r["date"], r["type"]].append(i)
C = [(k[2], k[3], k[4], np.bincount(L[v], minlength=5) / len(v), len(v)) for k, v in G.items() if len(v) >= 3]
many = {w for w, n in Counter(c[0] for c in C).items() if n >= 4}; C = [c for c in C if c[0] in many]
for w in sorted(many):
    q = [c for c in C if c[0] == w]; print(f"   {w}: {len(q):3d} calls on {len({c[1] for c in q})} dates, " + " ".join(f"{n} {v:.2f}" for n, v in zip(NAMES, np.mean([c[3] for c in q], 0))))
def whales(C, name):
    m = np.array([c[3] for c in C]); w = np.unique([c[0] for c in C], return_inverse=True)[1]; d = np.unique([c[1] for c in C], return_inverse=True)[1]
    for i in range(d.max() + 1): m[d == i] -= m[d == i].mean(0)
    f = lambda w: sum((w == i).sum() * (m[w == i].mean(0) ** 2).sum() for i in range(w.max() + 1)) / (m ** 2).sum()
    o, n = f(w), []
    for _ in range(2000):
        v = w.copy()
        for i in range(d.max() + 1): j = np.flatnonzero(d == i); v[j] = v[rng.permutation(j)]
        n.append(f(v))
    print(f"   {name}: {o:.3f}, shuffled {np.mean(n):.3f}, p {(1 + (np.array(n) >= o - 1e-12).sum()) / 2001:.4f} ({len(C)} calls)")
whales(C, "all known callers"); whales([c for c in C if c[0] != "5727"], "without 5727"); whales([c for c in C if c[2] == "1+1+3"], "only the 1+1+3 rhythm")
q = [c[3][4] for c in C if c[0] == "5727"]; print("   5727: calls with every click I:", sum(v == 1 for v in q), "of", len(q))

print("\n3. Sorting again from other random starts (2,000 clicks from each large source): share of clicks with the same letter")
V = vector(Z); src = np.array([r["source"] for r in R])
def order(c): l = (V @ c.T * 2 - (c ** 2).sum(1)).argmax(1); b = [(Z[l == j][:, 12:].mean() - Z[l == j][:, :11].mean()) for j in range(len(c))]; return np.argsort(np.argsort(b))[l]
for k in (4, 5, 6):
    s = [order(centres(np.concatenate([V[r.choice(np.flatnonzero(src == q), min(2000, (src == q).sum()), replace=False)] for q in ("S04", "S07", "S08", "S62R", "SADEON")]), k, r)) for r in (np.random.default_rng(i) for i in range(5))]
    a = [(s[i] == s[j]).mean() for i in range(5) for j in range(i)]; print(f"   {k} letters: mean {np.mean(a):.2f}, worst {min(a):.2f}")

print("\n4. Atwood (5586) on tag sw061b, calls deeper than 60 m: share of clicks by letter, %. Old recipe has six letters, A O U dull")
T = list(csv.DictReader(open(HERE / "atwood.csv")))
for name, up in (("going down", False), ("going up", True)):
    q = [r for r in T if float(r["depth_m"]) >= 60 and (float(r["vertical_ms"]) < -.5 if up else float(r["vertical_ms"]) > .5)]
    a, b = "".join(r["old_letters"] for r in q), "".join(r["new_letters"] for r in q)
    print(f"   {name:10s} {len(q)} calls; old: dull {sum(a.count(c) for c in 'AOU') / len(a) * 100:.0f}; new: " + " ".join(f"{c} {b.count(c) / len(b) * 100:.0f}" for c in NAMES))
for name, f in (("deeper than 60 m", lambda d: d >= 60), ("above 20 m", lambda d: d < 20)):
    q = [[int(v) for v in r["shape"].split()] for r in T if f(float(r["depth_m"]))]; print(f"   strongest pitch {name}: {K[np.mean(q, 0).argmax()]:.1f} kHz ({len(q)} calls)")
