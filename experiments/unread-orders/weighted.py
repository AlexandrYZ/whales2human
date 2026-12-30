"""When do the weights of missing outcomes stop being enough?

30 December 2026. T-5044, @eugeneasib with OpenAI Codex. Synthetic audit.
Commit this specification before scoring. Preserve it when adding the code.
Parent https://github.com/DenisSergeevitch/whales2human/pull/5044
at 1678ec180ffa06965bbcb9f21fba2d82663ea6eb uses a shared error limit
but has complete follow-up, another rhythm and a window after the last click.
Reuse the fictional comparison and already seen A/B results from
https://github.com/DenisSergeevitch/whales2human/pull/5115
at 06e55fdbd9c2c385ac724edc90cb12d5bc70ab8e by @eugeneasib with Codex,
experiments/one-outcome-rhythm/weighted-gaps.md and weighted-gaps-plan.md.
The known-sign minima at weight 3/4 are +6.25 and -6.25 points. This is
exploratory. No new encounters, external data, training, split or field test.

Two independent fictional groups H and L each have four pairs of distinct
encounters in order quiet/level, quiet/down, active/level and active/down.
The second term is prior motion. Caller and recipient are distinct and known.
The recipient is at the surface with no dive in progress. At first arrival
the sender's assigned gaps are 100,200,300,400 ms (+) or reversed (-).
Score a new dive start in (0,10] seconds from FIRST arrival, including starts
during the train. This is a retrospective contrast. No live prediction.
Retain all 16 encounters. Each pair truly contains one of each sign.
Withhold if this balance, clocks, group membership, weights or pairing are
unverified. Do not equate an absent pair with a missing binary outcome.

In each pair list reported movements in nominal (+,-) slot order. Use 0,1
or ? (unknown). For the baseline grid vary H1+,H1-,L1+,L1- over {0,1,?}^4.
H2,H3,H4,L4 are (0,0). L2,L3 are (1,0). A uses (?,0,0,?) and B (0,?,?,0).
Add X and Y. Both have H1=L1=(?,0), H4=(0,0), L2=L3=L4=(1,0).
In X take H2=(1,0), H3=(0,1). In Y take H2=(1,1), H3=(0,0).
Compare the nominal weighted known contribution C (missing set to zero),
missing weights M+ and M- by sign and counts of 0,1,? by group and sign.
We suspect these summaries can agree while the concentration of opposite
outcomes within pairs changes which sign errors are most damaging.

Use h = 1/2, 2/3, 3/4, 4/5, 9/10 for H and 1-h for L, fixed in advance.
Within a group give each pair 1/4. Compute the weighted mean of true
plus minus true minus outcomes. Each missing movement can be filled freely.
Each wrong known movement costs one. Keep movements attached to encounters.
True signs either agree with the slots or reverse together. A reversal costs
one per reported sign contradicted. Missing signs are free. Slot names alone
provide no evidence. Check budgets b=0..4, including two full pair reversals,
with at most b errors TOTAL in both groups, allowing arbitrary dependence.
A wrong order and wrong movement on the same encounter cost separately.

Modes in every pair:
fixed  trusted signs, fallible movements
two    both opposite signs reported, fallible movements
one    only the nominal + sign reported, fallible movements
blind  neither sign reported, fallible movements
order  only nominal + reported, known movements trusted
loose  same as one but allow b separately in EACH group as a deliberately
       overgenerous comparison.

Report attainable extrema, no sampling inference. Also bound the weighted
mean causal difference over both members per pair by consistency alone,
letting every unobserved binary potential outcome vary independently.
A shared cause remains possible. Require zero to be feasible for causation.
Primary challenge: compare X and Y at h=2/3, b=1 in one. If summaries differ
or both lower endpoints give the same strict sign decision (>0), the proposed
counterexample fails. Also check >1/20 (illustrative, one in twenty).
Keep ties as failures. Tabulate A/B and X/Y sensitivities including b=0,
the cost of doubling the allowance and the first failures of both decisions.
Test whether two always agrees with fixed. Report any mismatch.

Check the full grid against an independent implementation, the known-sign
formula [C-M-, C+M+] at zero errors with at least one reported sign per pair,
outcome complementation, monotonicity and a wholly missing control [-1,1].
Stop on unexplained differences. No discovery, translation or absence claim.
Repeat from the repository root with Python 3.11+ and standard library:
python3 -IB experiments/unread-orders/weighted.py
python3 -IB experiments/unread-orders/weighted.py --json
"""

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
import json
import sys

