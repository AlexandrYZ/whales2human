"""Planted gate for again.py: worlds whose truth we know, on the real skeleton.

    python3 experiments/accepted-again/hour/gate.py > experiments/accepted-again/hour/gate.txt
    python3 experiments/accepted-again/hour/gate.py --repair > experiments/accepted-again/hour/gate-repair.txt

Times, sites, bearings, ranges, not_with and gaps are real; the values are replaced, except in the
last part, where real values are forecast from whales of a WRONG day. The gain of the really
aligned partners with real values (G1, G2) is never computed here.
"""
import argparse
import sys

import again
import numpy as np

SHARE = {"offsets": 0.15, "clock": 0.15, "finding": 0.35}


# ---------------------------------------------------------------- planted values, one column per world

def project(t, measure, parts):
    """Course: two components of a velocity seen along each whale's tangent. Others: the first component."""
    if measure != "course":
        return parts[0]
    a = np.radians(t["bearing"])[:, None]
    return -np.sin(a) * parts[0] + np.cos(a) * parts[1]


def finish(t, measure, signal, share, rng):
    """Add each whale's own noise, then treat the values as the published table was treated:
    every site has mean 0 and spread 1 (course: spread only)."""
    y = signal + np.sqrt(1 - share) * rng.standard_normal(signal.shape)
    there = np.isfinite(t[measure])
    for s in np.unique(t["station"]):
        here = there & (t["station"] == s)
        if here.sum() < 2:
            continue
        v = y[here]
        if measure != "course":
            v = v - v.mean(0)
        y[here] = v / np.sqrt((v ** 2).mean(0))
    return y


def one_per_deployment(t, draw):
    names, index = np.unique(t["deployment"], return_inverse=True)
    return draw(len(names))[index]


def offsets(t, measure, worlds, rng, fixed=False):
    """Rival A: every deployment has its own constant (course: its own constant velocity).
    fixed: every deployment's offset has the same size and only its sign or direction is drawn."""
    size = np.sqrt(SHARE["offsets"])
    if not fixed:
        parts = [size * one_per_deployment(t, lambda n: rng.standard_normal((n, worlds))) for _ in range(2)]
    elif measure == "course":
        turn = one_per_deployment(t, lambda n: rng.uniform(0, 2 * np.pi, (n, worlds)))
        parts = [np.sqrt(2) * size * np.cos(turn), np.sqrt(2) * size * np.sin(turn)]
    else:
        parts = [size * one_per_deployment(t, lambda n: rng.choice([-1.0, 1.0], (n, worlds)))]
    return finish(t, measure, project(t, measure, parts), SHARE["offsets"], rng)


def clock(t, measure, worlds, rng):
    """Rival B: a 24 h wave with a fixed phase per deployment (course: a phase for each velocity component)."""
    size = np.sqrt(2 * SHARE["clock"])
    angle = 2 * np.pi * (t["hour"] % 24)[:, None] / 24
    parts = [size * np.cos(angle - one_per_deployment(t, lambda n: rng.uniform(0, 2 * np.pi, (n, worlds)))) for _ in range(2)]
    return finish(t, measure, project(t, measure, parts), SHARE["clock"], rng)


def finding(t, measure, worlds, rng, keeps=2.0, share=None):
    """The finding: an Ornstein-Uhlenbeck component per site whose memory falls to 1/e in 2 h."""
    share = SHARE["finding"] if share is None else share
    parts = []
    for _ in range(2 if measure == "course" else 1):
        x = np.empty((len(t["hour"]), worlds))
        for s in np.unique(t["station"]):
            rows = np.nonzero(t["station"] == s)[0]
            rows = rows[np.argsort(t["hour"][rows], kind="stable")]
            x[rows[0]] = rng.standard_normal(worlds)
            for a, b in zip(rows, rows[1:]):
                r = np.exp(-(t["hour"][b] - t["hour"][a]) / keeps)
                x[b] = r * x[a] + np.sqrt(1 - r * r) * rng.standard_normal(worlds)
        parts.append(np.sqrt(share) * x)
    return finish(t, measure, project(t, measure, parts), share, rng)


# ---------------------------------------------------------------- real values, wrong day

