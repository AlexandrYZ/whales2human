"""Independent recount of inventory.py. Standard library only.

    python3 -I experiments/clean-beginning-turn/recount.py
"""
import csv
import gzip
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIMIT, SPOT = 3.6, 5.0
FLOOR = 910
RESIDUAL = ((18.0, 22.0, 0.16), (22.0, 99.0, 0.12))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def ident(recording, begin):
    return recording + "@" + ("%.2f" % float(begin))


def residual(loud):
    for lo, hi, rate in RESIDUAL:
        if lo <= loud < hi:
            return rate
    return 0.0


def clean_row(r):
    return (
        r["faint_train_before"] == "no"
        and r["after_noise"] == "no"
        and float(r["loud"]) >= 18
        and int(r["clicks_before"]) <= 3
        and r["clicks_60_to_120"] != ""
        and int(r["clicks_60_to_120"]) <= 3
    )


def effective(clean):
    raw = still = 0
    for r in clean:
        li = int(r["listeners"])
        if not li:
            continue
        raw += li
        still += li * residual(float(r["loud"]))
    d = still / raw if raw else 0.0
    return raw, d, raw * (1 - d) ** 2


def main():
    assert (
        sha256(ROOT / "experiments/turn-to-starter/results/marks.csv")
        == "917958a3abb405f23b1df9bd96ca31a0e399636f89ddbced0296a758a053c9f9"
    )
    ble_clean = []
    for r in csv.DictReader(open(ROOT / "experiments/turn-to-starter/results/marks.csv")):
        if clean_row(r):
            ble_clean.append(r)
    begin = {
        ident(r["recording"], r["begin"]): r
        for r in csv.DictReader(gzip.open(ROOT / "experiments/turn-to-starter/begin.csv.gz", "rt"))
        if r["recorder"] == "SAV2019-679"
    }
    clicks = {
        ident(r["recording"], r["begin"]): int(r["clicks_before"])
        for r in csv.DictReader(open(ROOT / "experiments/savannah-later/results/around-mean.csv"))
    }
    sav_clean = []
    for half in ("odd", "even"):
        noise = {
            ident(r["recording"], r["begin"]): int(r["noisy_s"]) >= 10
            for r in csv.DictReader(gzip.open(ROOT / f"experiments/savannah-later/results/{half}/beside.csv.gz", "rt"))
        }
        for r in csv.DictReader(gzip.open(ROOT / f"experiments/savannah-later/results/{half}/beginnings.csv.gz", "rt")):
            if r["turned"] != "0":
                continue
            i = ident(r["recording"], r["begin"])
            k = begin[i]
            b120 = int(k["before120"])
            row = {
                "faint_train_before": "yes" if float(r["score"]) >= LIMIT and float(r["off"]) <= SPOT else "no",
                "after_noise": "yes" if noise.get(i) else "no",
                "loud": k["loud"],
                "listeners": k["listeners"],
                "clicks_before": str(clicks[i]),
                "clicks_60_to_120": "" if b120 < 0 else str(b120 - int(k["before60"])),
            }
            if clean_row(row):
                sav_clean.append(row)
    pooled = ble_clean + sav_clean
    raw, d, eff = effective(pooled)
    print(f"ble_clean {len(ble_clean)} sav_clean {len(sav_clean)} raw {raw} d {d:.4f} effective {eff:.1f} floor {FLOOR} met {eff >= FLOOR}")
    inv = (ROOT / "experiments/clean-beginning-turn/inventory.txt").read_text()
    assert f"effective_votes {eff:.1f}" in inv
    print("matches inventory.txt")


if __name__ == "__main__":
    main()