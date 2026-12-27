#!/usr/bin/env python3
"""Does the stretch go with the strength of the ground in the ship's sonar? The plan asked it beside the rules, without a vote, and beside_rules.py answers +.94 over six sites. Here it is asked in every other way that we thought of, after the count.

    python3 stretch_sonar.py counted.csv known_three.csv sonar_files.csv sonar_spots.csv > stretch_sonar.txt

    python3 stretch_sonar.py lists counted.csv known_three.csv judge.csv recorders.csv judge_spots.csv recorders_spots.csv      every recorder with a whale that counts as a place of its own
    python3 sonar.py judge_spots.csv recorders_spots.csv FOLDER > sonar_spots.csv                                               the strength right at each recorder, from the same 20 files
"""
import contextlib, csv, io, itertools, os, sys, tempfile
from collections import defaultdict
import numpy as np
from scipy.stats import rankdata
import islands
import sonar
import verdict as v

SHIP = "Hi'ialakai"; rng = np.random.default_rng(9)


def strengths(table, near, by_site, column="strength_db"):
    """sonar.py places: strength of every place, or of every site."""
    with contextlib.redirect_stdout(io.StringIO()) as o: sonar.places(table, near)
    with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f: f.write(o.getvalue())
    if column != "strength_db":
        R = [r | {"strength_db": r[column]} for r in csv.DictReader(open(f.name)) if r[column]]
        with open(f.name, "w", newline="") as g: w = csv.DictWriter(g, list(R[0])); w.writeheader(); w.writerows(R)
    J = v.strengths(f.name, by_site); os.unlink(f.name); return J


def ask(R, k, J, key, least):
    old, v.PLACE = v.PLACE, least; s, r, p, G = v.rule2(R, k, J, key); v.PLACE = old; return f"{r:+.2f} (chance {p:.4f}, {len(s)})", s, G


def row(name, R, J, key="site", least=5): print(f"   {name:52s} " + "   ".join(f"{ask(R, k, J, key, least)[0]:28s}" for k, _ in v.NUMBERS))


def lists(counted, known, judge, recorders, judge_out, recorders_out):
    W = {r["deployment"] for f in (counted, known) for r in v.load(f)}; R = [r for r in csv.DictReader(open(recorders)) if r["deployment"] in W]; J = [r | {"places": "; ".join(q["deployment"] for p in r["places"].split("; ") for q in R if q["place"] == p)} for r in csv.DictReader(open(judge))]
    for f, X in ((judge_out, [r for r in J if r["places"]]), (recorders_out, [r | {"place": r["deployment"]} for r in R])):
        with open(f, "w", newline="") as g: o = csv.DictWriter(g, list(X[0]), lineterminator="\n"); o.writeheader(); o.writerows(X)


if __name__ == "__main__":
    if sys.argv[1] == "lists": lists(*sys.argv[2:]); sys.exit()
