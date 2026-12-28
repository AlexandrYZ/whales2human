#!/usr/bin/env python3
"""Independent stdlib-only verifier for experiments/post-overlap-perturbation/results.json.

ZERO imports from score.py. Independently re-parses S19A, tools/coda-pairs.csv, and all 40
no_answer.py null worlds, recomputes every primary estimand, brute-force date-cluster
bootstrap CI, within-stratum permutation p-value, LODO sensitivity, secondary sensitivity,
null-world calibration counts, and decision verdict.
"""

import argparse
import csv
import hashlib
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

ESTIMANDS = ("P1_Delta_tempo", "P2_Delta_abs_tempo", "P3_Delta_switch")
TOL = 1e-12


def file_sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            buf = fh.read(65536)
            if not buf:
                break
            h.update(buf)
    return h.hexdigest()


def read_second_copy_ids(s19a_path: Path, pairs_csv: Path) -> tuple[int, set[str]]:
    drop_lines = set()
    with pairs_csv.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            if row["table"] != "S19A":
                continue
            ct = int(row["click_twice"]) if row["click_twice"] else 0
            ln = int(row["line"])
            ol = int(row["other_line"])
            drop_lines.add(ct if ct > 0 else (ln if ln >= ol else ol))

    drop_ids = set()
    with s19a_path.open("r", encoding="utf-8", newline="") as fh:
        for lineno, row in enumerate(csv.DictReader(fh), start=2):
            if lineno in drop_lines:
                drop_ids.add(row["codaNUM2018"])
    return len(drop_lines), drop_ids


def load_transitions(csv_path: Path, drop_ids: set[str], type_field: str, gap_limit: float) -> tuple[list[tuple], dict]:
    raw = []
    with csv_path.open("r", encoding="utf-8", newline="") as fh:
        for i, r in enumerate(csv.DictReader(fh)):
            ts = float(r["TsTo"])
            du = float(r["Duration"])
            raw.append(
                (
                    i,
                    r["Tag"],
                    r["Date"],
                    r["Bout"],
                    r["Whale"],
                    r["Focal"].strip(),
                    ts,
                    du,
                    ts + du,
                    int(float(r["nClicks"])) if r["nClicks"] else 0,
                    r["codaNUM2018"],
                    r[type_field].strip(),
                    r.get("overlap_pair", "").strip(),
                )
            )

    # Single-tag near-duplicate filter
    by_tag = defaultdict(list)
    for rec in raw:
        by_tag[rec[1]].append(rec)
    dup_idx = set()
    for tag, recs in by_tag.items():
        recs.sort(key=lambda x: (x[6], x[0]))
        kept = []
        for rec in recs:
            found = False
            for k in reversed(kept):
                if rec[6] - k[6] >= 0.05:
                    break
                if rec[5] == k[5] and rec[4] == k[4] and rec[9] == k[9] and abs(rec[7] - k[7]) < 0.05:
                    found = True
                    break
            if found:
                dup_idx.add(rec[0])
            else:
                kept.append(rec)

    clean = [rec for rec in raw if rec[0] not in dup_idx]

    nf_map = defaultdict(list)
    focal_by_bout = defaultdict(list)
    focal_cnt = 0
    for rec in clean:
        if rec[5] != "1.0":
            nf_map[rec[1]].append((rec[6], rec[8], rec[0]))
        elif rec[7] > 0.0:
            focal_cnt += 1
            focal_by_bout[(rec[2], rec[1], rec[3], rec[4])].append(rec)

    for tag in nf_map:
        nf_map[tag].sort()

    trans = []
    excl_two_tag = 0
    ov_col_cnt = 0
    for bkey in sorted(focal_by_bout):
        seq = sorted(focal_by_bout[bkey], key=lambda x: (x[6], x[0]))
        nf_list = nf_map.get(bkey[1], [])
        for a, b in zip(seq, seq[1:]):
            gap = b[6] - a[8]
            if gap <= 0.0 or gap > gap_limit:
                continue
            if not a[11] or not b[11]:
                continue
            if a[10] in drop_ids:
                excl_two_tag += 1
                continue
            ov = 0
            for ns, ne, ni in nf_list:
                if ns >= a[8]:
                    break
                if ni != a[0] and ne > a[6]:
                    ov = 1
                    break
            if a[12]:
                ov_col_cnt += 1
            dt = math.log(b[7]) - math.log(a[7])
            sw = 1.0 if b[11] != a[11] else 0.0
            trans.append((a[2], a[1], a[11], ov, dt, abs(dt), sw))

    meta = {
        "total_rows": len(raw),
        "single_tag_dups_removed": len(dup_idx),
        "focal_rows": focal_cnt,
        "excluded_two_tag_transitions": excl_two_tag,
        "eligible_transitions": len(trans),
        "overlapped_transitions": sum(t[3] for t in trans),
        "non_overlapped_transitions": sum(1 - t[3] for t in trans),
        "overlap_pair_col_count": ov_col_cnt,
    }
    return trans, meta


