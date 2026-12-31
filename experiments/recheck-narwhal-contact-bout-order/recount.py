"""Independently recount the primary contrast using timestamp-indexed rows."""
import argparse
import hashlib
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from itertools import combinations
from pathlib import Path


def recount(path):
    marks = {}
    seconds_by_index = {}
    tied = set()
    origin = None
    with path.open(encoding="utf-8") as source:
        next(source)
        for index, line in enumerate(source):
            stamp, _, *fields = line.rstrip("\n").split("\t")
            clock = datetime.strptime(stamp.strip(), "%m/%d/%y %H:%M:%S")
            if origin is None:
                origin = clock
            second = int((clock - origin).total_seconds())
            seconds_by_index[index] = second
            if second < 600:
                continue
            own = set()
            multiplicity = 0
            for field in fields:
                value = field.strip()
                if value in ("contactCall", "mixedCall", "pulsedCall", "tonalCall"):
                    own.add(value)
                    multiplicity += 1
            if multiplicity == 1:
                marks[index] = own == {"contactCall"}
            elif multiplicity > 1:
                tied.add(index)

    groups = []
    preceding = None
    for row in marks:
        if preceding is None:
            groups.append([row])
        else:
            elapsed = seconds_by_index[row] - seconds_by_index[preceding]
            if elapsed > 30 or elapsed != row - preceding or any(preceding < t < row for t in tied):
                groups.append([row])
            else:
                groups[-1].append(row)
        preceding = row

    observed = opportunities = informative = 0
    expectation = Fraction(0)
    enumerated = defaultdict(int)
    for group in groups:
        n = len(group)
        k = sum(marks[row] for row in group)
        edges = set()
        for position in range(1, n):
            left, right = group[position - 1:position + 1]
            if 2 <= seconds_by_index[right] - seconds_by_index[left] <= 9:
                edges.add((position - 1, position))
                observed += marks[left] and marks[right]
        opportunities += len(edges)
        if edges:
            expectation += len(edges) * Fraction(k * (k - 1), n * (n - 1))
        if n <= 12:
            possible = []
            for case in combinations(range(n), k):
                assignment = set(case)
                possible.append(sum(left in assignment and right in assignment for left, right in edges))
            assert Fraction(sum(possible), len(possible)) == (
                len(edges) * Fraction(k * (k - 1), n * (n - 1)) if n > 1 else 0
            )
            informative += min(possible) != max(possible)
            enumerated[n] += 1
    return observed, opportunities, expectation, len(groups), sum(enumerated.values()), informative


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True)
    args = parser.parse_args()
    pins = (
        ("Eistla", "9883a3483c38788a9900b6fb3d5c0e9c7c2e32c1029e7b497f5a6484105fa973"),
        ("Thora", "1c40748e97ace42947a3523832bf44f3dd1639222a4edcad621546200e80dc0f"),
    )
    for name, pin in pins:
        path = args.inputs / f"{name}_FS.txt"
        assert hashlib.sha256(path.read_bytes()).hexdigest() == pin
        observed, eligible, expected, bouts, enumerated, informative = recount(path)
        print(f"Recount {name}: {observed}/{eligible} vs {float(expected):.6f} expected, {bouts} bouts")
        print(f"  enumerated {enumerated} bouts of at most 12 slots, {informative} informative")


if __name__ == "__main__":
    main()
