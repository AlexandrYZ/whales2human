"""Recount the published permutations and artificial trials without audio."""

import csv
from itertools import permutations
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent


def table(name):
    with (HERE / (name + ".tsv")).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def permutations_by_device():
    rows = [r for r in table("matrix") if r["mode"] == "primary"]
    assert len(rows) == 18
    order = (5, 6, 7)
    for dev, rank, wins in [("a15", 6, 0), ("b19", 4, 1), ("joint", 6, 1)]:
        scores = {}
        for t in order:
            for d in order:
                values = [
                    float(r["filtered"])
                    for r in rows
                    if dev in (r["device"], "joint")
                    and int(r["target"]) == t
                    and int(r["donor"]) == d
                ]
                assert len(values) == (2 if dev == "joint" else 1)
                scores[t, d] = mean(values)
        means = {
            perm: mean(scores[t, d] for t, d in zip(order, perm))
            for perm in permutations(order)
        }
        assert (
            sum(
                all(scores[i, i] > scores[i, j] for j in order if i != j) for i in order
            )
            == wins
        )
        assert 1 + sum(s > means[order] for s in means.values()) == rank
        print(dev, "wins", wins, "rank", rank)
        for perm in sorted(means, key=means.get, reverse=True):
            print("  ", "".join(map(str, perm)), round(means[perm], 6))


def controls():
    rows = table("planted")
    for summary in table("controls"):
        by = {}
        for r in rows:
            if r["mode"] != summary["mode"]:
                continue
            good = (
                not int(r["unavailable"])
                and int(r["rail"]) == 0
                and int(r["wins"]) == 3
                and int(r["rank"]) == 1
                and float(r["own"]) > float(r["common"])
            )
            assert int(good) == int(r["gate"])
            by.setdefault(r["shift"], {})[r["device"]] = good
        assert len(by) == 24 and all(
            set(pair) == {"a15", "b19"} for pair in by.values()
        )
        total = sum(all(s.values()) for s in by.values())
        assert total == int(summary["joint_gate"])
        print(summary["mode"], total, "of", len(by))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    permutations_by_device()
    controls()
