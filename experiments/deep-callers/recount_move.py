#!/usr/bin/env python3
"""The second program for "are deep callers on the move?", written from the text of plan.md and not from move.py.

It takes what recount_second.py found when it read every call again (whole-recount.csv), the words of the look (whole-looks.csv) and
the hunting whales of control.csv, and makes encounters, lots, votes and chances itself.

    python3 recount_move.py
"""
import csv, datetime, hashlib, math, pathlib, random
from collections import defaultdict

HERE = pathlib.Path(__file__).resolve().parent
table = lambda name: list(csv.DictReader(open(HERE / name)))


def when(call):
    stamp, second = call.split("@"); return datetime.datetime.strptime(stamp + "+0000", "%Y%m%d_%H%M%S%z").timestamp() + float(second)


def binomial_limit(k, n):
    """Upper 97.5% limit of a share by halving."""
    if k == n: return 1.
    a, b = k / n, 1.
    for _ in range(60):
        m = (a + b) / 2; tail = sum(math.comb(n, i) * m ** i * (1 - m) ** (n - i) for i in range(k + 1)); a, b = (m, b) if tail > .025 else (a, m)
    return b


def main():
    place = {r["deployment"]: r["place"] for r in table("deployments.csv")}; eye = {r["call"]: r["eye"] for r in table("whole-looks.csv") if r["eye"]}; calls = defaultdict(list)
    for r in table("whole-recount.csv"): calls[r["deployment"]].append((when(r["call"]), r))
    ballots, encounter = defaultdict(list), 0
    for d in sorted(calls):
        last = None
        for t, r in sorted(calls[d], key=lambda x: x[0]):
            if last is None or t - last >= 21600: encounter += 1
            last = t
            if r["readable"] == "True" and r["ms"] and float(r["ms"]) >= 100 and r["way"] in ("up", "down", "level"): ballots[encounter].append(r)
    votes, unseen = [], 0
    for e, C in ballots.items():
        for r in sorted(C, key=lambda r: hashlib.sha256(r["call"].encode()).hexdigest())[:5]:
            if r["call"] not in eye: unseen += 1; continue
            if eye[r["call"]] == "call": votes.append(r); break
    k, n = sum(r["way"] != "level" for r in votes), len(votes); print(f"{sum(map(len, ballots.values()))} deep callers with a known way in {len(ballots)} encounters, {unseen} passed over because the first program did not choose them for a look; {n} votes: {k} on the move, {sum(r['way'] == 'up' for r in votes)} up, {sum(r['way'] == 'down' for r in votes)} down")
    if not n: return
    days = defaultdict(list)
    for h in table("control.csv"):
        if h["way"] in ("up", "down", "level"): days[h["deployment"], h["stretch"][:8]].append((math.log(float(h["own_ms"])), h["way"] != "level", place[h["deployment"]]))
    W = [h for D in days.values() for h in D]; fit = []
    for r in votes:
        x, p = math.log(float(r["ms"])), place[r["deployment"]]; near = [h for h in W if abs(h[0] - x) < math.log(1.2)]; same = [h for h in near if h[2] == p]; fit.append((x, p if len(same) >= 30 else None))
    names, rng, as_many, tries = list(days), random.Random(2), 0, 4000; mean = 0.
    sums = [[(sum(h[1] for h in D), len(D)) for D in ([h for h in days[d] if abs(h[0] - x) < math.log(1.2) and p in (None, h[2])] for d in names)] for x, p in fit]
    for _ in range(tries):
        drawn = [rng.randrange(len(names)) for _ in names]; share = [sum(s[i][0] for i in drawn) / max(1, sum(s[i][1] for i in drawn)) for s in sums]; mean += sum(share) / tries; ways = [1.]
        for s in share: ways = [(ways[i] * (1 - s) if i < len(ways) else 0) + (ways[i - 1] * s if i else 0) for i in range(len(ways) + 1)]        # chance of 0, 1, 2 ... on the move
        as_many += sum(ways[k:]) / tries
    high = binomial_limit(k, n); print(f"{mean:.1f} of {n} would be on the move if they did as hunting whales; p = {as_many:.2g}; at most {high:.0%} of deep callers are on the move\n" + ("ON THE MOVE HERE TOO" if n >= 8 and as_many <= .05 and 3 * k >= 2 * n else "NOT SO HERE" if n >= 8 and high < 2 / 3 else "UNDECIDED"))


if __name__ == "__main__": main()
