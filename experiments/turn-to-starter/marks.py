"""Every beginning of BLE2018-384 with a mark: a faint train before it or not. From the results of gate.py, beside.py and other.py, no sound needed. Run from the root of the repository

    python3 marks.py OUT.csv"""
import csv, pathlib, sys
sys.path[:0] = [str(pathlib.Path(__file__).parent)]
from gate import LIMIT, NAME, SPOT, rows

HERE = pathlib.Path(__file__).parent
found = lambda r: float(r["score"]) >= LIMIT and float(r["off"]) <= SPOT
key = lambda r: (r["recording"], round(float(r["begin"]), 2))
known = {key(r): r for r in rows(HERE / "begin.csv.gz") if r["recorder"] == NAME}


if __name__ == "__main__":
    T = []
    for half in ("odd", "even"):
        noise = {key(r): int(r["noisy_s"]) >= 10 for r in rows(HERE / f"results/{half}/beside.csv.gz")}; rhythm = {key(r): r["rhythm"] for r in rows(HERE / f"results/{half}/rhythm.csv.gz")}
        for r in rows(HERE / f"results/{half}/beginnings.csv.gz"):
            if r["turned"] != "0": continue
            k = known[key(r)]; T.append({"recording": r["recording"], "weeks": half, **{c: k[c] for c in ("begin", "bearing", "height", "pace", "loud", "before60", "listeners")}, "faint_train_before": "yes" if found(r) else "no", "score": r["score"], "degrees_off": r["off"], "after_noise": "yes" if noise[key(r)] else "no", "rhythm_goes_on": {"1": "yes", "0": "unclear", "-1": "no", "": ""}[rhythm[key(r)]]})
    T.sort(key=lambda r: (r["recording"], float(r["begin"])))
    with open(sys.argv[1], "w", newline="") as f: w = csv.DictWriter(f, T[0], lineterminator="\n"); w.writeheader(); w.writerows(T)
    print(len(T), "beginnings, a faint train before", sum(r["faint_train_before"] == "yes" for r in T))