def stratified_contrast(trans: list[tuple]) -> tuple[dict[str, float | None], dict]:
    groups = defaultdict(list)
    for t in trans:
        groups[(t[0], t[1], t[2])].append(t)

    w_tot = 0.0
    acc = [0.0, 0.0, 0.0]
    inf_s = 0
    inf_t = 0
    inf_ov = 0
    inf_dates = set()
    for k, items in groups.items():
        o1 = [x for x in items if x[3] == 1]
        o0 = [x for x in items if x[3] == 0]
        n1, n0 = len(o1), len(o0)
        if n1 == 0 or n0 == 0:
            continue
        w = (n1 * n0) / (n1 + n0)
        inf_s += 1
        inf_t += n1 + n0
        inf_ov += n1
        inf_dates.add(k[0])
        w_tot += w
        for j, col in enumerate((4, 5, 6)):
            m1 = sum(x[col] for x in o1) / n1
            m0 = sum(x[col] for x in o0) / n0
            acc[j] += w * (m1 - m0)

    est = {k: (acc[i] / w_tot if w_tot > 0.0 else None) for i, k in enumerate(ESTIMANDS)}
    info = {
        "total_strata": len(groups),
        "informative_strata": inf_s,
        "informative_transitions": inf_t,
        "informative_overlapped": inf_ov,
        "informative_non_overlapped": inf_t - inf_ov,
        "informative_dates": sorted(inf_dates),
        "n_informative_dates": len(inf_dates),
        "total_weight": w_tot,
    }
    return est, info


def quantile(vals: list[float], q: float) -> float:
    s = sorted(vals)
    pos = q * (len(s) - 1)
    lo = math.floor(pos)
    hi = math.ceil(pos)
    if lo == hi:
        return s[lo]
    return s[lo] + (pos - lo) * (s[hi] - s[lo])


def brute_force_date_bootstrap(trans: list[tuple], reps: int, seed: int) -> dict:
    """Brute-force date-cluster bootstrap refitting from raw transitions on each draw."""
    dates = sorted({t[0] for t in trans})
    by_date = defaultdict(list)
    for t in trans:
        by_date[t[0]].append(t)

    rng = random.Random(seed)
    n_d = len(dates)
    samples = [[], [], []]
    valid = 0
    for _ in range(reps):
        drawn_trans = []
        for copy_i in range(n_d):
            d = dates[rng.randrange(n_d)]
            for t in by_date[d]:
                drawn_trans.append((f"{copy_i}|{t[0]}", t[1], t[2], t[3], t[4], t[5], t[6]))
        est, info = stratified_contrast(drawn_trans)
        if info["total_weight"] > 0.0:
            valid += 1
            for j, name in enumerate(ESTIMANDS):
                samples[j].append(est[name])

    return {
        "n_dates_resampled": n_d,
        "valid_boot_draws": valid,
        "ci95": {
            name: [quantile(samples[j], 0.025), quantile(samples[j], 0.975)] if valid > 0 else [None, None]
            for j, name in enumerate(ESTIMANDS)
        },
    }


