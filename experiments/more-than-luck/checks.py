"""The checks named in plan.md, then those added after the score. python3 checks.py"""
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import luck  # noqa: E402
import rows  # noqa: E402

R = dict(enumerate(rows.frame()))
OURS = "Danikanik"                                          # named in the row


def page(n):
    return (re.findall(r"\]\(((?:theories|discoveries|experiments)/[\w/.-]+?\.md)", R[int(n)]) or [""])[0]


def show(name, keep, base=None):
    print(f"\n{name}")
    luck.line("listener", [t for t in (base or T) if keep(t)])


T = luck.tests(HERE / "final.csv", "listener")
if __name__ == "__main__":
    print("NAMED IN THE PLAN")
    show("pages in theories/failed or theories/current", lambda t: page(t["row"]).startswith(("theories/failed", "theories/current")))
    mine = {str(n) for n, r in R.items() if OURS in r}
    print("\nrows by us:", len(mine), "of", len(R))
    show("without our own rows", lambda t: t["row"] not in mine)
    show("limit printed in the row", lambda t: t["limit"] != "none")
    show("without p printed as '<'", lambda t: not t["p"].startswith("<"))
    first = {}
    for t in T:
        first.setdefault(t["row"], t)
    show("one test per row, the first", lambda t: first[t["row"]] is t)
    print("\nADDED AFTER THE SCORE")
    for f, name in (("a.csv", "reader A alone"), ("b.csv", "reader B alone")):
        show(name, lambda t: True, luck.tests(HERE / f, "listener"))
    half = []
    for t in T:
        two = t["sides"] == "unclear"
        half.append(dict(t, a=t["a"] / 2, hit=t["hit"]) if two else t)
    show("tests without a stated side taken as two-sided: luck gives half", lambda t: True, half)
    show("the tests that did not pass", lambda t: not t["hit"])
    cue = {r["row"]: r for r in csv.DictReader(open(HERE / "cue.csv"))}
    for k, name in (("sound", "the cue is a sound"), ("act", "the cue is a move, a place or the timing of a hunt")):
        show(name + " (read blind to the results)", lambda t: cue[t["row"]]["cue"] == k)
    show("an earlier lead asked again on new recordings (read blind)", lambda t: cue[t["row"]]["again"] == "yes")
    show("   of these, the cue is a sound", lambda t: cue[t["row"]]["again"] == "yes" and cue[t["row"]]["cue"] == "sound")
    show("not asked again", lambda t: cue[t["row"]]["again"] == "no")
    for k in sorted({t["recordings"] for t in T}):
        show("without " + k, lambda t: t["recordings"] != k)
    print("\nTHE PASSES")
    for t in T:
        if t["hit"]:
            print(f"   row {t['row']}, p {t['p']}, {t['recordings']}, {'ours, ' if t['row'] in mine else ''}{R[int(t['row'])].split(' | ')[1].strip()[:110]}")
    print("\nAN EARLIER LEAD ON NEW RECORDINGS")
    for t in T:
        if cue[t["row"]]["again"] == "yes":
            print(f"   row {t['row']}, p {t['p']}, {'passed' if t['hit'] else 'not'}, {cue[t['row']]['cue']}, {R[int(t['row'])].split(' | ')[1].strip()[:110]}")
