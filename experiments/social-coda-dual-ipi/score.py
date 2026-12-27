#!/usr/bin/env python3
"""Score T04 (Track B.2) outputs: 4-disjoint-half agreement, T-3412 2-half compatibility,
T-3794 moving-bottom G(d,R,r) exclusion, @crimeacs seabed-shift audit, exhaustive cross-week
decoys, noise controls, and Stratum C T-2994 exchange comparisons.
"""
from __future__ import annotations

import csv
import json
import math
import pathlib
import sys
from collections import Counter

Q_PRIMARY = 2.0
Q_DIRECT_AUDIT = 1.5
MATCH_TOL_MS = 0.15
LOW_CUT_MS = 3.74
EDGE_LO_MS = 2.24
EDGE_HI_MS = 9.96
SEABED_SHIFT_TOL_MS = 0.50
BRIDGE_DIFF_MS = 0.30
C_WATER = 1500.0
M_PER_MS = C_WATER / 1000.0
EPS = 1e-6


def _f(row: dict, key: str) -> float | None:
    val = row.get(key, "")
    if val in ("", None):
        return None
    v = float(val)
    return v if math.isfinite(v) else None


def _slope(d: float, radius: float) -> float:
    return d / math.sqrt(4.0 * radius * radius - d * d)


def _pair_motion_limits(
    lag_d: float, lag_e: float, z_h: float, h_bot: float, dur_s: float,
    dt_med_ms: float, dt_drift_ms: float, v_max: float, tol_ms: float, pad_s: float,
) -> tuple[bool, bool, float, float] | None:
    """PR #3794 G(d, R, r) Lipschitz necessary bounds for a single-pulse moving bottom bounce.

    Returns (median_rejected, both_in_range_rejected, radial_need_m, budget_m), or None on abstain.
    """
    a = M_PER_MS * (lag_d - tol_ms)
    b = M_PER_MS * (lag_e + tol_ms)
    s0 = M_PER_MS * (dt_med_ms - 1.0)
    s1 = M_PER_MS * max(0.0, dt_med_ms - dt_drift_ms - 1.0)
    if not (0.0 <= a < 2.0 * h_bot and 0.0 <= b < 2.0 * h_bot and 0.0 <= s1 <= s0 < 2.0 * z_h):
        return None
    A = _slope(a, h_bot)
    B = _slope(b, h_bot)
    P = _slope(s0, z_h)
    Q = _slope(s1, z_h)
    U = z_h + h_bot
    u = math.hypot(1.0, A)
    v = math.hypot(1.0, B)
    factor = max(0.0, B - P) / (A + P)
    budget = v_max * (dur_s + pad_s) / (1.0 - v_max / C_WATER)
    lower = (U - b / 2.0 - factor * U) / (v + u * factor)
    med_rej = (lower - budget) * (v + u * factor) > EPS
    radial = (U - b / 2.0) / (B - Q) - U / (A + Q) if B > Q else math.inf
    both_rej = med_rej or (radial - budget > EPS)
    return med_rej, both_rej, max(0.0, radial), budget


def t3794_verdict(row: dict, h_bot_override: float | None = None, stress: bool = False) -> dict:
    """Evaluate PR #3794 median, range, and same-half-union exclusions for one track."""
    v_max, tol_ms, pad_s = (20.0, 0.50, 2.01) if stress else (10.0, 0.25, 0.01)
    z_h = float(row["z_h_m"])
    h_bot = float(h_bot_override if h_bot_override is not None else row["h_bot_m"])
    dur_s = float(row["dur_s"])
    dt_med = float(row["dt_med_ms"])
    dt_drift = float(row["dt_drift_ms"])
    d1, d2, e1, e2 = (_f(row, f"{k}_ipi_ms") for k in ("d1", "d2", "e1", "e2"))
    qd1, qd2, qe1, qe2 = (_f(row, f"{k}_q") or 0.0 for k in ("d1", "d2", "e1", "e2"))
    # Choose cross-half orientation identically to T-3412 (ties -> D1-E2)
    o1 = min(qd1, qe2) if (d1 is not None and e2 is not None) else -1.0
    o2 = min(qd2, qe1) if (d2 is not None and e1 is not None) else -1.0
    ld, le = (d1, e2) if o1 >= o2 else (d2, e1)
    if ld is None or le is None:
        return {"abstain": True, "median": False, "range": False, "union_same_half": False}
    main = _pair_motion_limits(ld, le, z_h, h_bot, dur_s, dt_med, dt_drift, v_max, tol_ms, pad_s)
    if main is None:
        return {"abstain": True, "median": False, "range": False, "union_same_half": False}
    med_rej, both_rej, _rad, budget = main
    same_sum = 0.0
    for li, qi, lj, qj in ((d1, qd1, e1, qe1), (d2, qd2, e2, qe2)):
        if li is not None and lj is not None and min(qi, qj) >= Q_PRIMARY:
            sh = _pair_motion_limits(li, lj, z_h, h_bot, dur_s, dt_med, dt_drift, v_max, tol_ms, pad_s)
            if sh is not None:
                same_sum += sh[2]
    return {
        "abstain": False,
        "median": med_rej,
        "range": both_rej,
        "union_same_half": both_rej or (same_sum > budget + EPS),
    }