def fast_date_bootstrap(trans: list[tuple], reps: int, seed: int) -> dict:
    dates = sorted({t[0] for t in trans})
    groups = defaultdict(list)
    for t in trans:
        groups[(t[0], t[1], t[2])].append(t)
    by_date = {d: [0.0, 0.0, 0.0, 0.0] for d in dates}
    for (d, _, _), items in groups.items():
        o1 = [x for x in items if x[3] == 1]
        o0 = [x for x in items if x[3] == 0]
        n1, n0 = len(o1), len(o0)
        if n1 == 0 or n0 == 0:
            continue
        w = (n1 * n0) / (n1 + n0)
        by_date[d][0] += w
        for j, col in enumerate((4, 5, 6), start=1):
            by_date[d][j] += w * (sum(x[col] for x in o1) / n1 - sum(x[col] for x in o0) / n0)
    arr = [tuple(by_date[d]) for d in dates]
    rng = random.Random(seed)
    n_d = len(dates)
    samples = [[], [], []]
    valid = 0
    for _ in range(reps):
        wt = a0 = a1 = a2 = 0.0
        for _ in range(n_d):
            w, b0, b1, b2 = arr[rng.randrange(n_d)]
            wt += w
            a0 += b0
            a1 += b1
            a2 += b2
        if wt > 0.0:
            valid += 1
            samples[0].append(a0 / wt)
            samples[1].append(a1 / wt)
            samples[2].append(a2 / wt)
    return {
        "n_dates_resampled": n_d,
        "valid_boot_draws": valid,
        "ci95": {
            name: [quantile(samples[j], 0.025), quantile(samples[j], 0.975)] if valid > 0 else [None, None]
            for j, name in enumerate(ESTIMANDS)
        },
    }


