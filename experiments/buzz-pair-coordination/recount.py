"""Independent clean-room recount of experiments/buzz-pair-coordination/plan.md.

Written solely from plan.md without importing analyze.py. Uses independent
data structures (Decimal parsing, direct hierarchical aggregation inside every
Monte Carlo replicate, bitmask sign-flip enumeration) and checks exact agreement
against experiments/buzz-pair-coordination/summary.txt.

Run from repository root:
    python3 -I experiments/buzz-pair-coordination/recount.py
"""
from __future__ import annotations

import csv
import hashlib
import math
import random
import re
from collections import defaultdict
from datetime import date
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUMMARY_PATH = Path(__file__).resolve().parent / "summary.txt"

SHA_SPEC = {
    "experiments/turn-to-hunter/minutes.csv": "4aace657af55a490e94b0aa9767f7eb5203352ba5b83f72771f0da766f43cad3",
    "experiments/whale-minutes/days.csv": "9a61e5c85bd87e064be5030c5e51b713e939624bb27d5ac643f7237a7854d308",
    "tools/known-faults.csv": "ed537ed2999cc279830cafca421fe6d26ceda0210f13296c2ba57771d68d4049",
}
BLAKE = {"BLE2018-384", "BLE2019-705"}


def sha256_file(rel: str) -> str:
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()


def to_frac(raw: str) -> Fraction:
    d = Decimal(raw.strip())
    if not d.is_finite():
        raise ValueError(f"Non-finite decimal: {raw!r}")
    return Fraction(d)


def ang_sep(b1: Fraction, b2: Fraction) -> Fraction:
    diff = abs(b1 - b2) % 360
    return diff if diff <= 180 else 360 - diff


def stretch_labels(all_dates: set[str], max_gap: int) -> dict[str, str]:
    ordered = sorted(all_dates)
    out: dict[str, str] = {}
    anchor = ordered[0]
    out[anchor] = anchor
    for prev_s, cur_s in zip(ordered, ordered[1:]):
        if (date.fromisoformat(cur_s) - date.fromisoformat(prev_s)).days > max_gap:
            anchor = cur_s
        out[cur_s] = anchor
    return out


def avg_frac(xs: list[Fraction]) -> Fraction:
    return sum(xs, Fraction(0)) / len(xs)


def quantile_linear(vals: list[float], q: float) -> float:
    s = sorted(vals)
    idx = q * (len(s) - 1)
    lo = int(math.floor(idx))
    hi = int(math.ceil(idx))
    return s[lo] + (idx - lo) * (s[hi] - s[lo])


def sign_flip_bitmask(diffs: list[Fraction]) -> tuple[Fraction, Fraction]:
    n = len(diffs)
    obs = sum(diffs, Fraction(0))
    abs_obs = abs(obs)
    c1 = 0
    c2 = 0
    for mask in range(1 << n):
        tot = Fraction(0)
        for bit in range(n):
            tot += diffs[bit] if ((mask >> bit) & 1) else -diffs[bit]
        if tot >= obs:
            c1 += 1
        if abs(tot) >= abs_obs:
            c2 += 1
    return Fraction(c1, 1 << n), Fraction(c2, 1 << n)


def boot_ci_frac(diffs: list[Fraction], seed: int, reps: int = 10_000) -> tuple[float, float]:
    rng = random.Random(seed)
    n = len(diffs)
    fl = [float(x) for x in diffs]
    # Use scaled exact integers for exact agreement with plan specification
    lcm_d = 1
    for x in diffs:
        lcm_d = math.lcm(lcm_d, x.denominator)
    ints = [int(x * lcm_d) for x in diffs]
    denom = float(n * lcm_d)
    draws = [sum(ints[rng.randrange(n)] for _ in range(n)) / denom for _ in range(reps)]
    _ = fl
    return quantile_linear(draws, 0.025), quantile_linear(draws, 0.975)