def _non_edge(lags: list[float]) -> bool:
    return all(EDGE_LO_MS < v < EDGE_HI_MS for v in lags)


def fisher_one_sided(k1: int, n1: int, k2: int, n2: int) -> float:
    """Exact one-sided Fisher p-value P(X >= k1) via log-factorials."""
    n = n1 + n2
    k = k1 + k2
    if n1 == 0 or n2 == 0:
        return 1.0
    def log_comb(a: int, b: int) -> float:
        return math.lgamma(a + 1) - math.lgamma(b + 1) - math.lgamma(a - b + 1)
    denom = log_comb(n, n1)
    lo = max(k1, 0)
    hi = min(n1, k)
    return min(1.0, sum(math.exp(log_comb(k, x) + log_comb(n - k, n1 - x) - denom) for x in range(lo, hi + 1)))


def echo_prefers_shifted(row: dict) -> bool:
    sh1 = _f(row, "e1_shift_d1_q") or 0.0
    sh2 = _f(row, "e2_shift_d2_q") or 0.0
    d1, d2 = _f(row, "d1_ipi_ms"), _f(row, "d2_ipi_ms")
    e1, e2 = _f(row, "e1_ipi_ms"), _f(row, "e2_ipi_ms")
    bs = _f(row, "bot_shift_pred_ms") or 0.0
    if d1 is not None and e1 is not None and abs(e1 - (d1 + bs)) <= SEABED_SHIFT_TOL_MS and abs(e1 - d1) > MATCH_TOL_MS:
        return True
    if d2 is not None and e2 is not None and abs(e2 - (d2 + bs)) <= SEABED_SHIFT_TOL_MS and abs(e2 - d2) > MATCH_TOL_MS:
        return True
    return max(sh1, sh2) >= Q_PRIMARY and max(sh1, sh2) > max(_f(row, "e1_q") or 0.0, _f(row, "e2_q") or 0.0)


