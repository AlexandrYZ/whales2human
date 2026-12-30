"""T-5134, counted after the first run, from the kept outputs. Nothing here was in the plan, and no study is made.

    python3 -I experiments/onset-level/extra.py            all parts, a minute on eight cores
    python3 -I experiments/onset-level/extra.py pooled     one of them: pooled, agree, seeds, other, small

pooled    For H and H2 and each way: the fresh studies found with nothing there in the eight worlds together, of 32,000,
          and the same with the old 2,000 a world added, of 48,000. The worlds share their seeds, so this is no test.
agree     The two programs side by side, from output.txt and recount.txt as they are kept: with the seeds of the plan,
          every count of studies found in both outputs.
seeds     The level with the seeds of the second program beside those of the plan, from the kept outputs: the fresh
          studies of each, and all four sets of a world together (4,000 + 2,000 of each program, 12,000), with the
          99% Wilson limits of the plan's rule.
other     The reading of the tables as they are by the ways that the rule did not choose. This part makes no study.
small     The worlds R and U made of the tables of 2023, which have 25 weeks with a beginning where the test set has
          54: the level, and the two silences. The second program ran this first, beside the plan and after its
          reading. Here it is run by the first program with the same seeds, and set beside its counts.
"""
import math
import random
import re
import sys
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORLDS = ("R", "U", "M-", "M+", "Q-", "Q+", "M-1", "M+1")
KEYS, WAYS = ("H", "H2"), ("P", "C", "J", "F")
LABELS = ("silence at 10%", "silence at 5%", "exchange at 30%")


def first(lines):
    """output.txt: {(kind, comparison, way, world): studies found}, kind one of 'fresh', 'old' and the three responses"""
    cells, kind, at = {}, None, None
    for line in lines:
        m = re.match(r"(silence at 10%|silence at 5%|exchange at 30%): studies found", line)
        if line.startswith("Nothing there, fresh"):
            kind = "fresh"
        elif m:
            kind = m.group(1)
        elif line.startswith(("Too generous in", "How the ways agree", "The chosen way")):
            kind = None
        m = re.match(r"(H2?), ([PCJF]):", line)
        if m:
            at = m.groups()
            continue
        m = re.match(r"  (R|U|M-|M\+|Q-|Q\+|M-1|M\+1)\s+(\d+)\s", line)
        if m and kind and at:
            cells[(kind,) + at + (m.group(1),)] = int(m.group(2))
            old = re.search(r"old seeds:\s+(\d+) of", line)
            if old:
                cells[("old",) + at + (m.group(1),)] = int(old.group(1))
    return cells


def pooled():
    cells = first((HERE / "output.txt").read_text().splitlines())
    print("\npooled. Studies found with nothing there in the eight worlds together.")
    print(f"{'':8s}{'fresh, of 32,000':>22s}{'fresh and old, of 48,000':>30s}")
    for key in KEYS:
        for way in WAYS:
            fresh = sum(cells["fresh", key, way, w] for w in WORLDS)
            both = fresh + sum(cells["old", key, way, w] for w in WORLDS)
            print(f"{key:4s}{way:4s}{fresh:12d}{100 * fresh / 32000:9.2f}%{both:18d}{100 * both / 48000:11.2f}%")


def second(lines):
    """One run of recount.txt: {(kind, comparison, way, world): (found, of)}"""
    cells, at = {}, None
    names = {"nothing there, fresh": "fresh", "nothing there, old": "old", "nothing there, a second set of seeds": "fresh 2"}
    for line in lines:
        m = re.match(r"== ([\w+-]+), ([\w ,%]+?): \d+ studies", line)
        if m:
            at = (names.get(m.group(2), m.group(2)), m.group(1))
        elif line.startswith("== "):
            at = None
        elif at:
            m = re.match(r"   (H2?)\s+([PCJF])\s+found\s+(\d+)/(\d+)", line)
            if m:
                cells[at[0], m.group(1), m.group(2), at[1]] = (int(m.group(3)), int(m.group(4)))
    return cells


def runs():
    theirs = (HERE / "recount.txt").read_text().splitlines()
    cut = [k for k, line in enumerate(theirs) if line.startswith("$ ")] + [len(theirs)]
    return [second(theirs[a:b]) for a, b in zip(cut, cut[1:])]


def agree():
    mine = first((HERE / "output.txt").read_text().splitlines())
    plan = runs()[0]
    both = sorted(set(mine) & set(plan), key=str)
    other = [k for k in both if mine[k] != plan[k][0]]
    print("\nagree. The first program (output.txt) and the second (recount.txt), as they are kept, with the seeds of the plan.")
    print(f"  Counts of studies found in both outputs: {len(both)}, of them fresh {sum(k[0] == 'fresh' for k in both)}, old {sum(k[0] == 'old' for k in both)}, "
          f"with a response {sum(k[0] in LABELS for k in both)}. Only here: {len(set(mine) - set(plan))}. Only there: {len(set(plan) - set(mine))}. Not the same: {len(other)}.")
    for k in other[:20]:
        print(f"    {k}: here {mine[k]}, second program {plan[k][0]}")


def wilson(k, n, z=2.5758293035489):
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return mid - half, mid + half


