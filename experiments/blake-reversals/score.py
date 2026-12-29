"""Matched bearing reversals on the published T-4258 windows. See plan.md."""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from datetime import date
from fractions import Fraction as F
from math import comb
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[1]
BLAKE = {"BLE2018-384", "BLE2019-705"}


def read(name, digest):
    path = ROOT / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Unexpected file: {name}")
    with path.open(newline="") as source:
        return list(csv.DictReader(source))


def inputs():
    days = read("whale-minutes/days.csv",
                "9a61e5c85bd87e064be5030c5e51b713e939624bb27d5ac643f7237a7854d308")
    rows = read("turn-to-hunter/minutes.csv",
                "4aace657af55a490e94b0aa9767f7eb5203352ba5b83f72771f0da766f43cad3")
    sperm = {(r["recorder"], r["day"]) for r in days if r["kind"] == "sperm"}
    dates, prior, after = set(), {}, {}
    excluded = Counter()
    for i, r in enumerate(rows, 1):
        rec, day = r["recorder"], r["recording"][:8]
        if rec not in BLAKE:
            excluded["other site"] += 1
            continue
        dates.add(day)
        if (rec, day) not in sperm:
            excluded["day screen"] += 1
            continue
        x, y = F(r["before"]), F(r["after"])
        if not x:
            excluded["zero prior"] += 1
            continue
        # Pass only the data needed for matching to the selector.
        run = r["buzz"] or (rec, r["recording"], r["second"], r["a"])
        prior[i] = dict(rec=rec, day=day, file=r["recording"], t=F(r["second"]),
                        x=x, kind=r["kind"], cue=r["what"], firm=r["both_say_buzz"],
                        first=r["first_heard"], run=run)
        after[i] = y
    print(f"{len(rows)} input, exclusions {dict(excluded)},",
          dict(Counter(r["cue"] for r in prior.values())))
    return prior, after, sorted(dates)


def match(prior, variant):
    """Nearest previous slope in the same cell, keeping every tie."""
    cells = defaultdict(list)
    targets = {}
    for i, r in prior.items():
        if variant == "no hum" and r["rec"] == "BLE2018-384" and r["file"][11:13] == "46":
            continue
        if variant == "strict" and abs(r["x"]) < 1:
            continue
        key = (r["rec"], r["day"], r["kind"], r["x"] > 0)
        if r["cue"] == "calm":
            cells[key].append(i)
        elif r["cue"] == ("silent" if variant == "silent" else "buzz"):
            if variant in ("first", "firm") and r[variant] != "yes":
                continue
            if variant in ("toward", "away") and (r["x"] > 0) != (variant == "toward"):
                continue
            targets[i] = key
    pairs = {}
    for i, key in targets.items():
        a = prior[i]
        distances = {}
        for j in cells[key]:
            b = prior[j]
            if variant == "same file" and (a["file"] != b["file"] or abs(a["t"] - b["t"]) < 190):
                continue
            distances[j] = abs(a["x"] - b["x"])
        nearest = min(distances.values(), default=1)
        if nearest <= F(1, 2):
            pairs[i] = [j for j, gap in distances.items() if gap == nearest]
    return pairs, len(targets) - len(pairs)


def blocks(dates, gap):
    result = {}
    for d in dates:
        if not result or (date.fromisoformat(d) - date.fromisoformat(previous)).days > gap:
            start = d
        result[d] = start
        previous = d
    return result


def average(values, key):
    groups = defaultdict(list)
    for i, pair in values.items():
        groups[key(i)].append(pair)
    return {k: tuple(map(mean, zip(*group))) for k, group in groups.items()}


def report(pair):
    x, y = pair
    return f"{float(100*x):6.2f} {float(100*y):6.2f} {float(100*(x-y)):+7.2f}"


def tail(n, k):
    return F(sum(comb(n, i) for i in range(k, n+1)), 2**n)


