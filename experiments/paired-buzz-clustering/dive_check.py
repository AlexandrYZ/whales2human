"""Recount with XDR rows, sets of times and forced bits. No path pruning."""
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

import dive
import check


def possible(end, k, age, lag_sum):
    return [frozenset(end - 60000 * t for t in (age, *earlier))
            for earlier in combinations(range(age + 1, 6), k - 1)
            if sum(earlier) + age == lag_sum]


def values(options):
    return {sum(t + 60000 in marks for t in marks) for marks in options}


def propagate(pool):
    fixed = {}
    while True:
        n = len(fixed)
        for end, options in pool.items():
            span = {end - 60000 * j for j in range(6)}
            valid = [s for s in options if all((t in s) == fixed[t] for t in span if t in fixed)]
            assert valid
            pool[end] = valid
            for t in span:
                bits = {t in s for s in valid}
                if len(bits) == 1:
                    fixed[t] = bits.pop()
        if n == len(fixed):
            return


def test():
    # 100011 and 010101 have the same dose, age and sum of lags.
    options = possible(0, 3, 0, 6)
    assert values(options) == {0, 1}
    words = {tuple(int(-60000 * i in s) for i in reversed(range(6))) for s in options}
    assert {dive.cue(w) for w in dive.coherent({5: words})[5]} == {0, 1}
    # Extending the first sequence with zero gives 000110 in the second window.
    pool = {0: options, 60000: possible(60000, 2, 1, 3)}
    propagate(pool)
    assert values(pool[0]) == {1}
    assert dive.coherent({5: words, 6: {(0, 0, 0, 1, 1, 0)}})[5] == {(1, 0, 0, 0, 1, 1)}


def verify(data, ref):
    test()
    cases = check.recount(data, ref)
    raw = check.read_table(Path(data))
    times = {row: round(t * 1000) for row, t in zip(raw["row"], raw["datetime"])}
    for p in range(4):
        train = [e.copy() for e in cases if e["pair"] != p]
        held = [e.copy() for e in cases if e["pair"] == p]
        single = remaining = 0
        for tag in sorted({e["a"] for e in held}):
            pool = {}
            for e in held:
                if e["a"] != tag:
                    continue
                end = times[e["arow"]]
                k, _, age, lag = e["x"][-8:-4]
                assert end not in pool
                assert 2 <= k <= 4 and 0 <= age < 6
                pool[end] = possible(end, int(k), int(age), round(k * lag))
                assert e["cue"] in values(pool[end])
                single += len(values(pool[end])) > 1
            propagate(pool)
            remaining += sum(len(values(v)) > 1 for v in pool.values())
        print(p, len(held), single, remaining)
        assert remaining == 0
        for e in train + held:
            e["own"] = e["own"][:-3]
            e["x"] = e["own"] + e["x"][-15:-3]
        losses = []
        for model in ("own", "base", "full"):
            y, _ = check.altfit(train, held, model)
            err = (y - np.array([e["y"] for e in held]))**2
            losses.append(np.mean([err[[e["b"] == b for e in held]].mean()
                                   for b in sorted({e["b"] for e in held})]))
        print("without flags", *(f"{v:.9f}" for v in losses))


if __name__ == "__main__":
    verify(*sys.argv[1:])
