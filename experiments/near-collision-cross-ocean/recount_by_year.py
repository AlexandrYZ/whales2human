"""Added after scoring: the Dominica numbers of T-3183 by year, one row per coda. Rules: recount-by-year.md.

  python3 -I recount_by_year.py DominicaCodas.csv > recount-by-year.json"""
import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "tools")]
import coda_pairs
import score

LIST_SHA = "61ef598949fd2ba1bf3dacbc674aa67f7cd0dfe9d4046959bfd87bea0fb45c8b"
PUBLISHED = ROOT / "experiments" / "id-bandnull-coincide-summary.csv"  # T-3187
KEEP = ("admitted_rows", "retained_rows", "qualifying_dates", "near_pairs", "eligible_pairs", "exact_null_mean",
        "excess_pp", "p_one_sided", "min_lodo_excess_pp", "max_lodo_excess_pp", "min_lodo_date")

assert hashlib.sha256(coda_pairs.LIST.read_bytes()).hexdigest() == LIST_SHA
slash = score.load_s01(Path(sys.argv[1]))[0]
every = score.load_s01(Path(sys.argv[1]), allow_hyphen=True)[0]
with open(sys.argv[1], newline="", encoding="utf-8-sig") as f:
    slash_lines = {n for n, r in enumerate(csv.DictReader(f), 2) if "/" in r["Date"]}
second = coda_pairs.second("DominicaCodas")
inside = {coda_pairs.behind(r) for r in coda_pairs.listed("DominicaCodas") if {r["line"], r["other_line"]} <= slash_lines}


def without(rows, lines):
    return [r for r in rows if r["idx"] + 2 not in lines]  # the header is line 1


early = [r for r in every if r["date"] < "2013"]
assert len(without(early, second)) == len(early)
samples = {
    "slash_one_row": without(slash, second),
    "slash_one_row_inside": without(slash, inside),
    "years_2005_2012": early,
    "years_2014_2016_one_row": without([r for r in every if r["date"] > "2013"], second),
    "all_one_row": without(every, second),
}
out = {}
for name, rows in samples.items():
    out[name] = {}
    for spec, extra in (("BASE", ()), ("PLUS_UNIT", ("unit",)), ("PLUS_UNIT_IDN", ("unit", "idn"))):
        some = [r for r in rows if ("unit" not in extra or r["unit"].lower() not in score.BAD_LABELS) and ("idn" not in extra or r["idn"])]
        key = lambda r: tuple(r[k] for k in ("clan", "codatype", "nclicks", "dur_bin", *extra))
        got = score.evaluate_spec(spec, some, key, score.DEFAULT_REPS, score.DEFAULT_SEED)[0]
        out[name][spec] = {"status": got["status"]} | {k: got[k] for k in KEEP if k in got}

with PUBLISHED.open(encoding="utf-8") as f:
    theirs = {(r["scope"], r["panel"]): r for r in csv.DictReader(f) if r["stage"] == "one_row"}
for name, spec, key in (("slash_one_row", "BASE", ("slash", "base")), ("all_one_row", "BASE", ("all", "base")),
                        ("all_one_row", "PLUS_UNIT", ("all", "unit")), ("all_one_row", "PLUS_UNIT_IDN", ("all", "unit_idn"))):
    ours, pub = out[name][spec], theirs[key]
    assert (ours["near_pairs"], ours["eligible_pairs"]) == (int(pub["hits"]), int(pub["pairs"])), (name, spec)
    assert abs(ours["exact_null_mean"] * ours["eligible_pairs"] - float(pub["expected"])) < 1e-4, (name, spec)
print(json.dumps(out, indent=1))
print("equal to T-3187 in four of four cells", file=sys.stderr)
