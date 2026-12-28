"""Runs made after the first run of state.py, on 28 December 2026. None is in the plan. T-4582

    python3 -I experiments/onset-shared-state/extra.py            both parts, two minutes on twelve cores
    python3 -I experiments/onset-shared-state/extra.py day        one of them: day, quarter
    python3 -I experiments/onset-shared-state/extra.py --jobs 4   processes to use (default: all cores)

day       Is the world `day` many worlds or one? The parts of one day by their size, the scores that the pairing by day
          gives on average, and the same for 2,000 dealings of the same recordings into parts of the same sizes.
          Asked by the second count.
quarter   The window `quarter` fitted to the excess of the quarter before, where the plan fitted every window to the
          excess of the minute before. Asked by the second count.

Standard library only. Reads the tables of T-2038 in experiments/slow-listeners, unchanged."""
import collections
import math
import os
import random
import statistics
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import state
from state import ob


# ------------------------------------------------------------------ day
def on_average(recs, parts):
    """The scores of A, E and E2 when every recording gets the bouts of each other recording of its part with the same chance"""
    a = an = e = en = e2 = e2n = 0.0
    for part in parts:
        for x in part:
            t = recs[x].table
            if t is None or len(part) < 2:
                continue
            w = 1 / (len(part) - 1)
            for y in part:
                if y != x:
                    m = ob.marks(recs[y], recs[x].seconds)
                    a += w * sum(t.change[i] for i in m.at)
                    an += w * t.cases * len(m.at)
                    e += w * sum(t.ways[i] for i in m.late)
                    en += w * t.cases * len(m.late)
                    e2 += w * sum(t.ways2[i] for i in m.late)
                    e2n += w * sum(t.enough[i] for i in m.late)
    return a / an / ob.MINUTE, e / en / ob.MINUTE, e2 / e2n / ob.MINUTE, an, en


def day():
    for records in ob.RECORDS:
        recs = ob.records_of(records)
        parts = ob.groups(recs, "day")
        sizes = collections.Counter(map(len, parts))
        print(f"\n{records} set: {len(recs)} recordings with a bout in {len(parts)} parts of one day. By size: "
              + ", ".join(f"{sizes[k]} of {k}" for k in sorted(sizes)))
        print(f"  recordings alone in their part, which lose their bouts: {sizes[1]}. In a part of two, which has one arrangement: {2 * sizes[2]}")
        whole = on_average(recs, ob.groups(recs))
        real = on_average(recs, parts)
        print(f"  on average over whole groups, the reference: A {whole[0]:+.4f}, E {whole[1]:+.4f}, E2 {whole[2]:+.4f}, cases of A {whole[3]:.0f}, of E {whole[4]:.0f}")
        print(f"  on average over the parts of one day:         A {real[0]:+.4f}, E {real[1]:+.4f}, E2 {real[2]:+.4f}, cases of A {real[3]:.0f}, of E {real[4]:.0f}")
        # the recordings that have a partner of their day, dealt anew into parts of the same sizes inside each group
        group = {n: k for k, g in enumerate(ob.groups(recs)) for n in g}
        members, shape = collections.defaultdict(list), collections.defaultdict(list)
        for part in parts:
            if len(part) >= 2:
                members[group[part[0]]] += part
                shape[group[part[0]]].append(len(part))
        rng, dealt = random.Random(1), []
        for _ in range(2000):
            new = []
            for g in sorted(members):
                names = members[g][:]
                rng.shuffle(names)
                at = 0
                for size in shape[g]:
                    new.append(names[at:at + size])
                    at += size
            dealt.append(on_average(recs, new))
        for k, name in enumerate(("A", "E", "E2")):
            v = sorted(d[k] for d in dealt)
            print(f"  {name:2s} by day {real[k]:+.4f}. 2,000 dealings of the same recordings into parts of the same sizes: mean {statistics.mean(v):+.4f}, "
                  f"standard deviation {statistics.pstdev(v):.4f}, middle 95% {v[49]:+.4f} to {v[1949]:+.4f}. "
                  f"At or below the pairing by day: {sum(x <= real[k] for x in v)}, at or above: {sum(x >= real[k] for x in v)}")


# ------------------------------------------------------------------ quarter
def fitted_quarter(study, target):
    """The strength at which the window `quarter` gives this excess of the quarter before on the tables as they are"""
    per = []
    for u in study.units:
        if u.marks.at:
            t, steps = u.table, u.table.onsets()
            per.append((len(u.marks.at), [t.state("quarter", i) for i in steps], [t.busy(i, 3) for i in steps], state.usual_of(u, 3), t.cases))
    cases = sum(m * n for m, _, _, _, n in per)

    def excess(beta):
        total = 0.0
        for m, z, x, c, _ in per:
            w = [math.exp(beta * v) for v in z]
            total += m * (sum(a * b for a, b in zip(w, x)) / sum(w) - c)
        return total / (3 * cases)

    low, high = -8.0, 8.0
    if not excess(low) <= target <= excess(high):
        return None
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if excess(mid) < target else (low, mid)
    return (low + high) / 2


def quarter(jobs):
    study = state.own("test")
    measured = state.ranged(state.excess_rows(study, 3))
    fits = [fitted_quarter(study, v) for v in measured[:3]]
    print(f"\ntest set: excess of the quarter before {100 * measured[0]:+.2f} points ({100 * measured[1]:+.2f} to {100 * measured[2]:+.2f}). "
          "Strength of `quarter` fitted to it, to the low end and to the high end: " + ", ".join(f"{b:+.3f}" for b in fits))
    with Pool(jobs) as pool:
        run = lambda beta: pool.map(state.one, [("test", ("quarter", beta), s) for s in range(2000)], chunksize=10)
        even = run(0.0)
        state.block("Every beginning at a second drawn evenly: test set", even, None)
        for what, beta in zip(("at the measured excess of the quarter", "at the low end of its range", "at the high end of its range"), fits):
            state.block(f"State of the quarter, fitted {what}, strength {beta:+.3f}: test set", run(beta), even)


if __name__ == "__main__":
    asked = [a for a in sys.argv[1:] if not a.startswith("--") and not a.isdigit()]
    jobs = int(sys.argv[sys.argv.index("--jobs") + 1]) if "--jobs" in sys.argv else os.cpu_count()
    if not asked or "day" in asked:
        day()
    if not asked or "quarter" in asked:
        quarter(jobs)