def hierarchical_means(
    rows: list[dict],
    min_sep: Fraction,
    smap: dict[str, str],
    scorer,
    drop_zero_delta: bool = False,
) -> tuple[dict[str, Fraction], int, int]:
    events: dict[tuple, list[dict]] = defaultdict(list)
    for r in rows:
        events[r["ekey"]].append(r)
    by_day: dict[str, list[Fraction]] = defaultdict(list)
    ev_cnt = 0
    pair_cnt = 0
    for ekey, erows in events.items():
        erows.sort(key=lambda x: x["idx"])
        pscores: list[Fraction] = []
        for i in range(len(erows)):
            for j in range(i + 1, len(erows)):
                rb, rc = erows[i], erows[j]
                if ang_sep(rb["b"], rc["b"]) < min_sep:
                    continue
                if drop_zero_delta and (rb["delta"] == 0 or rc["delta"] == 0):
                    continue
                pscores.append(scorer(rb, rc))
        if pscores:
            ev_cnt += 1
            pair_cnt += len(pscores)
            by_day[ekey[2][:8]].append(avg_frac(pscores))
    by_st: dict[str, list[Fraction]] = defaultdict(list)
    for d, ev_list in by_day.items():
        by_st[smap[d]].append(avg_frac(ev_list))
    return {s: avg_frac(dlist) for s, dlist in by_st.items()}, ev_cnt, pair_cnt


def eval_paired(
    s1: dict[str, Fraction],
    s2: dict[str, Fraction],
    seed: int,
) -> dict[str, object]:
    keys = sorted(set(s1) & set(s2))
    diffs = [s1[k] - s2[k] for k in keys]
    m1 = avg_frac([s1[k] for k in keys])
    m2 = avg_frac([s2[k] for k in keys])
    md = avg_frac(diffs)
    ci_lo, ci_hi = boot_ci_frac(diffs, seed)
    p1, p2 = sign_flip_bitmask(diffs)
    loso = [avg_frac([diffs[j] for j in range(len(keys)) if j != i]) for i in range(len(keys))]
    return {
        "n": len(keys),
        "keys": keys,
        "m1": m1,
        "m2": m2,
        "diff": md,
        "ci_lo": ci_lo,
        "ci_hi": ci_hi,
        "p1": p1,
        "p2": p2,
        "loso_lo": min(loso),
        "loso_hi": max(loso),
    }


def double_entry_r(pairs: list[tuple[dict, dict]], clip: float | None = None) -> float:
    vals: list[tuple[float, float]] = []
    for rb, rc in pairs:
        x = float(rb["delta"])
        y = float(rc["delta"])
        if clip is not None:
            x = max(-clip, min(clip, x))
            y = max(-clip, min(clip, y))
        vals.append((x, y))
        vals.append((y, x))
    m = len(vals)
    mx = sum(a for a, _ in vals) / m
    vx = sum((a - mx) ** 2 for a, _ in vals) / m
    cv = sum((a - mx) * (b - mx) for a, b in vals) / m
    return cv / vx if vx > 0 else 0.0


