"""Post hoc, 26 December 2026: what one row of the Sorensen et al. tables is.

Usage: python3 -I count_tables_posthoc.py DIR   (DIR holds the verified CSVs)
count_sorensen.py did not read Data_echolocation.csv. Whistles are not
joined to trials of the other tables.
"""
import csv, os, sys


def rows(d, name):
    with open(os.path.join(d, name), encoding="utf-8-sig", newline="") as f:
        return [{k.strip(): v for k, v in r.items()} for r in csv.DictReader(f)]


def main(d):
    w = rows(d, "Data_whistle_AOL_and_duration.csv")
    e = rows(d, "Data_echolocation.csv")
    b = rows(d, "Data_behaviour.csv")
    print("whistle table:", len(w), "rows, one per whistle, in",
          len({(r["session"], r["trial"]) for r in w}), "(session, trial) keys")
    keys = {(r["session"], r["trial_number"], r["animal"]) for r in e}
    print("echolocation table:", len(e), "rows,", len(keys), "distinct (session, trial, animal) keys")
    print("  rows per animal (1=Reese, 2=Delta):",
          {a: sum(r["animal"] == a for r in e) for a in ("1", "2")})
    print("  columns:", list(e[0]))
    print("behaviour table:", len(b), "rows,", len({(r["session"], r["trial_number"]) for r in b}),
          "distinct (session, trial) keys, animal column:", "animal" in b[0])


if __name__ == "__main__":
    main(sys.argv[1])
