#!/usr/bin/env python3
"""A second count for copies.json. Imports neither copies.py nor score.py: the readers and the plain loops come from check.py,
the list is read here. Python 3.11+, standard library only.

    python3 -I experiments/opening-tempo-within-whale/copies_check.py S19A.csv DominicaCodas.csv
"""
import csv
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check  # noqa: E402

s19a_path, s01_path = map(Path, sys.argv[1:3])
assert check.file_sha256(s19a_path) == check.SHA_S19A and check.file_sha256(s01_path) == check.SHA_S01
saved = json.loads((HERE / "copies.json").read_text(encoding="utf-8"))

PAIRS = {"S19A": [], "DominicaCodas": []}
with (HERE.parents[1] / "tools" / "coda-pairs.csv").open(encoding="utf-8") as f:
    for p in csv.DictReader(f):
        if p["table"] in PAIRS:
            a, b = int(p["line"]), int(p["other_line"])
            PAIRS[p["table"]].append((a, b, int(p["click_twice"] or max(a, b))))

# The pairs of DominicaCodas must be those of S19A, joined by the number of the coda
with s19a_path.open(encoding="utf-8-sig", newline="") as f:
    number = {n: r["codaNUM2018"].split(".")[0] for n, r in enumerate(csv.DictReader(f), 2)}
with s01_path.open(encoding="utf-8-sig", newline="") as f:
    place = {r["codaNUM2018"]: n for n, r in enumerate(csv.DictReader(f), 2)}
joined = {frozenset((place.get(number[a]), place.get(number[b]))) for a, b, _ in PAIRS["S19A"]}
assert {frozenset(p[:2]) for p in PAIRS["DominicaCodas"]} == {p for p in joined if None not in p}


def without(rows, table, reading, both):
    lines = {r["idx"] + 1 for r in rows}
    gone = set()
    for a, b, late in PAIRS[table]:
        if reading == "whole_list" or {a, b} <= lines:
            gone |= {a, b} if both else {late}
    return [r for r in rows if r["idx"] + 1 not in gone]


a_all, a_no133b = check.read_s19a(s19a_path), check.read_s19a(s19a_path, skip_tag="sw133b")
b_all = check.read_s01(s01_path)
named = [r for r in b_all if r["idn"] > 0]
clan = {c: [r for r in b_all if r["clan"] == c] for c in ("EC1", "EC2")}
largest = widest = 0.0
compared = 0
for reading, block in saved["readings"].items():
    if reading == "published":
        one, both = check.dedup_s19a(a_all)
        rows = {
            "S19A_FOCAL_BY_IDN_TYPE": one,
            "S19A_FOCAL_DROP_BOTH_DUPS": both,
            "S19A_FOCAL_NO_SW133B": check.dedup_s19a(a_no133b)[0],
            "S01_NAMED_BY_IDN_TYPE": named,
            "S01_EC1_BY_TYPE": clan["EC1"],
            "S01_EC2_BY_TYPE": clan["EC2"],
        }
    else:
        rows = {
            "S19A_FOCAL_BY_IDN_TYPE": without(a_all, "S19A", reading, False),
            "S19A_FOCAL_DROP_BOTH_DUPS": without(a_all, "S19A", reading, True),
            "S19A_FOCAL_NO_SW133B": without(a_no133b, "S19A", reading, False),
            "S01_NAMED_BY_IDN_TYPE": without(named, "DominicaCodas", reading, False),
            "S01_NAMED_DROP_BOTH": without(named, "DominicaCodas", reading, True),
            "S01_EC1_BY_TYPE": without(clan["EC1"], "DominicaCodas", reading, False),
            "S01_EC2_BY_TYPE": without(clan["EC2"], "DominicaCodas", reading, False),
        }
    rows["S01_NAMED_2005_2012"] = [r for r in rows["S01_NAMED_BY_IDN_TYPE"] if int(r["date"][:4]) <= 2012]
    assert rows.keys() == block["subsets"].keys()
    passes = {}
    for name, chosen in rows.items():
        s = block["subsets"][name]
        by_type = name.endswith("_BY_TYPE")
        items = [
            (r["date"], r["ctype"] if by_type else f"{r['idn']}|{r['ctype']}", r["x"], r["y"])
            for r in chosen
            if by_type or r["idn"] > 0
        ]
        got, cells = check.naive_lodo(items), check.indep_het(items)
        for mine, theirs in (
            (got["n_rows"], "rows"),
            (got["n_rows_scored"], "rows_scored"),
            (got["n_dates"], "dates"),
            (got["n_dates_scored"], "dates_scored"),
            (got["dates_won"], "dates_won"),
            (cells["n_qualifying_cells"], "cells"),
            (cells["n_pos_beta"], "cells_positive"),
        ):
            assert mine == s[theirs], (reading, name, theirs, mine, s[theirs])
            compared += 1
        for mine, theirs in (("lodo_mae_0", "mae_0"), ("lodo_mae_1", "mae_1"), ("lodo_delta_mae", "delta_mae"), ("pooled_beta", "beta")):
            largest = max(largest, abs(got[mine] - s[theirs]))
            compared += 1
        rng = random.Random(27)
        days = got["delta_list"]
        means = [sum(rng.choices(days, k=len(days))) / len(days) for _ in range(1000)]
        gain = [check.lin_pct(means, q) for q in (0.025, 0.975)]
        beta = check.indep_cluster_refit_ci(items, 1000, 28)
        p, _ = check.indep_shuffle_p(items, got["lodo_delta_mae"], 199, 29)
        widest = max([widest] + [abs(x - y) for x, y in zip([*gain, *beta], [*s["delta_mae_ci95"], *s["beta_ci95"]])])
        passes[name] = got["lodo_delta_mae"] > 0 and gain[0] > 0 and got["pooled_beta"] > 0 and beta[0] > 0 and p <= 0.025
        assert passes[name], (reading, name)
    assert block["verdict"] == "REPLICATED_BOTH"
assert largest <= 5.1e-7, largest
print(f"CHECK PASS: {compared} counts, errors and slopes agree (largest difference {largest:.1e}, saved to 6 digits).")
print(f"With other seeds every subset meets the conditions for a primary subset in all three readings. Ends of intervals move by at most {widest:.3f}.")
