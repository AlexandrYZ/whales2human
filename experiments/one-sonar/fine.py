"""The test from the end of the dive with 200,000 draws, every reading. fine.py EXPERIMENTS CLALL"""
import sys, math
import importlib.util, os
spec = importlib.util.spec_from_file_location("rules", os.path.join(os.path.dirname(os.path.abspath(__file__)), "rules.py")); R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
import numpy as np
from itertools import product
from multiprocessing import get_context
R.ph.DRAWS = 200000
def job(k):
    _, deep = R.build(CLICKS, *k); out = []
    for how in ("start", "end"):
        q = R.ph.test(deep, how, np.random.default_rng(77)); d = list(q["each"])
        out.append((how, q["ratio"], q["low"], q["high"], d[int(np.argmin(q["out"]))], min(q["out"]), q["lo"]))
    return k, out
if __name__ == "__main__":
    CLICKS = {k: v for k, v in R.cs.read(sys.argv[2]).items() if any(k in g for gs in R.ht.NEAR.values() for g in gs)}
    keys = list(product(("cut", "moment", "kept"), ("cut", "whole"), ("all", "usual")))
    with get_context("fork").Pool(6) as p:
        for k, out in p.imap(job, keys):
            print(*(f"{x:6s}" for x in k), *(f"| {h}: {r:.3f}, lower limit {lo:.3f}, p high {hi:.4f}, lowest without {d} {m:.3f}" for h, r, low, hi, d, m, lo in out), flush=True)