def summarize_group(rows: list[dict], low_only: bool) -> dict:
    clear_4h = []
    for r in rows:
        vals = [_f(r, f"{k}_ipi_ms") for k in ("d1", "d2", "e1", "e2")]
        qs = [_f(r, f"{k}_q") or 0.0 for k in ("d1", "d2", "e1", "e2")]
        if any(v is None for v in vals) or min(qs) < Q_PRIMARY:
            continue
        fvals = [float(v) for v in vals if v is not None]
        if not _non_edge(fvals):
            continue
        if low_only and max(fvals) >= LOW_CUT_MS:
            continue
        if (not low_only) and max(fvals) < LOW_CUT_MS:
            continue
        clear_4h.append((r, fvals))

    matched = [(r, vs) for r, vs in clear_4h if (max(vs) - min(vs)) <= MATCH_TOL_MS]
    dates = sorted({r["date_utc"] for r, _ in clear_4h})
    weeks = sorted({r["iso_week"] for r, _ in clear_4h})
    deps = sorted({r["deployment"] for r, _ in clear_4h})
    m_dates = sorted({r["date_utc"] for r, _ in matched})
    m_deps = sorted({r["deployment"] for r, _ in matched})

    t3794_nom = [t3794_verdict(r, stress=False) for r, _ in matched]
    t3794_str = [t3794_verdict(r, stress=True) for r, _ in matched]
    t3794_h20 = [t3794_verdict(r, h_bot_override=20.0, stress=False) for r, _ in matched]
    p2_ok = sum(
        1 for r, _ in matched
        if max(_f(r, "d1_p2_ratio") or 0.0, _f(r, "d2_p2_ratio") or 0.0) >= 2.0
        and max(_f(r, "e1_p2_ratio") or 0.0, _f(r, "e2_p2_ratio") or 0.0) >= 2.0
    )
    shift_flagged = sum(1 for r, _ in matched if echo_prefers_shifted(r))

    # Leave-one-out on dates & deployments
    def loo_range(key: str) -> list[float] | None:
        groups = sorted({r[key] for r, _ in clear_4h})
        if len(groups) < 2:
            return None
        rates = []
        for g in groups:
            sub = [(r, vs) for r, vs in clear_4h if r[key] != g]
            if sub:
                rates.append(sum(1 for _r, vs in sub if max(vs) - min(vs) <= MATCH_TOL_MS) / float(len(sub)))
        return [round(min(rates), 4), round(max(rates), 4)]

    # Exhaustive cross-week decoy within the same group
    decoy_n = 0
    decoy_hit = 0
    for r1, v1 in clear_4h:
        for r2, v2 in clear_4h:
            if r1["iso_week"] == r2["iso_week"]:
                continue
            comb = [v1[0], v1[1], v2[2], v2[3]]
            if low_only and max(comb) >= LOW_CUT_MS:
                continue
            if (not low_only) and max(comb) < LOW_CUT_MS:
                continue
            decoy_n += 1
            if max(comb) - min(comb) <= MATCH_TOL_MS:
                decoy_hit += 1

    # Also compute exact T-3412-compatible 2-half readout (sorted strictly by max < 3.74 ms)
    c2_n = 0
    c2_hit = 0
    for r in rows:
        offers = []
        for dk, ek in (("d1", "e2"), ("d2", "e1")):
            dv, ev = _f(r, f"{dk}_ipi_ms"), _f(r, f"{ek}_ipi_ms")
            dq, eq = _f(r, f"{dk}_q") or 0.0, _f(r, f"{ek}_q") or 0.0
            if dv is not None and ev is not None:
                offers.append((min(dq, eq), dv, ev))
        if not offers:
            continue
        q_best, dv, ev = max(offers, key=lambda x: x[0])
        if q_best < Q_PRIMARY or not _non_edge([dv, ev]):
            continue
        if low_only and max(dv, ev) >= LOW_CUT_MS:
            continue
        if (not low_only) and max(dv, ev) < LOW_CUT_MS:
            continue
        c2_n += 1
        if abs(dv - ev) <= MATCH_TOL_MS:
            c2_hit += 1

    n_clear = len(clear_4h)
    n_match = len(matched)
    rate = (n_match / float(n_clear)) if n_clear else 0.0
    decoy_rate = (decoy_hit / float(decoy_n)) if decoy_n else 0.0
    return {
        "n_clear_4h": n_clear,
        "n_match_4h": n_match,
        "rate_4h": round(rate, 6),
        "n_dates": len(dates),
        "n_weeks": len(weeks),
        "n_deployments": len(deps),
        "n_match_dates": len(m_dates),
        "n_match_deployments": len(m_deps),
        "loo_date": loo_range("date_utc"),
        "loo_deployment": loo_range("deployment"),
        "decoy_hit": decoy_hit,
        "decoy_n": decoy_n,
        "decoy_rate": round(decoy_rate, 6),
        "excess_pp": round((rate - decoy_rate) * 100.0, 2) if n_clear and decoy_n else None,
        "fisher_p": round(fisher_one_sided(n_match, n_clear, decoy_hit, decoy_n), 8) if n_clear and decoy_n else None,
        "t3794_nom_median_excl": sum(1 for x in t3794_nom if x["median"]),
        "t3794_nom_range_excl": sum(1 for x in t3794_nom if x["range"]),
        "t3794_nom_union_excl": sum(1 for x in t3794_nom if x["union_same_half"]),
        "t3794_nom_abstain": sum(1 for x in t3794_nom if x["abstain"]),
        "t3794_h20_union_excl": sum(1 for x in t3794_h20 if x["union_same_half"]),
        "t3794_stress_union_excl": sum(1 for x in t3794_str if x["union_same_half"]),
        "p2_both_ge2": p2_ok,
        "echo_prefers_shifted": shift_flagged,
        "compat_2h_clear": c2_n,
        "compat_2h_match": c2_hit,
    }