if not __debug__:
    raise RuntimeError("Run without -O")

WEIGHTS = (F(1, 2), F(2, 3), F(3, 4), F(4, 5), F(9, 10))
BUDGETS = range(5)
MODES = ("fixed", "two", "one", "blind", "order", "loose")
A, B = "?00?", "0??0"


def pairs(key):
    if key in ("X", "Y"):
        middle = ("10", "01") if key == "X" else ("11", "00")
        return ("?0", *middle, "00", "?0", "10", "10", "10")
    return (key[:2], "00", "00", "00", key[2:], "10", "10", "00")


def summary(rows, h):
    # C, M+, M- and nominal counts within group and reported slot.
    c, missing, counts = 0, [0, 0], []
    for group, w in ((rows[:4], h), (rows[4:], 1-h)):
        for side in (0, 1):
            values = [r[side] for r in group]
            counts.append(tuple(values.count(x) for x in "01?"))
            c += (1-2*side) * w * values.count("1") / 4
            missing[side] += w * values.count("?") / 4
    return c, *missing, counts


@lru_cache(None)
def options(row, mode):
    """Minimum cost of each true pair difference, retaining the two slots."""
    # Five is beyond every tested budget, so fixed forbids a reversal.
    reversal = dict(fixed=5, two=2, one=1, blind=0, order=1, loose=1)[mode]
    out = {}
    for swap, p, q in product((0, 1), repeat=3):
        edits = sum(x != "?" and int(x) != y for x, y in zip(row, (p, q)))
        if mode == "order" and edits:
            continue
        cost = swap * reversal + edits
        delta = (1-2*swap) * (p-q)
        if cost <= 4:
            out[delta] = min(out.get(delta, 5), cost)
    return tuple(out.items())


def endpoints(rows, mode, weights):
    """Convolve the attainable integer scores. Drop dominated higher costs."""
    states = {0: 0}
    for r, w in zip(rows, weights, strict=True):
        new = {}
        for total, paid in states.items():
            for d, price in options(r, mode):
                score = total + w*d
                if paid + price <= 4:
                    new[score] = min(new.get(score, 5), paid+price)
        states = new
    curve = []
    for cap in BUDGETS:
        feasible = [s for s, cost in states.items() if cost <= cap]
        curve.append((min(feasible), max(feasible)))
    return curve


def bounds(rows, mode, h):
    if len(rows) != 8 or any(len(r) != 2 or set(r) - set("01?") for r in rows):
        raise ValueError("Need eight intact pairs, each with two movement fields")
    if not 0 < h < 1:
        raise ValueError("Both groups need positive weight")
    n, d = h.numerator, h.denominator
    weights = (n,)*4 + (d-n,)*4
    if mode == "loose":
        high = endpoints(rows[:4], mode, weights[:4])
        low = endpoints(rows[4:], mode, weights[4:])
        scores = [(a+c, b+e) for (a, b), (c, e) in zip(high, low)]
    else:
        scores = endpoints(rows, mode, weights)
    # Each pair has two binary counterfactuals free, hence (delta +/- 1)/2.
    return [(F(a, 4*d), F(b, 4*d), F(a-4*d, 8*d), F(b+4*d, 8*d))
            for a, b in scores]