def main() -> int:
    # 1. Verify all three input digests
    for rel, want in SHA_SPEC.items():
        got = sha256_file(rel)
        assert got == want, f"SHA-256 mismatch on {rel}: {got} != {want}"

    with (ROOT / "experiments/whale-minutes/days.csv").open(encoding="utf-8", newline="") as fh:
        sperm = {(r["recorder"], r["day"]) for r in csv.DictReader(fh) if r["kind"] == "sperm"}

    with (ROOT / "experiments/turn-to-hunter/minutes.csv").open(encoding="utf-8", newline="") as fh:
        raw_rows = list(csv.DictReader(fh))

    ble_dates: set[str] = set()
    kept: list[dict] = []
    excl_site = 0
    excl_day = 0
    for idx, r in enumerate(raw_rows, 1):
        rec = r["recorder"]
        day = r["recording"][:8]
        if rec not in BLAKE:
            excl_site += 1
            continue
        ble_dates.add(day)
        if (rec, day) not in sperm:
            excl_day += 1
            continue
        _ = to_frac(r["second"])
        _ = to_frac(r["a"])
        b = to_frac(r["b"])
        bef = to_frac(r["before"])
        aft = to_frac(r["after"])
        kept.append({
            "idx": idx,
            "what": r["what"],
            "rec": rec,
            "file": r["recording"],
            "day": day,
            "ekey": (r["what"], rec, r["recording"], r["second"], r["a"]),
            "b": b,
            "before": bef,
            "after": aft,
            "delta": aft - bef,
            "rev": 1 if bef * aft < 0 else 0,
            "firm": r["both_say_buzz"],
        })

    assert len(raw_rows) == 6457
    assert excl_site == 467 and excl_day == 2 and len(kept) == 5988

    smap1 = stretch_labels(ble_dates, 1)
    smap7 = stretch_labels(ble_dates, 7)
    assert len(ble_dates) == 37 and len(set(smap1.values())) == 24 and len(set(smap7.values())) == 14

    buzz = [r for r in kept if r["what"] == "buzz"]
    calm = [r for r in kept if r["what"] == "calm"]
    silent = [r for r in kept if r["what"] == "silent"]
    firm = [r for r in buzz if r["firm"] == "yes"]

    ss = lambda rb, rc: Fraction(1) if rb["delta"] * rc["delta"] > 0 else Fraction(0)
    tw = lambda rb, rc: Fraction(1) if (rb["delta"] > 0 and rc["delta"] > 0) else Fraction(0)
    aw = lambda rb, rc: Fraction(1) if (rb["delta"] < 0 and rc["delta"] < 0) else Fraction(0)
    rv = lambda rb, rc: Fraction(1) if (rb["rev"] == 1 and rc["rev"] == 1) else Fraction(0)

    sep20 = Fraction(20)
    sb, eb, pb = hierarchical_means(buzz, sep20, smap1, ss)
    sc, ec, pc = hierarchical_means(calm, sep20, smap1, ss)
    ssil, esil, psil = hierarchical_means(silent, sep20, smap1, ss)
    sf, ef, pf = hierarchical_means(firm, sep20, smap1, ss)
    assert (eb, pb) == (171, 367)
    assert (ec, pc) == (493, 1104)
    assert (esil, psil) == (155, 478)
    assert (ef, pf) == (106, 236)

    contrasts = {}
    contrasts["primary_buzz_vs_calm"] = eval_paired(sb, sc, 20261231)
    contrasts["both_toward"] = eval_paired(
        hierarchical_means(buzz, sep20, smap1, tw)[0],
        hierarchical_means(calm, sep20, smap1, tw)[0],
        20261233,
    )
    contrasts["both_away"] = eval_paired(
        hierarchical_means(buzz, sep20, smap1, aw)[0],
        hierarchical_means(calm, sep20, smap1, aw)[0],
        20261234,
    )
    contrasts["both_rev"] = eval_paired(
        hierarchical_means(buzz, sep20, smap1, rv)[0],
        hierarchical_means(calm, sep20, smap1, rv)[0],
        20261235,
    )
    contrasts["firm_both_say_buzz"] = eval_paired(sf, sc, 20261236)
    contrasts["silent_vs_calm"] = eval_paired(ssil, sc, 20261237)
    contrasts["buzz_vs_silent"] = eval_paired(sb, ssil, 20261238)
    contrasts["sep_ge_30"] = eval_paired(
        hierarchical_means(buzz, Fraction(30), smap1, ss)[0],
        hierarchical_means(calm, Fraction(30), smap1, ss)[0],
        20261239,
    )
    contrasts["sep_ge_0"] = eval_paired(
        hierarchical_means(buzz, Fraction(0), smap1, ss)[0],
        hierarchical_means(calm, Fraction(0), smap1, ss)[0],
        20261240,
    )
    contrasts["week_gap_7"] = eval_paired(
        hierarchical_means(buzz, sep20, smap7, ss)[0],
        hierarchical_means(calm, sep20, smap7, ss)[0],
        20261241,
    )
    nohum = lambda rows: [r for r in rows if not (r["rec"] == "BLE2018-384" and r["file"][11:13] == "46")]
    contrasts["no_hum"] = eval_paired(
        hierarchical_means(nohum(buzz), sep20, smap1, ss)[0],
        hierarchical_means(nohum(calm), sep20, smap1, ss)[0],
        20261242,
    )
    contrasts["nonzero_delta"] = eval_paired(
        hierarchical_means(buzz, sep20, smap1, ss, drop_zero_delta=True)[0],
        hierarchical_means(calm, sep20, smap1, ss, drop_zero_delta=True)[0],
        20261243,
    )

    # Event-locked cross-event control (direct hierarchical aggregation, no linear weights)
    ev_buzz: dict[tuple, list[dict]] = defaultdict(list)
    for r in buzz:
        ev_buzz[r["ekey"]].append(r)
    qual_buzz: dict[tuple, tuple[list[dict], list[tuple[dict, dict]]]] = {}
    for k, erows in ev_buzz.items():
        erows.sort(key=lambda x: x["idx"])
        ps = [
            (erows[i], erows[j])
            for i in range(len(erows))
            for j in range(i + 1, len(erows))
            if ang_sep(erows[i]["b"], erows[j]["b"]) >= sep20
        ]
        if ps:
            qual_buzz[k] = (erows, ps)

    strata: dict[tuple[str, str], list[tuple]] = defaultdict(list)
    for k in sorted(qual_buzz):
        strata[(k[1], smap1[k[2][:8]])].append(k)

    el_pairs = []
    for (_, st), ekeys in sorted(strata.items()):
        if len(ekeys) < 2:
            continue
        for k in ekeys:
            other = sorted(
                (r for k2 in ekeys if k2 != k for r in qual_buzz[k2][0]),
                key=lambda x: x["idx"],
            )
            for rb, rc in qual_buzz[k][1]:
                cb = [o for o in other if ang_sep(rb["b"], o["b"]) >= sep20]
                cc = [o for o in other if ang_sep(rc["b"], o["b"]) >= sep20]
                if cb and cc:
                    el_pairs.append((k, k[2][:8], st, rb, rc, cb, cc))
    el_pairs.sort(key=lambda x: (x[0], x[3]["idx"], x[4]["idx"]))
    assert len(el_pairs) == 364

    def agg_direct(pair_values: list[tuple[tuple, str, str, Fraction]]) -> dict[str, Fraction]:
        ev_acc: dict[tuple, list[Fraction]] = defaultdict(list)
        ev_meta: dict[tuple, tuple[str, str]] = {}
        for k, d, st, val in pair_values:
            ev_acc[k].append(val)
            ev_meta[k] = (d, st)
        day_acc: dict[str, list[Fraction]] = defaultdict(list)
        day_st: dict[str, str] = {}
        for k, vals in ev_acc.items():
            d, st = ev_meta[k]
            day_acc[d].append(avg_frac(vals))
            day_st[d] = st
        st_acc: dict[str, list[Fraction]] = defaultdict(list)
        for d, vals in day_acc.items():
            st_acc[day_st[d]].append(avg_frac(vals))
        return {st: avg_frac(vals) for st, vals in st_acc.items()}

    el_obs_st = agg_direct([(k, d, st, ss(rb, rc)) for k, d, st, rb, rc, _, _ in el_pairs])
    el_null_st = agg_direct([
        (
            k,
            d,
            st,
            (avg_frac([ss(rb, o) for o in cb]) + avg_frac([ss(rc, o) for o in cc])) / 2,
        )
        for k, d, st, rb, rc, cb, cc in el_pairs
    ])
    el_res = eval_paired(el_obs_st, el_null_st, 20261232)
    assert el_res["n"] == 14

    # Direct hierarchical Monte Carlo shuffle (independent of analyze.py's linear weight method)
    rng_shuf = random.Random(2026123101)
    obs_el_mean = el_res["m1"]
    shuf_vals_float: list[float] = []
    ge_cnt = 0
    # Pre-group indices by (stretch, day, event) for direct hierarchical averaging
    tree: dict[str, dict[str, dict[tuple, list[int]]]] = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    for idx_p, (k, d, st, _, _, _, _) in enumerate(el_pairs):
        tree[st][d][k].append(idx_p)
    # Pre-extract 0/1 flags for candidates so rng.choice sequence matches plan.md identically
    cb_flags = [[1 if rb["delta"] * o["delta"] > 0 else 0 for o in cb] for _, _, _, rb, _, cb, _ in el_pairs]
    cc_flags = [[1 if rc["delta"] * o["delta"] > 0 else 0 for o in cc] for _, _, _, _, rc, _, cc in el_pairs]

    for _ in range(2000):
        drawn = [
            Fraction(rng_shuf.choice(cb_flags[i]) + rng_shuf.choice(cc_flags[i]), 2)
            for i in range(len(el_pairs))
        ]
        st_means: list[Fraction] = []
        for st in sorted(tree):
            d_means: list[Fraction] = []
            for d in sorted(tree[st]):
                e_means: list[Fraction] = []
                for k, idxs in tree[st][d].items():
                    e_means.append(avg_frac([drawn[i] for i in idxs]))
                d_means.append(avg_frac(e_means))
            st_means.append(avg_frac(d_means))
        rep_mean = avg_frac(st_means)
        if rep_mean >= obs_el_mean:
            ge_cnt += 1
        shuf_vals_float.append(float(rep_mean))

    shuf_mean = sum(shuf_vals_float) / len(shuf_vals_float)
    shuf_lo = quantile_linear(shuf_vals_float, 0.025)
    shuf_hi = quantile_linear(shuf_vals_float, 0.975)
    p_shuf = Fraction(1 + ge_cnt, 2001)

    # Symmetric pairwise correlation r_sym (raw & clip +-5)
    def pairs_by_stretch(rows: list[dict]) -> dict[str, list[tuple[dict, dict]]]:
        ev_map: dict[tuple, list[dict]] = defaultdict(list)
        for r in rows:
            ev_map[r["ekey"]].append(r)
        out: dict[str, list[tuple[dict, dict]]] = defaultdict(list)
        for k, erows in ev_map.items():
            erows.sort(key=lambda x: x["idx"])
            st = smap1[k[2][:8]]
            for i in range(len(erows)):
                for j in range(i + 1, len(erows)):
                    if ang_sep(erows[i]["b"], erows[j]["b"]) >= sep20:
                        out[st].append((erows[i], erows[j]))
        return out

    bp_st = pairs_by_stretch(buzz)
    cp_st = pairs_by_stretch(calm)
    shared_keys = contrasts["primary_buzz_vs_calm"]["keys"]
    rb_raw = double_entry_r([p for s in shared_keys for p in bp_st[s]], None)
    rc_raw = double_entry_r([p for s in shared_keys for p in cp_st[s]], None)
    rb_clp = double_entry_r([p for s in shared_keys for p in bp_st[s]], 5.0)
    rc_clp = double_entry_r([p for s in shared_keys for p in cp_st[s]], 5.0)

    def r_boot(seed: int, clip: float | None) -> tuple[float, float]:
        rng = random.Random(seed)
        n = len(shared_keys)
        ds: list[float] = []
        for _ in range(10_000):
            idxs = [rng.randrange(n) for _ in range(n)]
            b_draw = [p for i in idxs for p in bp_st[shared_keys[i]]]
            c_draw = [p for i in idxs for p in cp_st[shared_keys[i]]]
            ds.append(double_entry_r(b_draw, clip) - double_entry_r(c_draw, clip))
        return quantile_linear(ds, 0.025), quantile_linear(ds, 0.975)

    r_raw_ci = r_boot(20261244, None)
    r_clp_ci = r_boot(20261245, 5.0)

    # Independent verdict evaluation
    p_res = contrasts["primary_buzz_vs_calm"]
    f_res = contrasts["firm_both_say_buzz"]
    s_res = contrasts["silent_vs_calm"]
    support_ok = p_res["n"] >= 10 and el_res["n"] >= 10 and f_res["n"] >= 10
    g1 = p_res["diff"] >= Fraction(1, 20) and p_res["ci_lo"] > 0.0 and p_res["p1"] <= Fraction(1, 20)
    g2 = el_res["diff"] >= Fraction(1, 20) and el_res["ci_lo"] > 0.0 and p_shuf <= Fraction(1, 20)
    g3 = f_res["diff"] > 0
    g4 = p_res["loso_lo"] > 0 and el_res["loso_lo"] > 0
    g5 = p_res["diff"] > s_res["diff"]
    if not support_ok:
        verdict = "UNRESOLVED"
    elif g1 and g2 and g3 and g4 and g5:
        verdict = "PASS"
    elif p_res["ci_hi"] < 0.20 or el_res["ci_hi"] < 0.20:
        verdict = "FAIL"
    else:
        verdict = "UNRESOLVED"

    # Cross-check EVERY line in summary.txt
    summary_text = SUMMARY_PATH.read_text(encoding="utf-8")

    def must_contain(snippet: str) -> None:
        if snippet not in summary_text:
            raise AssertionError(f"summary.txt mismatch! Expected snippet not found:\n  {snippet}")

    # Check primary contrasts
    must_contain(
        f"buzz={float(p_res['m1'])*100:6.2f}%, calm={float(p_res['m2'])*100:6.2f}%, "
        f"diff={float(p_res['diff'])*100:+6.2f} pp "
        f"(95% boot CI: {p_res['ci_lo']*100:+6.2f} to {p_res['ci_hi']*100:+6.2f} pp)"
    )
    must_contain(
        f"Exact paired sign-flip p (1-sided upper): {float(p_res['p1']):.6f}, (2-sided): {float(p_res['p2']):.6f}"
    )
    must_contain(
        f"LOSO diff range: {float(p_res['loso_lo'])*100:+6.2f} to {float(p_res['loso_hi'])*100:+6.2f} pp"
    )
    must_contain(
        f"obs_buzz={float(el_res['m1'])*100:6.2f}%, exact_cross_event={float(el_res['m2'])*100:6.2f}%, "
        f"excess={float(el_res['diff'])*100:+6.2f} pp "
        f"(95% boot CI: {el_res['ci_lo']*100:+6.2f} to {el_res['ci_hi']*100:+6.2f} pp)"
    )
    must_contain(
        f"MC event-shuffle (M=2000, seed=2026123101): "
        f"null_mean={shuf_mean*100:6.2f}% (95% null: {shuf_lo*100:6.2f}% to {shuf_hi*100:6.2f}%), "
        f"ge={ge_cnt}/2000, p_shuf={float(p_shuf):.6f}"
    )

    # Check every row of the secondary & sensitivity table
    for name, res in contrasts.items():
        expected_row = (
            f"{name:20s} {res['n']:4d} {float(res['m1'])*100:6.2f}% {float(res['m2'])*100:6.2f}% "
            f"{float(res['diff'])*100:+6.2f}  [{res['ci_lo']*100:+6.2f}, {res['ci_hi']*100:+6.2f}]  "
            f"{float(res['p1']):.5f}  {float(res['p2']):.5f}  "
            f"[{float(res['loso_lo'])*100:+6.2f}, {float(res['loso_hi'])*100:+6.2f}]"
        )
        must_contain(expected_row)

    # Check unpaired all-stretches mean
    unp_b = avg_frac(list(sb.values()))
    unp_c = avg_frac(list(sc.values()))
    must_contain(
        f"unpaired_all_stretch  16/14 {float(unp_b)*100:6.2f}% {float(unp_c)*100:6.2f}% {float(unp_b - unp_c)*100:+6.2f}"
    )

    # Check r_sym raw and clipped
    must_contain(
        f"Shared 13 stretches (raw):        buzz={rb_raw:+.4f}, calm={rc_raw:+.4f}, "
        f"diff={rb_raw - rc_raw:+.4f} (95% boot CI: {r_raw_ci[0]:+.4f} to {r_raw_ci[1]:+.4f}, valid=10000/10000)"
    )
    must_contain(
        f"Shared 13 stretches (clip +-5):   buzz={rb_clp:+.4f}, calm={rc_clp:+.4f}, "
        f"diff={rb_clp - rc_clp:+.4f} (95% boot CI: {r_clp_ci[0]:+.4f} to {r_clp_ci[1]:+.4f}, valid=10000/10000)"
    )

    # Check verdict line
    m_verdict = re.search(r"^  VERDICT: (\S+)$", summary_text, re.MULTILINE)
    assert m_verdict and m_verdict.group(1) == verdict, f"Verdict mismatch: {m_verdict} vs {verdict}"

    print(
        f"RECOUNT PASS: all 3 SHA-256 checksums, counts (367 buzz / 1104 calm / 478 silent / 364 event-locked pairs), "
        f"12 paired contrasts, unpaired contrast, r_sym (raw & clipped), MC event-shuffle (ge={ge_cnt}/2000), "
        f"and verdict ({verdict}) match summary.txt exactly."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