def noise_control_summary(rows: list[dict]) -> dict:
    clear_4h = 0
    match_4h = 0
    low_match_4h = 0
    for r in rows:
        vals = [_f(r, f"noise_{k}_ms") for k in ("d1", "d2", "e1", "e2")]
        qs = [_f(r, f"noise_{k}_q") or 0.0 for k in ("d1", "d2", "e1", "e2")]
        if any(v is None for v in vals) or min(qs) < Q_PRIMARY:
            continue
        fvals = [float(v) for v in vals if v is not None]
        if not _non_edge(fvals):
            continue
        clear_4h += 1
        if max(fvals) - min(fvals) <= MATCH_TOL_MS:
            match_4h += 1
            if max(fvals) < LOW_CUT_MS:
                low_match_4h += 1
    return {"clear_4h": clear_4h, "match_4h": match_4h, "low_match_4h": low_match_4h}


def direct_only_audit(rows: list[dict]) -> dict:
    pairs = 0
    echo_clear = 0
    echo_agrees = 0
    echo_shifted = 0
    for r in rows:
        d1, d2 = _f(r, "d1_ipi_ms"), _f(r, "d2_ipi_ms")
        qd1, qd2 = _f(r, "d1_q") or 0.0, _f(r, "d2_q") or 0.0
        if d1 is None or d2 is None or min(qd1, qd2) < Q_DIRECT_AUDIT:
            continue
        if max(d1, d2) >= LOW_CUT_MS or not _non_edge([d1, d2]) or abs(d1 - d2) > MATCH_TOL_MS:
            continue
        pairs += 1
        d_mid = 0.5 * (d1 + d2)
        bs = _f(r, "bot_shift_pred_ms") or 0.0
        es = [(float(v), _f(r, f"{k}_q") or 0.0) for k in ("e1", "e2") if (v := _f(r, f"{k}_ipi_ms")) is not None]
        clr = [(v, q) for v, q in es if q >= Q_DIRECT_AUDIT]
        if clr:
            echo_clear += 1
            if any(abs(v - d_mid) <= MATCH_TOL_MS for v, _ in clr):
                echo_agrees += 1
            elif any(abs(v - (d_mid + bs)) <= SEABED_SHIFT_TOL_MS for v, _ in clr):
                echo_shifted += 1
    return {"direct_low_pairs": pairs, "with_clear_echo": echo_clear, "echo_agrees": echo_agrees, "echo_shifted": echo_shifted}


def decide_verdict(stats: dict, noise: dict) -> str:
    n = stats["n_clear_4h"]
    m = stats["n_match_4h"]
    if n < 10 or stats["n_dates"] < 4:
        return "UNDERPOWERED"
    rate = stats["rate_4h"]
    if rate < 0.50 or (m > 0 and stats["echo_prefers_shifted"] / float(m) > 0.50):
        return "REFUTED"
    noise_ok = noise["low_match_4h"] == 0 and (noise["clear_4h"] == 0 or noise["match_4h"] / float(noise["clear_4h"]) <= 0.05)
    t3794_ok = m > 0 and (stats["t3794_nom_union_excl"] / float(m)) >= 0.75 and stats["echo_prefers_shifted"] == 0
    decoy_ok = stats["decoy_n"] > 0 and stats["excess_pp"] >= 25.0 and stats["fisher_p"] <= 0.01
    if stats["n_deployments"] >= 2 and rate >= 0.75 and decoy_ok and t3794_ok and noise_ok:
        return "CONFIRMED"
    return "UNDECIDED"


