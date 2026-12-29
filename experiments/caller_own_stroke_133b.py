"""Post hoc: keep sw133b, the held tag the scorer dropped for having no own coda.

The plan (caller-own-stroke-plan.md) lists sw133b among the held tags and tests support
by date, so a tag without own codas still belongs to its date: its points are cue-negative.
load_all() in caller_own_stroke.py left it out. The frozen fit, the t + 15 edge gate and the
planned gain are unchanged here; only the held points differ. It also prints each file's own
sampling rate: the plan calls all of them 10 Hz, but sw133b and sw134a are 12.5 Hz, and the
scorer used the rate in the file. B2 reads both as 10 Hz, by the letter of the plan. Two more
runs keep only points whose windows lie inside documented wear
(behaviour-labels/deployments.csv). The rotation null (planned seed) and the future placebo
are repeated for A and B, so that the plan's verdict rule can be read with sw133b kept.
It cannot change the planned verdict: these dates were scored before this check.

    python3 -I experiments/caller_own_stroke_133b.py --retag RETAG.csv --tags S06_DIR
"""
import argparse
import csv
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import caller_own_stroke as S  # noqa: E402
import caller_own_turn as T  # noqa: E402


COVER, CODAS = {}, {}


def rule(ms, dev, pts, cue, draws=999):
    """The scorer's rotation null, future placebo and verdict rule on the given held points."""
    G, npos, nd, sc = S.summary(S.by_date(ms, pts, cue))
    rng = np.random.default_rng(S.SEED)
    bytag = defaultdict(list)
    for p in pts:
        bytag[p["tag"]].append(p)
    own = {t: [c for c in CODAS[t] if c[1] == 1] for t in bytag}
    other = {t: np.array(sorted(c[0] for c in CODAS[t] if c[1] != 1)) for t in bytag}
    saved = [(p[cue], p["ownhist"], p["activity"]) for p in pts]
    null = []
    for _ in range(draws):
        for t, q in bytag.items():
            if not own[t]:
                continue  # nothing to rotate; no draw is used, so the other tags keep the planned draws
            ot, _ol = T.rotate(np.array([c[0] for c in own[t]]), np.array([c[2] for c in own[t]]), COVER[t], rng)
            for p in q:
                x = p["t"]
                p[cue] = int(T.count_in(ot, x - S.CUE, x) > 0)
                p["ownhist"] = T.count_in(ot, x - S.GAP, x - S.CUE)
                p["activity"] = T.count_in(ot, x - S.GAP, x) + T.count_in(other[t], x - S.GAP, x)
        r = S.by_date(ms, pts, cue)
        null.append(float(np.mean([r[d]["mb"] - r[d]["mc"] for d in sc])))
    for p, s in zip(pts, saved):
        p[cue], p["ownhist"], p["activity"] = s
    pval = (1 + sum(x >= G for x in null)) / (1 + draws)
    rf = S.by_date(S.models(dev, "F1"), pts, "F1")
    gf = float(np.mean([rf[d]["mb"] - rf[d]["mc"] for d in sc]))
    if G > 0 and npos >= math.ceil(2 * nd / 3) and pval <= 0.05 and gf < G / 2:
        v = "HELD"
    elif G <= 0 or pval > 0.20:
        v = "NOT HELD"
    else:
        v = "INCONCLUSIVE"
    print(f"  rotation p={pval:.3f}, future placebo {gf:+.5f}; the plan's rule would read {v}")


def points(a, table, as_10hz=False):
    """load_all() of the scorer without its 'no own codas' exclusion."""
    codas, _ = T.load_retag(a.retag)
    pts, info = [], {}
    for tag in sorted(table):
        c = codas.get(tag, [])
        rec = T.load_prh(a.tags, tag)
        if as_10hz:
            rec["fs"] = 10.0
        p, cov, skipped = S.build(tag, table[tag], c, rec)
        COVER[tag], CODAS[tag] = cov, c
        pts += p
        info[tag] = (rec["file"], rec["fs"], len(c), sum(x[1] == 1 for x in c), len(p), dict(skipped))
    return pts, info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--retag", required=True)
    ap.add_argument("--tags", required=True)
    a = ap.parse_args()
    wear = {}
    with open(HERE / "behaviour-labels" / "deployments.csv", newline="") as f:
        for r in csv.DictReader(f):
            wear["sw" + r["tag"].split("_")[1]] = (float(r["on_whale_s"]), float(r["off_whale_s"]))

    dev, dinfo = points(a, T.DEV)
    held, hinfo = points(a, T.HELD)
    print("## Tags: file, sampling rate, codas, own codas, points, skipped, documented wear (s)")
    for split, info in (("dev ", dinfo), ("held", hinfo)):
        for tag, (name, fs, nc, no, np_, sk) in info.items():
            print(f"  {split} {tag} {name} fs={fs:g} Hz codas={nc} own={no} points={np_} skipped={sk} "
                  f"wear {wear[tag][0]:.0f} to {wear[tag][1]:.0f}")
    devscored = [p for p in dev if dinfo[p["tag"]][3] > 0]
    print(f"development points {len(devscored)} (tags with an own coda), {len(dev)} with every listed tag")
    cue = S.FROZEN_CUE
    ms = S.models(devscored, cue)

    def out(label, q, m=ms):
        print(f"\n## {label}: {len(q)} points, cue+ {sum(p[cue] for p in q)}")
        S.show(S.by_date(m, q, cue), "held")

    inside = lambda p: p["t"] - 21 >= wear[p["tag"]][0] and p["t"] + 15 <= wear[p["tag"]][1]
    out("A. Planned run (sw133b left out)", [p for p in held if p["tag"] != "sw133b"])
    rule(ms, devscored, [p for p in held if p["tag"] != "sw133b"], cue)
    out("B. sw133b kept, as the plan lists it", held)
    rule(ms, devscored, held, cue)
    q = [p for p in held if p["tag"] == "sw133b"]
    y = np.array([p["y"] for p in q])
    b, c = T.pred(ms[0], S.mat(q)), T.pred(ms[1], S.mat(q, cue))
    print(f"  sw133b alone: {len(q)} points, cue+ 0, mean outcome {y.mean():.3f}, mean forecast rival {b.mean():.3f} "
          f"and cue model {c.mean():.3f}, gain {np.mean((b - y) ** 2) - np.mean((c - y) ** 2):+.5f}")
    out("B2. As B, with the 12.5 Hz files indexed at 10 Hz, by the letter of the plan", points(a, T.HELD, True)[0])
    lost = Counter(p["tag"] for p in held if not inside(p))
    print(f"\npoints with a window (t-21, t+15] outside documented wear: held {dict(lost)}, "
          f"development {dict(Counter(p['tag'] for p in devscored if not inside(p)))}")
    out("C. sw133b kept, held points inside documented wear only", [p for p in held if inside(p)])
    out("D. As C, development points inside documented wear only (refit)", [p for p in held if inside(p)],
        S.models([p for p in devscored if inside(p)], cue))
    out("E. sw133b left out, both splits inside documented wear (refit)",
        [p for p in held if inside(p) and p["tag"] != "sw133b"], S.models([p for p in devscored if inside(p)], cue))


if __name__ == "__main__":
    main()
