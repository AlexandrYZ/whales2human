"""Opens the new networks' scores, once.  python -P verdict.py"""
import sys; from pathlib import Path; H = Path(__file__).resolve().parent; sys.path[:0] = [str(H)]
import numpy as np, read as R, rule as U
def table(n, cut): return [(a[0], a[2], a[2] * (a[3] / a[2] - a[4]) / (1 - a[4])) for a in R.count(n, cut)]
tot = lambda A, d=U.DAYS: sum(r[2] for r in A if r[0] in d) / sum(r[1] for r in A if r[0] in d)
def talk(n, cut): return sum(a[5] for a in R.count(n, cut))
if __name__ == "__main__":
    for n in ("control1", "control2", "real1", "real2", "mixed1", "mixed2", "round2"):
        for w, c in zip(("loose", "strict"), R.CUT[n]): A = table(n, c); print(f"{n:9s} {w:6s} cut {c:.4f} found {tot(A):.3f} | mean over days {np.mean([tot(A, [d]) for d in U.DAYS]):.3f} |", {d: round(tot(A, [d]), 3) for d in U.DAYS}, "| reports", talk(n, c))
    for arm in ("real", "mixed"):
        own = [(table(f"{arm}{s}", R.CUT[f"{arm}{s}"][1]), table(f"control{s}", R.CUT[f"control{s}"][1])) for s in (1, 2)]; N = [talk(f"control{s}", R.CUT[f"control{s}"][1]) for s in (1, 2)]; b = [R.budget(f"{arm}{s}", N[s - 1]) for s in (1, 2)]
        same = [(table(f"{arm}{s}", b[s - 1]), own[s - 1][1]) for s in (1, 2)]; m, v = U.marks(own, same); lo = [U.share(table(f"{arm}{s}", R.CUT[f"{arm}{s}"][0]), table(f"control{s}", R.CUT[f"control{s}"][0]), U.DAYS) for s in (1, 2)]
        print(f"\n== {arm} less control" + (" (decides)" if arm == "mixed" else " (beside it)")); print("  strict, seeds 1 and 2", np.round(v["gain"], 3), "mean", round(float(np.mean(v["gain"])), 3)); print("  each day alone, mean of seeds", {d: round(float(np.mean([U.share(a, c, [d]) for a, c in own])), 3) for d in U.DAYS}); print("  without each day", dict(zip(U.DAYS, np.round(v["left"], 3))))
        print("  same number of reports", N, "cuts", np.round(b, 4), "gain", np.round(v["same"], 3), "mean", round(float(np.mean(v["same"])), 3)); print("  loose", np.round(lo, 3)); print("  marks", m, "VERDICT", "PASSED" if all(m.values()) else "FAILED")
    for s in (1, 2):
        for c in ("strict",): N = talk("round2", R.CUT["round2"][1]); A = table("round2", R.CUT["round2"][1]); B = table(f"mixed{s}", R.budget(f"mixed{s}", N)); print(f"beside: mixed{s} less round2, with round2's {N} reports: {tot(B) - tot(A):+.3f}; at own strict cuts {tot(table(f'mixed{s}', R.CUT[f'mixed{s}'][1])) - tot(A):+.3f}")
