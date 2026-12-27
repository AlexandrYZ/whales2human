"""Recount decisions using integer geometry and paired trial IDs."""

import csv
import sys
from collections import Counter


def check(r):
    if r["status"] != "ok":
        return
    gap = int(r["b"]) - int(r["a"])
    changes = [int(r["b" + c]) - int(r["a" + c]) for c in "541"]
    assert gap >= 3360 and max(map(abs, changes[:2])) >= 48
    assert (gap > 4800) == (r["kind"] == "late")
    assert int(r["shortest"]) == gap + min(0, *changes)
    fits = any(
        all(
            abs(d * lag - coef * gap) <= abs(d) * tol
            for lag, coef, tol in zip(changes, [-25, 25, -75], [288, 288, 864])
        )
        for d in [90, -170]
    )
    for key, score in (
        ("G", 1),
        ("W", float(r["hidden"])),
        ("R", float(r["reference"])),
    ):
        assert int(r[key]) == int(fits and score >= 0.8)


def total(rows, key):
    return sum(int(r[key]) for r in rows)


def subset(rows, kind):
    return {int(r["i"]): r for r in rows if r["kind"] == kind and r["status"] == "ok"}


def report(rows):
    for kind in sorted({r["kind"] for r in rows}):
        all_rows = [r for r in rows if r["kind"] == kind]
        print(kind, dict(sorted(Counter(r["status"] for r in all_rows).items())))
        if kind in ("early", "late"):
            ok = list(subset(rows, kind).values())
            print(
                "  history",
                dict(Counter(r["history"] for r in all_rows)),
                "clipped",
                total(all_rows, "clip"),
                "rivals all/ok",
                total(all_rows, "rival"),
                total(ok, "rival"),
                "order <=0/<=2 native samples",
                *[sum(int(r["shortest"]) * 6 <= limit for r in ok) for limit in (0, 2)],
            )
            print("  decisions", len(ok), "G W R", *[total(ok, k) for k in "GWR"])
            for r in ok:
                if int(r["G"]):
                    print(
                        "  G at sample",
                        r["a"],
                        "hidden",
                        round(float(r["hidden"]), 3),
                        "rival",
                        r["rival"],
                    )
    field = list(subset(rows, "early").values())
    common = set.intersection(
        *(
            set(subset(rows, k + "_" + u))
            for k in ("plain", "spread")
            for u in ("copy", "other")
        )
    )
    for condition in ("plain", "spread"):
        a, b = [subset(rows, condition + "_" + k) for k in ("copy", "other")]
        joint = sorted(a.keys() & b.keys())
        for label, ids in (
            ("joint", joint),
            ("post hoc common", sorted(common)),
            (
                "clean",
                [j for j in joint if max(int(t[j]["error"]) for t in (a, b)) <= 48],
            ),
            (
                "old edge",
                [j for j in joint if max(int(t[j]["b"]) for t in (a, b)) <= 11520],
            ),
        ):
            print(
                condition,
                label,
                len(ids),
                "flags copy/other",
                *[
                    k
                    + " "
                    + "/".join(str(total([t[j] for j in ids], k)) for t in (a, b))
                    for k in "GWR"
                ],
            )
        for t, wrong in ((a, "0"), (b, "1")):
            print(
                "  W",
                "miss" if t is a else "false echo",
                *[j for j in joint if t[j]["W"] == wrong],
            )
        for k in "GWR":
            m = 1 - total([a[j] for j in joint], k) / len(joint)
            f = total([b[j] for j in joint], k) / len(joint)
            n = len(field)
            print(
                " ",
                k,
                "BA",
                round(1 - (m + f) / 2, 4),
                "observed",
                total(field, k),
                "range",
                *[round(x * n, 2) for x in sorted([1 - m, f])],
            )
            for p in (0.1, 0.5, 0.9):
                print(
                    "   ",
                    p,
                    "false turns/lost turns/flags",
                    *[
                        round(n * x, 2)
                        for x in (p * m, (1 - p) * f, p * (1 - m) + (1 - p) * f)
                    ],
                )


if __name__ == "__main__":
    with open(sys.argv[1]) as stream:
        data = list(csv.DictReader(stream))
    for row in data:
        check(row)
    for file in ("3", "9"):
        print("file", file)
        report([r for r in data if r["file"] == file])