def orientation_check(rows, mode, h):
    """Choose all true signs first. Then spend dive edits by decreasing weight."""
    H, D = h.numerator, 4*h.denominator
    L = h.denominator - H
    lo, hi = [D]*5, [-D]*5
    for flips in product((0, 1), repeat=8):
        if mode == "fixed" and any(flips):
            continue
        rate = 0 if mode == "blind" else 2 if mode == "two" else 1
        used = [sum(flips[:4])*rate, sum(flips[4:])*rate]
        if mode != "loose":
            used = [sum(used)]
        if max(used) > 4:
            continue
        down, up = [[] for _ in used], [[] for _ in used]
        a = b = 0
        for i, row in enumerate(rows):
            w = H if i < 4 else L
            bucket = int(mode == "loose" and i >= 4)
            for x, v in zip(row[::-1] if flips[i] else row, (w, -w)):
                if x == "?":
                    a += min(v, 0)
                    b += max(v, 0)
                else:
                    if x == "1":
                        a += v
                        b += v
                    if mode != "order":
                        gain = v if x == "0" else -v
                        (up if gain > 0 else down)[bucket].append(w)
        for candidates in down + up:
            candidates.sort(reverse=True)
        for cap in range(max(used), 5):
            drop = sum(sum(t[:cap-u]) for t, u in zip(down, used))
            rise = sum(sum(t[:cap-u]) for t, u in zip(up, used))
            lo[cap] = min(lo[cap], a-drop)
            hi[cap] = max(hi[cap], b+rise)
    return [(F(x, D), F(y, D)) for x, y in zip(lo, hi)]


def aggregate_check(rows, h, budget):
    """Derived after seeing X/Y. Valid for one readable sign per intact pair."""
    c, plus, minus, counts = summary(rows, h)
    down, up = [], []
    for group, mass in enumerate((h/4, (1-h)/4)):
        first, second = counts[group*2:group*2+2]
        block = rows[group*4:group*4+4]
        for moves, target in ((down, "10"), (up, "01")):
            doubles = block.count(target)
            singles = first[int(target[0])] + second[int(target[1])] - 2*doubles
            moves.extend([2*mass]*doubles + [mass]*singles)
    return (c - minus - sum(sorted(down, reverse=True)[:budget]),
            c + plus + sum(sorted(up, reverse=True)[:budget]))


def run():
    output = {}
    for h in WEIGHTS:
        assert summary(pairs("X"), h) == summary(pairs("Y"), h)
        for key in ["".join(t) for t in product("01?", repeat=4)] + ["X", "Y"]:
            rows = pairs(key)
            mirror = tuple(r.translate(str.maketrans("01", "10")) for r in rows)
            c, plus, minus, _ = summary(rows, h)
            for mode in MODES:
                curve = bounds(rows, mode, h)
                assert [z[:2] for z in curve] == orientation_check(rows, mode, h)
                assert bounds(mirror, mode, h) == [(-r, -l, -v, -u) for l, r, u, v in curve]
                if mode != "blind":
                    assert curve[0][:2] == (c-minus, c+plus)
                if mode == "fixed":
                    fixed = curve
                if mode == "two":
                    assert curve == fixed
                for b, z in enumerate(curve):
                    l, r, u, v = z
                    if mode == "one":
                        assert (l, r) == aggregate_check(rows, h, b)
                    assert -1 <= l <= r <= 1 and -1 <= u <= 0 <= v <= 1
                    if b:
                        assert l <= curve[b-1][0] and r >= curve[b-1][1]
                    output[f"{key}|{h}|{mode}|{b}"] = z
        for mode in MODES:
            assert bounds(("??",)*8, mode, h) == [(-1, 1, -1, 1)]*5
    assert len(output) == 12450
    assert output[A+"|3/4|fixed|0"][:2] == (F(1, 16), F(5, 16))
    assert output[B+"|3/4|fixed|0"][:2] == (-F(1, 16), F(3, 16))
    return output


if __name__ == "__main__":
    result = run()
    if sys.argv[1:] == ["--json"]:
        print(json.dumps(result, default=str, sort_keys=True))
    else:
        print("12,450 settings. Each row gives the b=1 bounds and first failures in b=0..4.")
        print("table h mode RD_min RD_max causal_min causal_max first<=0 first<=1/20")
        for label, key in zip("ABXY", (A, B, "X", "Y")):
            for h in WEIGHTS:
                for mode in MODES:
                    curve = [result[f"{key}|{h}|{mode}|{b}"] for b in BUDGETS]
                    fails = [next((b for b in BUDGETS if curve[b][0] <= cut), "-")
                             for cut in (0, F(1, 20))]
                    print(label, h, mode, *curve[1], *fails)
