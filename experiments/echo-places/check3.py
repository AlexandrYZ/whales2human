"""Counts the three-microphone test again from three_cases.csv. Standard library only: python3 -I check3.py"""
import csv, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "three_cases.csv"))))
for stretch in ("used", "new"):
    A = {(r["pick"]): r for r in R if r["stretch"] == stretch and r["sound"] == "after_click"}
    B = {(r["pick"]): r for r in R if r["stretch"] == stretch and r["sound"] == "before_click"}
    tracks = {}
    for p in A.keys() & B.keys(): tracks.setdefault(A[p]["track"], []).append(p)
    share = lambda f: {t: sum(f(p) for p in ps) / len(ps) for t, ps in tracks.items()}
    alone, echo = share(lambda p: float(A[p]["off_alone"]) < 200), share(lambda p: float(A[p]["off"]) < 200)
    before, holds = share(lambda p: float(B[p]["off"]) < 200), share(lambda p: float(A[p]["holds"]))
    mean = lambda d, skip=None: sum(v for t, v in d.items() if t != skip) / (len(d) - (skip is not None))
    ok = mean(holds) >= .8 and all(mean(echo) - mean(o) >= .1 and all(mean(echo, t) > mean(o, t) for t in tracks) for o in (alone, before))
    print(f"{stretch:5} {'PASS' if ok else 'NOT PASSED'} within 200 m: alone {mean(alone):.2f}, before the clicks {mean(before):.2f}, echoes {mean(echo):.2f}; holds {mean(holds):.2f}; places {sum(map(len, tracks.values()))}, tracks {len(tracks)}")