def summarize_bridge(rows: list[dict]) -> dict:
    by_ex: dict[str, list[dict]] = {}
    for r in rows:
        by_ex.setdefault(r["exchange_id"], []).append(r)
    exchanges: dict[str, dict] = {}
    for ex_id, grp in sorted(by_ex.items()):
        verified = []
        for r in grp:
            if r.get("error"):
                continue
            di, ei = _f(r, "dir_ipi_ms"), _f(r, "echo_ipi_ms")
            dq, eq = _f(r, "dir_q") or 0.0, _f(r, "echo_q") or 0.0
            if di is not None and ei is not None and min(dq, eq) >= Q_PRIMARY and _non_edge([di, ei]) and abs(di - ei) <= MATCH_TOL_MS:
                verified.append((float(r["call_start_s"]), 0.5 * (di + ei)))
        distinct_pairs = 0
        matching_pairs = 0
        for i in range(len(verified)):
            for j in range(i + 1, len(verified)):
                diff = abs(verified[i][1] - verified[j][1])
                if diff >= BRIDGE_DIFF_MS:
                    distinct_pairs += 1
                elif diff <= MATCH_TOL_MS:
                    matching_pairs += 1
        exchanges[ex_id] = {
            "n_calls": len(grp),
            "n_verified_dual": len(verified),
            "verified_calls": [{"call_start_s": t, "ipi_ms": round(v, 3)} for t, v in verified],
            "distinct_pairs_ge_030": distinct_pairs,
            "matching_pairs_le_015": matching_pairs,
        }
    return exchanges


def score_files(tracks_path: pathlib.Path, bridge_path: pathlib.Path | None = None) -> dict:
    with tracks_path.open(newline="") as f:
        tracks = list(csv.DictReader(f, delimiter="\t"))
    bridge = []
    if bridge_path is not None and bridge_path.is_file():
        with bridge_path.open(newline="") as f:
            bridge = list(csv.DictReader(f, delimiter="\t"))

    class_counts = dict(sorted(Counter((r["stratum"], r["track_class"]) for r in tracks).items()))
    out_classes = {f"{s}:{c}": n for (s, c), n in class_counts.items()}

    stratum_a_social = [r for r in tracks if r["stratum"] == "A" and r["track_class"] == "social"]
    stratum_ab_social = [r for r in tracks if r["stratum"] in ("A", "B") and r["track_class"] == "social"]
    stratum_ab_foraging = [r for r in tracks if r["stratum"] in ("A", "B") and r["track_class"] == "foraging"]
    stratum_ab_all = [r for r in tracks if r["stratum"] in ("A", "B")]

    a_low = summarize_group(stratum_a_social, low_only=True)
    ab_low = summarize_group(stratum_ab_social, low_only=True)
    noise_a = noise_control_summary(stratum_a_social)
    noise_ab = noise_control_summary(stratum_ab_social)
    return {
        "n_tracks_total": len(tracks),
        "class_counts": out_classes,
        "stratum_a_social_low": a_low,
        "stratum_a_social_high": summarize_group(stratum_a_social, low_only=False),
        "stratum_a_verdict": decide_verdict(a_low, noise_a),
        "stratum_ab_social_low": ab_low,
        "stratum_ab_social_high": summarize_group(stratum_ab_social, low_only=False),
        "stratum_ab_verdict": decide_verdict(ab_low, noise_ab),
        "stratum_ab_foraging_high": summarize_group(stratum_ab_foraging, low_only=False),
        "stratum_ab_foraging_low": summarize_group(stratum_ab_foraging, low_only=True),
        "stratum_ab_all_low": summarize_group(stratum_ab_all, low_only=True),
        "noise_a_social": noise_a,
        "noise_ab_social": noise_ab,
        "direct_only_ab": direct_only_audit(stratum_ab_all),
        "stratum_c_bridge": summarize_bridge(bridge),
    }


def main() -> int:
    if len(sys.argv) not in (2, 3):
        raise SystemExit("Usage: score.py <tracks.tsv> [bridge_calls.tsv]")
    tracks_path = pathlib.Path(sys.argv[1])
    bridge_path = pathlib.Path(sys.argv[2]) if len(sys.argv) == 3 else None
    print(json.dumps(score_files(tracks_path, bridge_path), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
