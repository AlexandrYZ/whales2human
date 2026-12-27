"""How many beginnings of the tables had a faint train before them? From the results of gate.py, no sound needed. Run from the root of the repository

    python3 share.py experiments/turn-to-starter/results/even        prints the shares and tests the rule of use
    python3 share.py table OUT.csv.gz                                every beginning of both halves with yes or no"""
import collections, csv, pathlib, sys
import numpy as np
sys.path[:0] = [str(pathlib.Path(__file__).parent)]
from gate import LIMIT, SPOT, rows, week, write

HERE = pathlib.Path(__file__).parent
found = lambda r: float(r["score"]) >= LIMIT and float(r["off"]) <= SPOT
known = {(r["recording"], round(float(r["begin"]), 2)): r for r in rows(HERE / "begin.csv.gz") if r["recorder"] == "BLE2018-384"}
key = lambda r: (r["recording"], round(float(r["begin"]), 2))


def shares(folder):
    R = rows(pathlib.Path(folder) / "beginnings.csv.gz"); real, side = [r for r in R if r["turned"] == "0"], [r for r in R if r["turned"] != "0"]; P = [r for r in rows(pathlib.Path(folder) / "planted.csv.gz") if r["level"] == ""]
    weeks = sorted({week(r["recording"]) for r in real}); g = np.random.default_rng(0); draws = g.integers(len(weeks), size=(4000, len(weeks)))

    def by_week(X):
        c = collections.defaultdict(lambda: [0, 0])
        for r in X: c[week(r["recording"])][0] += found(r); c[week(r["recording"])][1] += 1
        return np.array([c[w] for w in weeks], float)
    def show(name, X, Y):
        a, b = by_week(X), by_week(Y); f, t = a.sum(0), b.sum(0); F, T = f[0] / f[1], t[0] / t[1]; A, B = a[draws].sum(1), b[draws].sum(1); k = (A[:, 1] > 0) & (B[:, 1] > 0); fs, ts = A[k, 0] / A[k, 1], B[k, 0] / B[k, 1]; c = (fs - ts) / (1 - ts)
        q = lambda x: "{:.0f} to {:.0f}".format(*(100 * np.percentile(x, (2.5, 97.5)))); print(f"{name}: {f[0]:.0f} of {f[1]:.0f}, {100 * F:.0f}% ({q(fs)}). In turned directions of these {100 * T:.0f}% of {t[1]:.0f}. Without the false finds {100 * (F - T) / (1 - T):.0f}% ({q(c)})")
    ids = lambda X: {key(r) for r in X}; pick = lambda k: ([r for r in real if k(r)], [r for r in side if key(r) in ids([x for x in real if k(x)])])
    print(len(weeks), "weeks,", len({r["recording"] for r in real}), "recordings"); show("All beginnings", real, side); w = by_week(real); s = 100 * w[:, 0] / w[:, 1]; many = w[:, 1] >= 10
    print(f"   of the {many.sum()} weeks with 10 beginnings or more the lowest has {s[many].min():.0f}%, the highest {s[many].max():.0f}%. Without the week with the most beginnings ({w[:, 1].max():.0f}): {100 * np.delete(w, w[:, 1].argmax(), 0)[:, 0].sum() / np.delete(w, w[:, 1].argmax(), 0)[:, 1].sum():.0f}%")
    print(f"   where nothing had begun (places of planted trains, nothing planted): {sum(map(found, P))} of {len(P)}")
    show("No followed whale within 12 degrees", *pick(lambda r: float(r["nearest"]) >= 12))
    for a, z in ((0, 14), (14, 16), (16, 18), (18, 22), (22, 99)): show(f"{a} to {z} dB", *pick(lambda r: a <= float(r["loud"]) < z))
    rule = lambda r: float(r["loud"]) >= 18 and known[key(r)]["before60"] == "0"
    show("Rule of use, 18 dB or louder and no click within 6 degrees in 60 s", *pick(rule)); show("All others", *pick(lambda r: not rule(r)))


def table(out):
    T = []
    for half in ("odd", "even"):
        for r in rows(HERE / f"results/{half}/beginnings.csv.gz"):
            if r["turned"] != "0": continue
            k = known[key(r)]; T.append({"recording": r["recording"], "weeks": half, **{c: k[c] for c in ("begin", "bearing", "height", "clicks", "pace", "loud", "before60", "listeners")}, "train_before": "yes" if found(r) else "no", "score": r["score"], "degrees_off": r["off"], "train_first_s": r["first"], "train_last_s": r["last"], "train_clicks": r["clicks"]})
    T.sort(key=lambda r: (r["recording"], float(r["begin"]))); write(pathlib.Path(out), T); print(len(T), "beginnings, a train before", sum(r["train_before"] == "yes" for r in T))


if __name__ == "__main__":
    if sys.argv[1:2] == ["table"]: table(sys.argv[2])
    elif sys.argv[1:]: shares(sys.argv[1])
    else: sys.exit(__doc__)