def wrong_partners(tables, measure, worlds, rng):
    """The whole test, weights refitted, once per matching. Returns G0, G2 and G2's interval."""
    sides = {n: again.Side(tables[n], measure) for n in tables}
    wrong = {}
    for n, s in sides.items():
        w = wrong[n] = again.WrongDays(s)
        print(f"    {n}: {w.usable.sum()} of {len(w.ours)} scored whales have a stand-in on another day "
              f"(median {np.median(w.choices[w.usable]):.0f} days to choose from, {(w.choices[w.usable] == 1).sum()} with only one)")
        s.scored = np.zeros(len(s.rows), bool)
        s.scored[w.ours[w.usable]] = True      # the others leave all steps
    pick = {n: wrong[n].draw(worlds, rng) for n in wrong}
    values = [tables[n][measure][sides[n].rows][:, None] for n in ("development", "test")]
    r = again.steps(sides["development"], sides["test"], *values,
                    forecast=lambda n, v: (wrong[n].M @ v)[:, 0][pick[n]])
    low, high = again.interval(r["G2"]["error"], np.broadcast_to(r["G2"]["square"], r["G2"]["error"].shape),
                               sides["test"].t["week"][sides["test"].scored])
    g = lambda s: 1 - r[s]["error"].sum(0) / r[s]["square"].sum(0)
    return g("G0"), g("G2"), low, high


# ---------------------------------------------------------------- the gate

def planted(tables, make, worlds, rng, far):
    """Stands per world for the four measures, and a line of numbers for each."""
    stands = {}
    for m in again.MEASURES:
        y = {n: make(tables[n], m, worlds, rng) for n in ("development", "test")}
        for f in ((False, True) if far else (False,)):
            sides = [again.Side(tables[n], m, f) for n in ("development", "test")]
            r = again.steps(*sides, y["development"][sides[0].rows], y["test"][sides[1].rows])
            week = sides[1].t["week"][sides[1].scored]
            g = {s: again.gain(r[s]["error"], r[s]["square"]) for s in ("G0", "G1", "G2")}
            low0, _ = again.interval(r["G0"]["error"], r["G0"]["square"], week)
            low1, _ = again.interval(r["G1"]["error"], r["G1"]["square"], week)
            low, high = again.interval(r["G2"]["error"], r["G2"]["square"], week)
            s = again.is_standing(g["G0"], g["G2"], low)
            stands[m, f] = s
            falls = (low <= 0) & ((high < 0) | (high < g["G0"] / 2))
            weak = (low > 0) & ~s
            print(f"    {m + (' (far)' if f else ''):21s} stands {100 * s.mean():5.1f}%  weakened {100 * weak.mean():5.1f}%  "
                  f"falls {100 * falls.mean():5.1f}%  undecided {100 * (~s & ~weak & ~falls).mean():5.1f}% | median gain "
                  + ", ".join(f"{k} {100 * np.median(v):+.1f}%" for k, v in g.items())
                  + f" | interval above 0: G0 {100 * (low0 > 0).mean():.1f}%, G1 {100 * (low1 > 0).mean():.1f}%, G2 {100 * (low > 0).mean():.1f}%")
    return stands


def repaired_stands(tables, m, make, worlds, rng, matchings=199):
    """"Stands" under the proposed repair of notes.md, per world."""
    y = {n: make(tables[n], m, worlds, rng) for n in ("development", "test")}
    stands, g0 = np.ones(worlds, bool), None
    for centre in ((None, "velocity") if m == "course" else (None,)):
        sides = [again.Side(tables[n], m, centre=centre) for n in ("development", "test")]
        values = [y[n][s.rows] for n, s in zip(("development", "test"), sides)]
        r = again.steps(*sides, *values)
        g = {s: again.gain(r[s]["error"], r[s]["square"]) for s in ("G0", "G2")}
        g0 = g["G0"] if g0 is None else g0
        low, _ = again.interval(r["G2"]["error"], r["G2"]["square"], sides[1].t["week"][sides[1].scored])
        p, _, _ = again.wrong_day_p(*sides, *values, again.stand_ins(*sides), r["a"], matchings)
        stands &= again.is_standing(g["G0"], g["G2"], low) & (p < 0.05)
    return stands, np.median(g0)


