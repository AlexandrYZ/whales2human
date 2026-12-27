#!/usr/bin/env python3
"""Pure-Python stdlib verifier for s02-ici-cv-vs-nclicks (no numpy)."""

from __future__ import annotations

import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

CLANS = {"REG", "SH", "FP", "PALI", "PO", "RI", "SI"}


def pfloat(s):
    if s is None:
        return None
    s = s.strip()
    if not s or s.upper() in ("NA", "NAN", "#N/A"):
        return None
    try:
        v = float(s)
        return v if math.isfinite(v) else None
    except ValueError:
        return None


def avg_ranks_py(vals):
    indexed = sorted(enumerate(vals), key=lambda kv: kv[1])
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(vals):
        j = i
        while j + 1 < len(vals) and indexed[j + 1][1] == indexed[i][1]:
            j += 1
        r = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[indexed[k][0]] = r
        i = j + 1
    return ranks


def spearman_py(x, y):
    if len(x) < 6:
        return None
    rx, ry = avg_ranks_py(x), avg_ranks_py(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den if den > 1e-12 else None


def coda_xy(icis, dur):
    if len(icis) < 4:
        return None
    mu = sum(icis) / len(icis)
    if mu <= 0:
        return None
    var = sum((x - mu) ** 2 for x in icis) / len(icis)
    return (float(len(icis) + 1), math.sqrt(var) / mu)


def eval_spec_py(rows, spec):
    min_n = 20 if spec == "G1" else 6
    by_d, date_loc = defaultdict(list), {}
    for r in rows:
        if spec == "G3" and r["clan"] != "REG":
            continue
        if spec == "G4" and r["clan"] != "SH":
            continue
        xy = coda_xy(r["icis"], r["dur"])
        if xy is not None:
            by_d[r["date"]].append(xy)
            date_loc[r["date"]] = r["loc"]
    dvals, n_items = {}, 0
    for dt in sorted(by_d):
        arr = by_d[dt]
        if len(arr) < min_n:
            continue
        rho = spearman_py([a[0] for a in arr], [a[1] for a in arr])
        if rho is not None:
            dvals[dt] = rho
            n_items += len(arr)
    if spec == "G2":
        by_l = defaultdict(list)
        for dt, v in dvals.items():
            if date_loc.get(dt):
                by_l[date_loc[dt]].append(v)
        dvals = {k: sum(vs) / len(vs) for k, vs in by_l.items()}
    vals = [dvals[k] for k in sorted(dvals)]
    return len(vals), n_items, (sum(vals) / len(vals) if vals else None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, required=True)
    ap.add_argument("--score-json", type=Path, required=True)
    args = ap.parse_args()
    rows = []
    with (args.data_dir / "pacific_coda_data.csv").open("r", encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            clan = (r.get("clan_name") or "").strip()
            dt = (r.get("date") or "").strip()
            loc = (r.get("loc") or "").strip()
            if clan not in CLANS or not dt:
                continue
            icis = [v for k in range(1, 26) if (v := pfloat(r.get(f"ICI{k}"))) is not None and v > 0]
            if len(icis) >= 3:
                rows.append({"date": dt, "loc": loc, "clan": clan, "icis": icis, "dur": sum(icis)})
    scored = json.loads(args.score_json.read_text(encoding="utf-8"))["results"]
    max_diff = 0.0
    for spec in ("P1", "G1", "G2", "G3", "G4"):
        u, it, m = eval_spec_py(rows, spec)
        s = scored[spec]
        assert u == s["units"], f"{spec} units: {u} vs {s['units']}"
        assert it == s["items"], f"{spec} items: {it} vs {s['items']}"
        if m is not None and s["mean_stat"] is not None:
            max_diff = max(max_diff, abs(m - s["mean_stat"]))
    assert max_diff < 1e-12, f"max_diff too large: {max_diff}"
    print(f"CHECK_PASS max_diff={max_diff:.3e}")


if __name__ == "__main__":
    main()
