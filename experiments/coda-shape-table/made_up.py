"""Do the controls give 0 where nothing is there, and find what is? Codas from a random generator, no whale in them. python3 made_up.py > made-up.txt (4 minutes)"""
import math, warnings
import numpy as np, engine as E

warnings.simplefilter("ignore"); rng = np.random.default_rng(20261229); DATES, SIZES = 1500, [6, 8, 12, 20, 40]
UN, EV, LO = (np.log(np.array([x]).T) for x in ([.12, .13, .16, .30], [.2] * 4, [.35, .32, .15, .14])); col = lambda *x: np.array([x]).T
A, B_, C = col(.2, .1, .1, .05), col(.1, .1, .1, .1), col(.05, .1, .1, .2)
WORLDS = {
    "gaps know nothing of each other": lambda z, t, d: UN + z * col(.1, .2, .2, .3),
    "one pace, equal jitter, even rhythm": lambda z, t, d: EV + .2 * t + z * B_,
    "one pace, equal jitter, uneven rhythm": lambda z, t, d: UN + .2 * t + z * B_,
    "one pace, first gap jitters most": lambda z, t, d: UN + .2 * t + z * A,
    "pace strong on some dates, absent on others": lambda z, t, d: UN + t * (0, .1, .3)[d % 3] + z * col(.2, .1, .1, .1),
    "another rhythm and jitter on every third date": lambda z, t, d: (UN, EV, LO)[d % 3] + .2 * t + z * (A, B_, C)[d % 3],
}
NAMES = ["last gap / first gap", "gap 3 / gap 2", "edge gaps / inner gaps", "second half / first half", "share of first gap", "share of last gap", "unevenness", "unevenness of inner gaps", "longest gap / shortest gap"]
dur = E.SIZES["duration"]


def rests(G, pace, names, B=40): Y = E.deal(G, B, rng, pace); return [E.rho(dur(G), E.measure(k, G)) - np.nanmean(E.rho(dur(Y), E.measure(k, Y))) for k in names]


def show(title, d): m = np.nanmean(d, 0); print(f"  {title:34s}", " ".join(f"{x:+.3f}" for x in m), f"  largest {np.abs(m).max():.3f}", flush=True); return m


print("Columns:", "; ".join(NAMES), "\nMean over", DATES, "dates with", SIZES, "codas. Standard error about .01\n\n1. SHAPE HAS NOTHING TO DO WITH PACE. Duration against shape")
worst = {"plain deal": 0, "pace deal": 0}
for w, f in WORLDS.items():
    X = [np.exp(f(rng.normal(size=(4, n)), rng.normal(size=(1, n)), d)) for d, n in enumerate(rng.choice(SIZES, DATES))]; print(w)
    show("as it is", np.array([[E.rho(dur(x), E.measure(k, x)) for k in NAMES] for x in X]))
    for title, pace in (("plain deal", False), ("pace deal", True)): worst[title] = max(worst[title], np.abs(show("minus " + title, np.array([rests(x, pace, NAMES) for x in X]))).max())
print("Largest error:", {k: round(float(v), 3) for k, v in worst.items()})

print("\n2. A SINGLE GAP WITH DURATION, plain deal (gap 1 to 4)")
for w in list(WORLDS)[:2]:
    X = [np.exp(WORLDS[w](rng.normal(size=(4, n)), rng.normal(size=(1, n)), d)) for d, n in enumerate(rng.choice(SIZES, DATES))]; g = [f"gap {k}" for k in range(1, 5)]; print(w)
    show("as it is", np.array([[E.rho(dur(x), E.measure(k, x)) for k in g] for x in X])); show("minus plain deal", np.array([rests(x, False, g) for x in X]))

print("\n3. A KNOWN RELATION. ln(gap 3 / gap 2) follows the pace with slope b, uneven rhythm. Reading 2 of gap 3 / gap 2, share of last gap, unevenness")
for b in (0, .1, .2, .4, .8):
    k = ["gap 3 / gap 2", "share of last gap", "unevenness"]; X = []
    for n in rng.choice(SIZES, DATES): t = .2 * rng.normal(size=(1, n)); X.append(np.exp(UN + t + b * t * col(0, -.5, .5, 0) + .1 * rng.normal(size=(4, n))))
    show(f"b = {b}", np.array([rests(x, True, k) for x in X]))

print("\n4. CLICKS WITH ANYTHING. Codas of 4 to 8 clicks, even rhythm, jitter 15%, pace has nothing to do with clicks: share of last gap, unevenness, longest / shortest, mean gap, duration")
k = ["share of last gap", "unevenness", "longest gap / shortest gap", "mean gap", "duration"]; R, D = [], []
for n in rng.choice(SIZES, 500):
    L = [math.log(.2) + .2 * rng.normal() + .15 * rng.normal(size=m) for m in rng.integers(3, 8, n)]; c = np.array([len(x) for x in L]); s = lambda q: [E.rho(c, np.array([E.measure(j, np.exp(x)[:, None])[0] for x in q])) for j in k]
    R.append(s(L)); D.append(np.nanmean([s(q) for q in E.deal_clicks(L, 15, rng)], 0))
show("as it is", np.array(R)); show("minus the deal", np.array(R) - np.array(D))

print("\n5. TYPES CUT OUT OF ONE CLOUD. One pace, equal jitter, nothing there. Codas get a type by the nearest of 4 centres in the gaps themselves. Inside a type")
T1, T2 = [], []
for _ in range(400):
    x = np.exp(UN + .25 * rng.normal(size=(1, 60)) + .15 * rng.normal(size=(4, 60))); cen = x[:, rng.choice(60, 4, False)]
    for _ in range(10): q = ((x[:, :, None] - cen[:, None]) ** 2).sum(0).argmin(1); cen = np.stack([x[:, q == j].mean(1) if (q == j).any() else cen[:, j] for j in range(4)], 1)
    a = [[E.rho(dur(x[:, q == j]), E.measure(k, x[:, q == j])) for k in NAMES] for j in range(4) if (q == j).sum() >= 6]; b = [rests(x[:, q == j], True, NAMES) for j in range(4) if (q == j).sum() >= 6]
    T1.append(np.nanmean(a, 0)); T2.append(np.nanmean(b, 0))
show("as it is", np.array(T1)); show("minus pace deal", np.array(T2))

print("\n6. FALSE FINDS of one test at p < .05, reading 2, by number of dates. 'Slack 0' tests the mean against 0, 'slack .05' is the rule of the plan")
for w in ("one pace, first gap jitters most", "pace strong on some dates, absent on others"):
    pool = np.array([rests(np.exp(WORLDS[w](rng.normal(size=(4, n)), rng.normal(size=(1, n)), d)), True, NAMES) for d, n in enumerate(rng.choice(SIZES, 6000))])
    for n in (20, 100): print(f"  {w}, {n} dates:", {f"slack {s}": round(float(np.mean([E.beyond(v[~np.isnan(v)], s) < .05 for i in range(6000 // n) for v in pool[i * n:(i + 1) * n].T])), 3) for s in (0, .05)})