def repair(worlds):
    """The proposed repair, put through the same worlds. Real values are not used."""
    tables = {n: again.load(n) for n in again.SUMS}
    print(f"Proposed repair (notes.md), {worlds} worlds each: G2 must also beat partners from wrong days (p < .05, 199 matchings a world);"
          "\ncourse must stand both with its zero kept and with each deployment's steady velocity removed")
    fixed = lambda *a: offsets(*a, fixed=True)
    of_size = lambda share: lambda *a: finding(*a, share=share)
    worlds_of = [("Rival A", offsets, 5, True), ("Rival A, same size", fixed, 5, True), ("Rival B", clock, 5, True)]
    worlds_of += [(f"Finding, {100 * s:.0f}% of the variance", of_size(s), 80, False) for s in (.35, .45, .55)]
    for k, (name, make, limit, at_most) in enumerate(worlds_of):
        for i, m in enumerate(("course", "depth", "pace")):
            stands, g0 = repaired_stands(tables, m, make, worlds, np.random.default_rng([20261225, k, i]))
            share = 100 * stands.mean()
            print(f"  {'PASS' if (share <= limit if at_most else share >= limit) else 'FAIL'}  {name}, {m}: stands {share:.1f}% "
                  f"(required {'at most' if at_most else 'at least'} {limit}%), median G0 {100 * g0:+.1f}%", flush=True)
    print("\nWhy \"G2's interval includes 0 in 95% of wrong-day matchings\" cannot be met: values that are pure noise, aligned partners")
    for m in ("course", "depth", "pace"):
        rng = np.random.default_rng([20261225, 99])
        y = [finish(tables[n], m, np.zeros((len(tables[n]["hour"]), worlds)), 0, rng) for n in ("development", "test")]
        sides = [again.Side(tables[n], m) for n in ("development", "test")]
        r = again.steps(*sides, *(v[s.rows] for v, s in zip(y, sides)))
        low, high = again.interval(r["G2"]["error"], r["G2"]["square"], sides[1].t["week"][sides[1].scored])
        print(f"  {m}: includes 0 in {100 * ((low <= 0) & (high >= 0)).mean():.1f}%, wholly above {100 * (low > 0).mean():.1f}%, wholly below {100 * (high < 0).mean():.1f}%")


def main(worlds, far):
    tables = {n: again.load(n) for n in again.SUMS}
    print(f"Planted gate, {worlds} worlds each, {again.DRAWS} bootstrap draws of site x ISO week; "
          "\"stands\": G2's interval above 0 and G2 >= half of G0")
    results = []

    def judge(name, stands, limit, at_most):
        for m in again.MEASURES:
            share = 100 * stands[m, False].mean()
            ok = share <= limit if at_most else share >= limit
            results.append(ok or m == "vertical_speed")
            print(f"  {'PASS' if ok else 'FAIL'}  {name}, {m}: {share:.1f}% (required {'at most' if at_most else 'at least'} {limit}%)"
                  + (" (no vote)" if m == "vertical_speed" else ""))
        three = sum(stands[m, False].astype(int) for m in ("course", "depth", "pace"))
        print(f"        two or more of course, depth, pace stand together: {100 * (three >= 2).mean():.1f}%")

    worlds_of = [("Rival A, deployment offsets, sizes drawn from a normal", offsets, 5, True),
                 ("Rival A again, every offset the same size", lambda *a: offsets(*a, fixed=True), 5, True),
                 ("Rival B, 24 h wave, one phase per deployment", clock, 5, True),
                 ("Finding, memory of 2 h, 35% of the variance", finding, 80, False)]
    for k, (name, make, limit, at_most) in enumerate(worlds_of):
        print(f"\n{name}")
        judge(name.split(",")[0], planted(tables, make, worlds, np.random.default_rng([20261224, k]), far), limit, at_most)
        sys.stdout.flush()

    print("\nReal values, partners from a wrong day (3 or more days away, same time of day)")
    for k, m in enumerate(again.MEASURES):
        print(f"  {m}")
        g0, g2, low, high = wrong_partners(tables, m, worlds, np.random.default_rng([20261224, 9, k]))
        holds = 100 * ((low <= 0) & (high >= 0)).mean()
        results.append(holds >= 95 or m == "vertical_speed")
        print(f"    median gain G0 {100 * np.median(g0):+.1f}%, G2 {100 * np.median(g2):+.1f}% (2.5% to 97.5% of matchings "
              f"{100 * np.quantile(g2, .025):+.1f} to {100 * np.quantile(g2, .975):+.1f})")
        print(f"  {'PASS' if holds >= 95 else 'FAIL'}  wrong day, {m}: G2's interval includes 0 in {holds:.1f}% (required at least 95%); "
              f"\"stands\" {100 * again.is_standing(g0, g2, low).mean():.1f}%, wholly above 0 {100 * (low > 0).mean():.1f}%, wholly below 0 {100 * (high < 0).mean():.1f}%" + (" (no vote)" if m == "vertical_speed" else ""))
    print("\nGATE PASSED" if all(results) else "\nGATE FAILED")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--worlds", type=int, default=2000)
    p.add_argument("--no-far", action="store_true")
    p.add_argument("--repair", action="store_true", help="the proposed repair instead of the frozen gate")
    o = p.parse_args()
    repair(o.worlds) if o.repair else main(o.worlds, not o.no_far)