def perm_test(trans: list[tuple], obs: dict[str, float | None], reps: int, seed: int) -> dict[str, float | None]:
    groups = defaultdict(list)
    for t in trans:
        groups[(t[0], t[1], t[2])].append(t)
    strata = []
    w_tot = 0.0
    for k in sorted(groups):
        items = groups[k]
        n = len(items)
        n1 = sum(x[3] for x in items)
        n0 = n - n1
        if n1 == 0 or n0 == 0:
            continue
        w = (n1 * n0) / n
        w_tot += w
        vals = [(x[4], x[5], x[6]) for x in items]
        tots = (sum(v[0] for v in vals), sum(v[1] for v in vals), sum(v[2] for v in vals))
        strata.append((n, n1, vals, tots))

    if w_tot == 0.0:
        return {k: None for k in ESTIMANDS}

    rng = random.Random(seed)
    obs_abs = [abs(obs[k]) for k in ESTIMANDS]
    ge = [0, 0, 0]
    for _ in range(reps):
        num = [0.0, 0.0, 0.0]
        for n, n1, vals, tots in strata:
            pick = rng.sample(range(n), n1)
            s0 = s1 = s2 = 0.0
            for idx in pick:
                v0, v1, v2 = vals[idx]
                s0 += v0
                s1 += v1
                s2 += v2
            fr = n1 / n
            num[0] += s0 - fr * tots[0]
            num[1] += s1 - fr * tots[1]
            num[2] += s2 - fr * tots[2]
        for j in range(3):
            if abs(num[j] / w_tot) >= obs_abs[j] - 1e-15:
                ge[j] += 1
    return {k: (1 + ge[i]) / (reps + 1) for i, k in enumerate(ESTIMANDS)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Independent verifier for post-overlap-perturbation.")
    parser.add_argument(
        "--data-dir",
        type=Path,
        default=None,
        help="Root directory containing S19A/ and S01/ published CSVs (used when explicit file paths are omitted).",
    )
    parser.add_argument("--s19a", type=Path, default=None)
    parser.add_argument("--dialogues", type=Path, default=None)
    parser.add_argument("--dominica", type=Path, default=None)
    parser.add_argument("--coda-pairs", type=Path, default=Path("tools/coda-pairs.csv"))
    parser.add_argument("--null-dir", type=Path, default=Path("/tmp/post-overlap-nulls"))
    parser.add_argument(
        "--results",
        type=Path,
        default=Path("experiments/post-overlap-perturbation/results.json"),
    )
    args = parser.parse_args()

    if args.data_dir is not None:
        if args.s19a is None:
            args.s19a = args.data_dir / "S19A" / "dswp-2014-2016-retagged-maor-2025.csv"
        if args.dialogues is None:
            args.dialogues = args.data_dir / "S01" / "sperm-whale-dialogues.csv"
        if args.dominica is None:
            args.dominica = args.data_dir / "S01" / "DominicaCodas.csv"
    if args.s19a is None or args.dialogues is None or args.dominica is None:
        sys.exit("Pass --data-dir DIR (containing S19A/ and S01/) or explicit --s19a, --dialogues, --dominica paths.")

    repo_root = Path(__file__).resolve().parents[2]
    coda_pairs_path = args.coda_pairs if args.coda_pairs.is_absolute() else repo_root / args.coda_pairs
    results_path = args.results if args.results.is_absolute() else repo_root / args.results

    data = json.loads(results_path.read_text(encoding="utf-8"))
    max_diff = 0.0

    def check_float(label: str, a: float | None, b: float | None) -> None:
        nonlocal max_diff
        if a is None or b is None:
            if a != b:
                sys.exit(f"MISMATCH {label}: {a} vs {b}")
            return
        diff = abs(a - b)
        if diff > max_diff:
            max_diff = diff
        if diff > TOL:
            sys.exit(f"MISMATCH {label}: {a} vs {b} (diff={diff})")

    def check_eq(label: str, a, b) -> None:
        if a != b:
            sys.exit(f"MISMATCH {label}: {a!r} vs {b!r}")

    # 1. Verify SHA-256 hashes
    check_eq("sha.S19A", file_sha(args.s19a), data["inputs_sha256"]["S19A"])
    check_eq("sha.dialogues", file_sha(args.dialogues), data["inputs_sha256"]["dialogues"])
    check_eq("sha.DominicaCodas", file_sha(args.dominica), data["inputs_sha256"]["DominicaCodas"])

    # 2. Verify coda-pairs exclusion count
    n_lines, drop_ids = read_second_copy_ids(args.s19a, coda_pairs_path)
    check_eq("coda_pairs_excluded_lines", n_lines, data["coda_pairs_excluded_lines"])
    check_eq("coda_pairs_excluded_coda_nums", len(drop_ids), data["coda_pairs_excluded_coda_nums"])

    params = data["parameters"]
    boot_reps = params["boot_reps"]
    perm_reps = params["perm_reps"]
    boot_seed = params["boot_seed"]
    perm_seed = params["perm_seed"]
    alpha = params["alpha_bonferroni"]

    # 3. Verify real S19A (using BRUTE-FORCE date-cluster bootstrap!)
    real_trans, real_meta = load_transitions(args.s19a, drop_ids, "guy_coda_type", params["max_gap_s"])
    check_eq("real.meta", real_meta, data["real_s19a"]["meta"])
    real_est, real_info = stratified_contrast(real_trans)
    for k in ("total_strata", "informative_strata", "informative_transitions", "informative_overlapped", "informative_non_overlapped", "informative_dates", "n_informative_dates"):
        check_eq(f"real.strata.{k}", real_info[k], data["real_s19a"]["strata"][k])
    check_float("real.strata.total_weight", real_info["total_weight"], data["real_s19a"]["strata"]["total_weight"])
    for k in ESTIMANDS:
        check_float(f"real.est.{k}", real_est[k], data["real_s19a"]["estimates"][k])

    real_boot = brute_force_date_bootstrap(real_trans, boot_reps, boot_seed)
    check_eq("real.boot.valid", real_boot["valid_boot_draws"], data["real_s19a"]["bootstrap"]["valid_boot_draws"])
    for k in ESTIMANDS:
        check_float(f"real.ci_lo.{k}", real_boot["ci95"][k][0], data["real_s19a"]["bootstrap"]["ci95"][k][0])
        check_float(f"real.ci_hi.{k}", real_boot["ci95"][k][1], data["real_s19a"]["bootstrap"]["ci95"][k][1])

    real_perm = perm_test(real_trans, real_est, perm_reps, perm_seed)
    for k in ESTIMANDS:
        check_float(f"real.p_perm.{k}", real_perm[k], data["real_s19a"]["permutation"]["p_perm"][k])

    # 4. Verify LODO sensitivity
    lodo_vals = {k: [] for k in ESTIMANDS}
    for d in real_info["informative_dates"]:
        sub = [t for t in real_trans if t[0] != d]
        e_d, i_d = stratified_contrast(sub)
        check_eq(f"lodo.{d}.strata", i_d["informative_strata"], data["real_s19a"]["lodo"]["per_date"][d]["informative_strata"])
        for k in ESTIMANDS:
            check_float(f"lodo.{d}.{k}", e_d[k], data["real_s19a"]["lodo"]["per_date"][d]["estimates"][k])
            if e_d[k] is not None:
                lodo_vals[k].append(e_d[k])
    for k in ESTIMANDS:
        check_float(f"lodo.min.{k}", min(lodo_vals[k]), data["real_s19a"]["lodo"]["summary"][k]["min"])
        check_float(f"lodo.max.{k}", max(lodo_vals[k]), data["real_s19a"]["lodo"]["summary"][k]["max"])
        sign_ok = all(v > 0 for v in lodo_vals[k]) if real_est[k] > 0 else all(v < 0 for v in lodo_vals[k])
        check_eq(f"lodo.sign.{k}", sign_ok, data["real_s19a"]["lodo"]["summary"][k]["sign_preserved"])

    # 5. Verify secondary sensitivity checks
    for sname, tcol, glim in (("decision_tree_coda_type", "decision_tree_coda_type", 10.0), ("max_gap_5s", "guy_coda_type", 5.0)):
        st, sm = load_transitions(args.s19a, drop_ids, tcol, glim)
        check_eq(f"sens.{sname}.meta", sm, data["sensitivity"][sname]["meta"])
        se, _ = stratified_contrast(st)
        sb = fast_date_bootstrap(st, boot_reps, boot_seed)
        sp = perm_test(st, se, perm_reps, perm_seed)
        for k in ESTIMANDS:
            check_float(f"sens.{sname}.est.{k}", se[k], data["sensitivity"][sname]["estimates"][k])
            check_float(f"sens.{sname}.ci_lo.{k}", sb["ci95"][k][0], data["sensitivity"][sname]["bootstrap"]["ci95"][k][0])
            check_float(f"sens.{sname}.ci_hi.{k}", sb["ci95"][k][1], data["sensitivity"][sname]["bootstrap"]["ci95"][k][1])
            check_float(f"sens.{sname}.p.{k}", sp[k], data["sensitivity"][sname]["permutation"]["p_perm"][k])

    # 6. Verify all 40 no_answer.py null worlds (20 turned + 20 family)
    null_fa = {w: {k: 0 for k in ESTIMANDS} for w in ("turned", "family")}
    null_ge_real = {w: {k: 0 for k in ESTIMANDS} for w in ("turned", "family")}
    for world in ("turned", "family"):
        any_fa_cnt = 0
        for idx in range(1, 21):
            wname = f"{world}{idx:02d}"
            rec = data["null_calibration"][world]["worlds"][idx - 1]
            check_eq(f"{wname}.name", wname, rec["world"])
            wt, wm = load_transitions(args.null_dir / wname / "retag.csv", drop_ids, "guy_coda_type", params["max_gap_s"])
            check_eq(f"{wname}.eligible", wm["eligible_transitions"], rec["eligible_transitions"])
            check_eq(f"{wname}.overlapped", wm["overlapped_transitions"], rec["overlapped_transitions"])
            we, wi = stratified_contrast(wt)
            check_eq(f"{wname}.strata", wi["informative_strata"], rec["informative_strata"])
            wb = fast_date_bootstrap(wt, boot_reps, boot_seed)
            wp = perm_test(wt, we, perm_reps, perm_seed)
            world_any = False
            for k in ESTIMANDS:
                check_float(f"{wname}.est.{k}", we[k], rec["estimates"][k])
                check_float(f"{wname}.ci_lo.{k}", wb["ci95"][k][0], rec["ci95"][k][0])
                check_float(f"{wname}.ci_hi.{k}", wb["ci95"][k][1], rec["ci95"][k][1])
                check_float(f"{wname}.p.{k}", wp[k], rec["p_perm"][k])
                ci = wb["ci95"][k]
                alarm = we[k] is not None and wp[k] is not None and wp[k] < alpha and (ci[0] > 0.0 or ci[1] < 0.0)
                check_eq(f"{wname}.alarm.{k}", alarm, rec["alarms"][k])
                if alarm:
                    null_fa[world][k] += 1
                    world_any = True
                if we[k] is not None and abs(we[k]) >= abs(real_est[k]):
                    null_ge_real[world][k] += 1
            if world_any:
                any_fa_cnt += 1
        check_eq(f"null.{world}.any_fa", any_fa_cnt, data["null_calibration"][world]["any_estimand_false_alarms"])
        for k in ESTIMANDS:
            check_eq(f"null.{world}.fa.{k}", null_fa[world][k], data["null_calibration"][world]["summary"][k]["false_alarms"])
            check_eq(f"null.{world}.cal_pass.{k}", null_fa[world][k] <= 2, data["null_calibration"][world]["summary"][k]["calibration_pass"])

    # 7. Verify decision logic and verdict
    any_sup = False
    for k in ESTIMANDS:
        cal_ok = (null_fa["turned"][k] <= 2) and (null_fa["family"][k] <= 2)
        perm_ok = real_perm[k] < alpha
        ci = real_boot["ci95"][k]
        ci_ok = (ci[0] > 0.0) or (ci[1] < 0.0)
        exc_ok = (null_ge_real["turned"][k] <= 1) and (null_ge_real["family"][k] <= 1)
        lodo_ok = data["real_s19a"]["lodo"]["summary"][k]["sign_preserved"]
        sup = cal_ok and perm_ok and ci_ok and exc_ok and lodo_ok
        if sup:
            any_sup = True
        dec_k = data["decision"]["per_estimand"][k]
        check_eq(f"dec.{k}.supported", sup, dec_k["supported"])
        check_eq(f"dec.{k}.turned_ge", null_ge_real["turned"][k], dec_k["turned_abs_ge_real"])
        check_eq(f"dec.{k}.family_ge", null_ge_real["family"][k], dec_k["family_abs_ge_real"])

    expected_verdict = "SUPPORTED_PERTURBATION" if any_sup else "NULL_OR_NO_ANSWER_ARTIFACT"
    expected_dest = (
        "theories/current/post-overlap-perturbation.md"
        if any_sup
        else "theories/failed/post-overlap-perturbation.md"
    )
    check_eq("decision.verdict", expected_verdict, data["decision"]["verdict"])
    check_eq("decision.destination", expected_dest, data["decision"]["destination"])

    print(f"CHECK_PASS max_diff={max_diff:.3e} verdict={expected_verdict} worlds=40")


if __name__ == "__main__":
    main()
