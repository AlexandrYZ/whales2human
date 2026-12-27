#!/usr/bin/env python3
"""Independent Python 3 stdlib verifier for T04 (zero imports from pipeline.py or score.py).

Recomputes 4-half counts, 2-half compatibility counts, PR #3794 motion bounds via 42-digit
Decimal arithmetic, exhaustive cross-week decoys, Fisher exact p-values, noise controls,
direct-only seabed audits, and Stratum C exchange comparisons directly from raw TSV outputs.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import sys
from decimal import Decimal, getcontext

getcontext().prec = 42
D = Decimal
EPS = D("0.000001")
C = D("1500")
M = D("1.5")
Q_MIN = D("2")
Q_DIR = D("1.5")
TOL = D("0.15")
LOW = D("3.74")
EDGE_LO = D("2.24")
EDGE_HI = D("9.96")
SHIFT_TOL = D("0.50")
BRIDGE_DIFF = D("0.30")


def dec(row: dict, col: str) -> Decimal | None:
    s = row.get(col, "")
    if not s:
        return None
    v = D(s)
    return v if v.is_finite() else None


def grad(lag_m: Decimal, depth_m: Decimal) -> Decimal:
    x = lag_m / (D(2) * depth_m)
    return x / (D(1) - x * x).sqrt()


def pair_bound(ld: Decimal, le: Decimal, H: Decimal, h: Decimal, T: Decimal, S: Decimal, W: Decimal, stress: bool) -> tuple[bool, bool, Decimal, Decimal] | None:
    V = D(20) if stress else D(10)
    tol = D("0.50") if stress else D("0.25")
    pad = D("2.01") if stress else D("0.01")
    a = M * (ld - tol)
    b = M * (le + tol)
    s0 = M * (S - D(1))
    s1 = M * max(D(0), S - W - D(1))
    if not (D(0) <= a < D(2) * h and D(0) <= b < D(2) * h and D(0) <= s1 <= s0 < D(2) * H):
        return None
    A, B, P, Q = grad(a, h), grad(b, h), grad(s0, H), grad(s1, H)
    U = H + h
    L = V * C * (T + pad) / (C - V)
    u = (D(1) + A * A).sqrt()
    v = (D(1) + B * B).sqrt()
    upper = (U + L * u) / (P + A)
    lo = U - b / D(2) - L * v
    med = lo - max(D(0), B - P) * upper > EPS
    near = U / (A + Q)
    far = (U - b / D(2)) / (B - Q) if B > Q else D("Infinity")
    need = max(D(0), far - near)
    rng = med or (need > L + EPS)
    return med, rng, need, L


def check_t3794(row: dict, h_override: Decimal | None, stress: bool) -> dict:
    H = D(row["z_h_m"])
    h = h_override if h_override is not None else D(row["h_bot_m"])
    T = D(row["dur_s"])
    S = D(row["dt_med_ms"])
    W = D(row["dt_drift_ms"])
    d1, d2, e1, e2 = (dec(row, f"{k}_ipi_ms") for k in ("d1", "d2", "e1", "e2"))
    qd1, qd2, qe1, qe2 = (dec(row, f"{k}_q") or D(0) for k in ("d1", "d2", "e1", "e2"))
    o1 = min(qd1, qe2) if (d1 is not None and e2 is not None) else D(-1)
    o2 = min(qd2, qe1) if (d2 is not None and e1 is not None) else D(-1)
    ld, le = (d1, e2) if o1 >= o2 else (d2, e1)
    if ld is None or le is None:
        return {"abstain": True, "median": False, "range": False, "union_same_half": False}
    main = pair_bound(ld, le, H, h, T, S, W, stress)
    if main is None:
        return {"abstain": True, "median": False, "range": False, "union_same_half": False}
    med, rng, _need, L = main
    same = D(0)
    for li, qi, lj, qj in ((d1, qd1, e1, qe1), (d2, qd2, e2, qe2)):
        if li is not None and lj is not None and min(qi, qj) >= Q_MIN:
            sh = pair_bound(li, lj, H, h, T, S, W, stress)
            if sh is not None:
                same += sh[2]
    return {"abstain": False, "median": med, "range": rng, "union_same_half": rng or same > L + EPS}


def shifted(row: dict) -> bool:
    bs = dec(row, "bot_shift_pred_ms") or D(0)
    for dk, ek, sqk in (("d1", "e1", "e1_shift_d1_q"), ("d2", "e2", "e2_shift_d2_q")):
        dv, ev = dec(row, f"{dk}_ipi_ms"), dec(row, f"{ek}_ipi_ms")
        if dv is not None and ev is not None and abs(ev - (dv + bs)) <= SHIFT_TOL and abs(ev - dv) > TOL:
            return True
    sh_max = max(dec(row, "e1_shift_d1_q") or D(0), dec(row, "e2_shift_d2_q") or D(0))
    eq_max = max(dec(row, "e1_q") or D(0), dec(row, "e2_q") or D(0))
    return sh_max >= Q_MIN and sh_max > eq_max


def fisher_exact(k1: int, n1: int, k2: int, n2: int) -> float:
    n, k = n1 + n2, k1 + k2
    def lc(a: int, b: int) -> float:
        return math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)
    den = lc(n, n1)
    return min(1.0, sum(math.exp(lc(k, x) + lc(n - k, n1 - x) - den) for x in range(max(0, k1), min(n1, k) + 1)))


def verify_group(rows: list[dict], low_only: bool) -> dict:
    clr = []
    for r in rows:
        vs = [dec(r, f"{k}_ipi_ms") for k in ("d1", "d2", "e1", "e2")]
        qs = [dec(r, f"{k}_q") or D(0) for k in ("d1", "d2", "e1", "e2")]
        if any(v is None for v in vs) or min(qs) < Q_MIN:
            continue
        dvs = [v for v in vs if v is not None]
        if not all(EDGE_LO < v < EDGE_HI for v in dvs):
            continue
        if (low_only and max(dvs) >= LOW) or ((not low_only) and max(dvs) < LOW):
            continue
        clr.append((r, dvs))
    mt = [(r, vs) for r, vs in clr if max(vs) - min(vs) <= TOL]
    dec_n = dec_h = 0
    for r1, v1 in clr:
        for r2, v2 in clr:
            if r1["iso_week"] == r2["iso_week"]:
                continue
            comb = [v1[0], v1[1], v2[2], v2[3]]
            if (low_only and max(comb) >= LOW) or ((not low_only) and max(comb) < LOW):
                continue
            dec_n += 1
            if max(comb) - min(comb) <= TOL:
                dec_h += 1
    c2_n = c2_h = 0
    for r in rows:
        offers = []
        for dk, ek in (("d1", "e2"), ("d2", "e1")):
            dv, ev = dec(r, f"{dk}_ipi_ms"), dec(r, f"{ek}_ipi_ms")
            if dv is not None and ev is not None:
                offers.append((min(dec(r, f"{dk}_q") or D(0), dec(r, f"{ek}_q") or D(0)), dv, ev))
        if not offers:
            continue
        qb, dv, ev = max(offers, key=lambda x: x[0])
        if qb < Q_MIN or not (EDGE_LO < dv < EDGE_HI and EDGE_LO < ev < EDGE_HI):
            continue
        if (low_only and max(dv, ev) >= LOW) or ((not low_only) and max(dv, ev) < LOW):
            continue
        c2_n += 1
        if abs(dv - ev) <= TOL:
            c2_h += 1
    nom = [check_t3794(r, None, False) for r, _ in mt]
    h20 = [check_t3794(r, D(20), False) for r, _ in mt]
    st = [check_t3794(r, None, True) for r, _ in mt]
    return {
        "n_clear_4h": len(clr),
        "n_match_4h": len(mt),
        "decoy_hit": dec_h,
        "decoy_n": dec_n,
        "fisher_p": round(fisher_exact(len(mt), len(clr), dec_h, dec_n), 8) if clr and dec_n else None,
        "t3794_nom_median_excl": sum(1 for x in nom if x["median"]),
        "t3794_nom_range_excl": sum(1 for x in nom if x["range"]),
        "t3794_nom_union_excl": sum(1 for x in nom if x["union_same_half"]),
        "t3794_nom_abstain": sum(1 for x in nom if x["abstain"]),
        "t3794_h20_union_excl": sum(1 for x in h20 if x["union_same_half"]),
        "t3794_stress_union_excl": sum(1 for x in st if x["union_same_half"]),
        "echo_prefers_shifted": sum(1 for r, _ in mt if shifted(r)),
        "compat_2h_clear": c2_n,
        "compat_2h_match": c2_h,
        "n_dates": len({r["date_utc"] for r, _ in clr}),
        "n_deployments": len({r["deployment"] for r, _ in clr}),
    }


def verify_noise(rows: list[dict]) -> dict:
    clr = mt = low_mt = 0
    for r in rows:
        vs = [dec(r, f"noise_{k}_ms") for k in ("d1", "d2", "e1", "e2")]
        qs = [dec(r, f"noise_{k}_q") or D(0) for k in ("d1", "d2", "e1", "e2")]
        if any(v is None for v in vs) or min(qs) < Q_MIN:
            continue
        dvs = [v for v in vs if v is not None]
        if not all(EDGE_LO < v < EDGE_HI for v in dvs):
            continue
        clr += 1
        if max(dvs) - min(dvs) <= TOL:
            mt += 1
            if max(dvs) < LOW:
                low_mt += 1
    return {"clear_4h": clr, "match_4h": mt, "low_match_4h": low_mt}


def verify_bridge(rows: list[dict]) -> dict:
    by_ex: dict[str, list[dict]] = {}
    for r in rows:
        by_ex.setdefault(r["exchange_id"], []).append(r)
    out = {}
    for ex_id, grp in sorted(by_ex.items()):
        ver = []
        for r in grp:
            if r.get("error"):
                continue
            di, ei = dec(r, "dir_ipi_ms"), dec(r, "echo_ipi_ms")
            dq, eq = dec(r, "dir_q") or D(0), dec(r, "echo_q") or D(0)
            if di is not None and ei is not None and min(dq, eq) >= Q_MIN and EDGE_LO < di < EDGE_HI and EDGE_LO < ei < EDGE_HI and abs(di - ei) <= TOL:
                ver.append((di + ei) / D(2))
        d_p = sum(1 for i in range(len(ver)) for j in range(i + 1, len(ver)) if abs(ver[i] - ver[j]) >= BRIDGE_DIFF)
        m_p = sum(1 for i in range(len(ver)) for j in range(i + 1, len(ver)) if abs(ver[i] - ver[j]) <= TOL)
        out[ex_id] = {"n_calls": len(grp), "n_verified_dual": len(ver), "distinct_pairs_ge_030": d_p, "matching_pairs_le_015": m_p}
    return out


def verify_against_summary(tracks_path: pathlib.Path, bridge_path: pathlib.Path | None, expected: dict) -> list[str]:
    with tracks_path.open(newline="") as f:
        tracks = list(csv.DictReader(f, delimiter="\t"))
    bridge = []
    if bridge_path is not None and bridge_path.is_file():
        with bridge_path.open(newline="") as f:
            bridge = list(csv.DictReader(f, delimiter="\t"))

    checks = {
        "stratum_a_social_low": verify_group([r for r in tracks if r["stratum"] == "A" and r["track_class"] == "social"], True),
        "stratum_a_social_high": verify_group([r for r in tracks if r["stratum"] == "A" and r["track_class"] == "social"], False),
        "stratum_ab_social_low": verify_group([r for r in tracks if r["stratum"] in ("A", "B") and r["track_class"] == "social"], True),
        "stratum_ab_social_high": verify_group([r for r in tracks if r["stratum"] in ("A", "B") and r["track_class"] == "social"], False),
        "stratum_ab_foraging_high": verify_group([r for r in tracks if r["stratum"] in ("A", "B") and r["track_class"] == "foraging"], False),
        "stratum_ab_foraging_low": verify_group([r for r in tracks if r["stratum"] in ("A", "B") and r["track_class"] == "foraging"], True),
        "noise_a_social": verify_noise([r for r in tracks if r["stratum"] == "A" and r["track_class"] == "social"]),
        "noise_ab_social": verify_noise([r for r in tracks if r["stratum"] in ("A", "B") and r["track_class"] == "social"]),
    }
    mismatches: list[str] = []
    for sec, got in checks.items():
        exp = expected[sec]
        for k, v in got.items():
            ev = exp.get(k)
            if isinstance(v, float) and isinstance(ev, float):
                if abs(v - ev) > 1e-7:
                    mismatches.append(f"{sec}.{k}: check={v} score={ev}")
            elif v != ev:
                mismatches.append(f"{sec}.{k}: check={v} score={ev}")

    br_got = verify_bridge(bridge)
    for ex_id, got in br_got.items():
        exp = expected["stratum_c_bridge"].get(ex_id, {})
        for k, v in got.items():
            if v != exp.get(k):
                mismatches.append(f"bridge.{ex_id}.{k}: check={v} score={exp.get(k)}")
    return mismatches


def main() -> int:
    if len(sys.argv) not in (3, 4):
        raise SystemExit("Usage: check.py <tracks.tsv> <score_output.json> [bridge_calls.tsv]")
    tracks_path = pathlib.Path(sys.argv[1])
    expected = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
    bridge_path = pathlib.Path(sys.argv[3]) if len(sys.argv) == 4 else None
    mismatches = verify_against_summary(tracks_path, bridge_path, expected)
    if mismatches:
        print("CHECK FAIL:")
        for m in mismatches:
            print("  -", m)
        return 1
    print("CHECK PASS (0 mismatches)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