def detail(prior, pairs, hits, day_scores, block_scores, block, show_rows):
    control = {j for js in pairs.values() for j in js}
    cues = [r for r in prior.values() if r["cue"] == "buzz"]
    print("Available rapid runs, files, dates:", *(len({r[k] for r in cues})
                                                for k in ("run", "file", "day")))
    reuse = Counter(j for js in pairs.values() for j in js)
    gap = mean(abs(prior[i]["x"] - prior[js[0]]["x"]) for i, js in pairs.items())
    print(f"Matched files {len({prior[i]['file'] for i in pairs})},",
          f"mean absolute prior difference {float(gap):.4f} degrees/min,",
          f"{reuse.total()} links, maximum uses per control {max(reuse.values())}")
    print(f"Primary: {sum(hits[i] for i in pairs)} reversals,",
          f"{len(pairs)} matched, {sum(len(js)>1 for js in pairs.values())} ties,",
          f"{sum(hits[j] for j in control)}/{len(control)} distinct calm rows reversed.")
    signature = hashlib.sha256()
    examples = {}
    for i, js in pairs.items():
        line = f"{i}:{hits[i]}|" + ",".join(f"{j}:{hits[j]}" for j in js)
        signature.update((line + "\n").encode())
        examples.setdefault(hits[i], line)
        if show_rows:
            print(line)
    print("Match SHA-256", signature.hexdigest())
    print("Examples (data row:reversal|controls)", *examples.values())
    print("UTC day   block     matched hits  cue % calm % diff pp")
    for day, pair in sorted(day_scores.items()):
        ids = [i for i in pairs if prior[i]["day"] == day]
        print(day, block[day], f"{len(ids):7} {sum(hits[i] for i in ids):4}", report(pair))
    print("Block     cue % calm % diff pp")
    for d, pair in sorted(block_scores.items()):
        print(d, report(pair))
    delta = sorted(a-b for a, b in block_scores.values())
    n = len(delta)
    bounds = [k for k in range(1, n//2+1) if 2*tail(n, n+1-k) <= F(1, 20)]
    if bounds:
        k = max(bounds)
        print(f"Median {float(100*median(delta)):+.2f} pp, interval ranks {k}, {n+1-k}:",
              f"{float(100*delta[k-1]):+.2f} to {float(100*delta[-k]):+.2f} pp")
    robust = False
    if n >= 2:
        omit = [(sum(delta) - x) / (n-1) for x in delta]
        robust = min(omit) > 0
        print(f"Mean dropping each block: {float(100*min(omit)):+.2f} to {float(100*max(omit)):+.2f} pp")
    wins = sum(x > F(1, 10) for x in delta)
    print(f"Strictly over +10 pp: {wins}/{n}, upper tail {float(tail(n,wins)):.6f}")
    return n, tail(n, wins), robust


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", action="store_true", help="print each primary match")
    args = parser.parse_args()
    prior, after, dates = inputs()
    results = {}
    n = 0
    for v in ("primary", "toward", "away", "strict", "first", "firm", "no hum",
              "week", "same file", "silent"):
        pairs, skipped = match(prior, v)
        if not pairs:
            print(v, "no support,", skipped, "unmatched")
            continue
        hits = {i: int(prior[i]["x"] * y < 0 and (v != "strict" or abs(y) >= 1))
                for i, y in after.items()}
        obs = {i: (F(hits[i]), mean(F(hits[j]) for j in js)) for i, js in pairs.items()}
        runs = average(obs, lambda i: (prior[i]["day"], prior[i]["run"]))
        days = average(runs, lambda k: k[0])
        block = blocks(dates, 7 if v == "week" else 1)
        scored = average(days, block.get)
        if v == "primary":
            n, p, robust = detail(prior, pairs, hits, days, scored, block, args.rows)
            print("setting   matched missed runs dates blocks   cue % calm % diff pp")
        pair = average(scored, lambda _: 0)[0]
        results[v] = pair[0] - pair[1]
        print(f"{v:10} {len(pairs):6} {skipped:6} {len(runs):4} {len(days):5} {len(scored):6}  ",
              report(pair))
    if not {"primary", "toward", "away"} <= results.keys() or n < 12:
        print("Inconclusive")
    elif p <= F(1, 20) and robust and results["toward"] > 0 and results["away"] > 0:
        print("Consistent excess in this table")
    else:
        print("Consistency prediction failed")


if __name__ == "__main__":
    main()
