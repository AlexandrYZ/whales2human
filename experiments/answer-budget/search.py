"""Numerical proposal only. Recheck all final inequalities with check.py."""
from fractions import Fraction as F
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import counts, policy, price


def search(m, n):
    entries = {}
    def add(key):
        entries[key] = list(map(float, policy(m, n, *key)))
    add((0, 0, 0))
    add((m+1, m+1, 0))
    for r in range(330, 354):
        add((0, m+1, r))
    for iteration in range(100):
        k = len(entries)
        mat = np.array(list(entries.values())).T
        mat[1] *= -1
        result = linprog(np.r_[np.zeros(k), 1.],
                         A_ub=np.column_stack([mat, [0, 0, -1, -1]]),
                         b_ub=[.05, -.8, 0, 0],
                         A_eq=[np.r_[np.ones(k), 0.]], b_eq=[1.],
                         method="highs-ds",
                         options={"primal_feasibility_tolerance":1e-10,
                                  "dual_feasibility_tolerance":1e-10})
        if not result.success:
            raise ArithmeticError(result.message)
        y, x, w, _ = -result.ineqlin.marginals
        prices = [F(round(z*10**9), 10**9) for z in [x, y, w]]
        best, key = price(m, n, *prices)
        if key in entries:
            break
        add(key)
    print(m, n, iteration, "upper", result.fun,
          "lower", .8*x-.05*y-float(best))
    print("prices", prices)
    for key, weight in zip(entries, result.x):
        if weight > 1e-10:
            print("mix", key, weight)
    print("a,b,u,v", np.array(list(entries.values())).T @ result.x[:-1])


if __name__ == "__main__":
    a, b = counts()
    search(a, b)
    search(b, a)