def seeds():
    plan, own = runs()[:2]
    print("\nseeds. Studies found with nothing there: fresh with the seeds of the plan, fresh with those of the second program (3,000,000 onward), each of 4,000,")
    print("then the four sets of a world together, of 12,000 (the old 2,000 of each program added), in per cent with 99% Wilson limits. * the lower limit is above 5%.")
    for key in KEYS:
        for way in WAYS:
            print(f"\n{key}, {way}")
            for w in WORLDS:
                a, b = plan["fresh", key, way, w][0], own["fresh", key, way, w][0]
                k = a + b + plan["old", key, way, w][0] + own["old", key, way, w][0]
                low, high = wilson(k, 12000)
                print(f"  {w:5s}{a:5d}{b:5d}{'  generous' if wilson(b, 4000)[0] > 0.05 else '          '}{k:7d}  {100 * k / 12000:5.2f}% ({100 * low:4.2f} to {100 * high:4.2f}){' *' if low > 0.05 else ''}")
    print("\nToo generous with the seeds of the second program, by the rule of the plan (236 or more of 4,000):")
    for key in KEYS:
        for way in WAYS:
            bad = [w for w in WORLDS if own["fresh", key, way, w][0] >= 236]
            print(f"  {key:3s} {way}: {len(bad)}  {', '.join(bad) or 'none'}")
    print("The silence at 5% in U, studies found of 5,000 with the seeds of the second program (800,000 onward): "
          + "; ".join(f"{key} " + ", ".join(f"{way} {own['silence at 5%', key, way, 'U'][0]}" for way in ("J", "F", "C")) for key in KEYS))


def bench():
    sys.path.insert(0, str(HERE))
    import level
    return level


def other():
    level = bench()
    ob, lean, state = level.ob, level.lean, level.state
    print("\nother. The tables as they are, every bout in its own recording: the score and the p by each way. The rule chose J; found is at the way's own cut-off.")
    for records in ob.RECORDS:
        study = state.own(records)
        got = lean.forecast(study)
        one_, two, cases = got["weeks H"]
        for key, num in (("H2", two), ("H", one_)):
            p = level.ways(num, cases, got[key])
            print(f"  {records:12s} {key:3s} {100 * got['score ' + key]:+.2f} points   " + "   ".join(f"{way} p = {p[way]:.3f}{' found' if level.is_found(p[way], way) else ''}" for way in WAYS))
    print("  The same reading as the program prints it, with F in the place of J, whole and by the length of the recording:")
    print("\n".join("  " + line for line in level.reading("F")[0]))


def small_one(job):
    level = bench()
    ob, lean = level.ob, level.lean
    where, share, seed = job
    rng = random.Random(seed)
    study = ob.make_study(ob.records_of("development"), rng, "redrawn", state=where)
    if share:
        ob.plant(study, "silence", rng, share)
    got = lean.forecast(study)
    one_, two, cases = got["weeks H"]
    out = []
    for key, num in (("H", one_), ("H2", two)):
        p = level.ways(num, cases, got[key])
        out.append((p["P"], p["J"], p["F"], got["score " + key]))
    return tuple(out), len(cases)


def small(jobs):
    level = bench()
    theirs = runs()[2]
    print("\nsmall. R and U made of the tables of 2023. Studies found here, and in brackets by the second program with the same seeds.")
    sets = (("fresh", None, range(4000000, 4004000)), ("fresh 2", None, range(4010000, 4014000)),
            ("silence at 5%", 0.05, range(4100000, 4105000)), ("silence at 10%", 0.10, range(4100000, 4105000)))
    same = total = 0
    with Pool(jobs) as pool:
        for kind, share, seeds_ in sets:
            for w, where in (("R", None), ("U", ("minute", 0.0))):
                got = pool.map(small_one, [(where, share, s) for s in seeds_], chunksize=20)
                res, weeks = [g[0] for g in got], sum(g[1] for g in got) / len(got)
                line = f"  {w} {kind:15s} of {len(res)}, {weeks:.1f} weeks with a beginning on average:"
                for key in KEYS:
                    for way in WAYS:
                        k = sum(level.found(res, key, way))
                        t = theirs.get((kind, key, way, w), (None, None))[0]
                        total += 1
                        same += k == t
                        mark = " generous" if share is None and wilson(k, len(res))[0] > 0.05 else ""
                        line += f"  {key} {way} {k} ({t}){mark}"
                print(line)
    print(f"  The same count in both programs: {same} of {total}.")
    plan = runs()[0]
    print("  The silence at 5% in U made of the test set, for the same ways, from the first run of the second program: "
          + ", ".join(f"H2 {way} {plan['silence at 5%', 'H2', way, 'U'][0]}" for way in WAYS))


def main(argv):
    jobs = 8
    if "--jobs" in argv:
        k = argv.index("--jobs")
        jobs, argv = int(argv[k + 1]), argv[:k] + argv[k + 2:]
    names = ("pooled", "agree", "seeds", "other", "small")
    parts = argv or list(names)
    if any(part not in names for part in parts):
        sys.exit("a part is one of " + ", ".join(names))
    print("$ python3 -I experiments/onset-level/extra.py" + "".join(" " + part for part in argv))
    if "pooled" in parts:
        pooled()
    if "agree" in parts:
        agree()
    if "seeds" in parts:
        seeds()
    if "other" in parts:
        other()
    if "small" in parts:
        small(jobs)


if __name__ == "__main__":
    main(sys.argv[1:])
