#!/usr/bin/env python3
"""Programmatically generate report.md and theories/failed/coda-type-novelty-timing.md from results.json."""

from __future__ import annotations

import json
from pathlib import Path

FROZEN_PLAN_SHA = "dd43195411"


def fmt_num(v: float | None, signed: bool = True, digits: int = 5) -> str:
    if v is None:
        return "—"
    return f"{v:+.{digits}f}" if signed else f"{v:.{digits}f}"


def fmt_ci(ci: list[float] | None, digits: int = 5) -> str:
    if not ci:
        return "—"
    return f"[{ci[0]:+.{digits}f}, {ci[1]:+.{digits}f}]"


def fmt_p(p: float | None) -> str:
    if p is None:
        return "—"
    return f"{p:.4f}"


def main() -> None:
    exp_dir = Path(__file__).resolve().parent
    repo_root = exp_dir.parents[1]
    data = json.loads((exp_dir / "results.json").read_text(encoding="utf-8"))

    meta = data["meta"]
    counts = data["counts"]
    res = data["results"]
    dec = data["decision"]

    ds_labels = [
        ("S19A", "Dominica DTAG (`S19A`, Focal=1)"),
        ("S782M_ALL", "Mediterranean pooled (`S782M`, clean)"),
        ("S782M_BAL", "Mediterranean Balearic (`BAL`)"),
        ("S782M_HEL", "Mediterranean Hellenic (`HEL`)"),
        ("S782M_CODAMAX80", "Mediterranean `codamax >= 0.80`"),
        ("S782M_T3340", "Mediterranean `T-3340` 33-row dedup"),
    ]

    contrast_labels = [
        ("A1_switch_in_within", "Primary Contrast A1: Mid-Bout / Mid-File Switch-In vs. Immediate Repeat (`pos >= 1`)"),
        ("A2_novel_all", "Secondary Contrast A2: All Novel / Switch-In vs. Immediate Repeat (`pos == 0` or switch-in)"),
        ("A3_first_in_bout", "Secondary Contrast A3: First-in-Bout / First-in-File vs. Immediate Repeat (`pos == 0` vs. repeat)"),
    ]

    # Build report.md
    lines: list[str] = []
    lines.append("# Coda-Type Novelty Timing Across Oceans: Full Report")
    lines.append("")
    lines.append(
        f"- **Verdict:** `{dec['verdict']}` → summary note in [`{dec['destination']}`](../../{dec['destination']})"
    )
    lines.append(f"- **Frozen Plan:** [`plan.md`](plan.md) (committed at `{FROZEN_PLAN_SHA}` before writing or running `score.py`)")
    lines.append(
        f"- **Inputs:** `S19A` (SHA-256 `{meta['sha256']['S19A']}`), `S782M` (SHA-256 `{meta['sha256']['S782M']}`), and [`tools/coda-pairs.csv`](../../tools/coda-pairs.csv)"
    )
    lines.append(
        f"- **Resampling:** deterministic seed `{meta['seed']}`, `B = {meta['boot_b']}` date-cluster bootstrap draws, `P = {meta['perm_p']}` within-stratum permutations, bout gap `<= {meta['bout_gap_s']:.1f} s`"
    )
    lines.append(
        "- **Framing:** Exploratory reanalysis of familiar public catalogues (`S19A`, `S782M`); no discovery status or progress bar is changed."
    )
    lines.append("")

    # Data Hygiene & Counts
    lines.append("## 1. Sample Hygiene and Deduplication Counts")
    lines.append("")
    c19 = counts["S19A"]
    c78 = counts["S782M_ALL"]
    c78t = counts["S782M_T3340"]
    c78b = counts["S782M_BAL"]
    c78h = counts["S782M_HEL"]
    c78c = counts["S782M_CODAMAX80"]
    lines.append(
        f"- **`S19A` (Dominica DTAG):** `{c19['total_rows']}` total rows → dropped `{c19['drop_non_focal']}` non-focal, `{c19['drop_coda_pairs_multitag']}` multi-tag duplicates (`tools/coda-pairs.csv`), `{c19.get('drop_single_tag_dup', 0)}` single-tag duplicates, `{c19.get('drop_bad_nclicks', 0)}` `< 3`-click rows, `{c19.get('drop_bad_ici', 0)}` invalid-ICI rows → **`{c19['kept_rows']}` kept focal codas** across **`{c19['n_dates']}` normalized dates**, `{c19['n_tags']}` tags, and `{c19['n_bouts']}` bouts."
    )
    lines.append(
        f"- **`S782M` (Mediterranean clean, primary exact-dup dedup):** `{c78['total_rows']}` total rows → dropped `{c78['drop_contam']}` contaminated, `{c78['drop_exact_dup']}` exact-duplicate clean Balearic rows (2 of the 19 exact-duplicate rows were already in `contam`), `{c78.get('drop_bad_ici', 0)}` invalid-ICI row → **`{c78['kept_rows']}` kept clean codas** across **`{c78['n_dates']}` dates** and `{c78['n_files']}` recording files (`BAL`: `{c78b['kept_rows']}` codas / `{c78b['n_dates']}` dates; `HEL`: `{c78h['kept_rows']}` codas / `{c78h['n_dates']}` dates; `codamax >= 0.80`: `{c78c['kept_rows']}` codas / `{c78c['n_dates']}` dates)."
    )
    lines.append(
        f"- **`S782M` `T-3340` 33-row dedup sensitivity:** dropped `{c78t['drop_t3340_dup']}` clean `T-3340` duplicate rows (3 of the 33 were already `contam`) → **`{c78t['kept_rows']}` kept codas** across `{c78t['n_dates']}` dates."
    )
    lines.append("")

    # Pre-registered decision table
    lines.append("## 2. Pre-Registered Decision Checklist (Primary Contrast A1)")
    lines.append("")
    lines.append("| Criterion (Primary A1) | Tempo (`ln Dur`) | Rhythm Deviation (`\\|\\|r_i - r_bar\\|\\|_2`) |")
    lines.append("| --- | :---: | :---: |")
    for key, label in [
        ("c1_same_sign", "C1: Same sign in `S19A` and `S782M_ALL`"),
        ("c2_boot_and_perm", "C2: 95% date-bootstrap CI excludes 0 & perm `p < 0.01` in both"),
        ("c3_pos_guard", "C3: Bout/file-position OLS (`ln(1+pos)`) same sign & 95% CI excludes 0 in both"),
        ("c4_lodo", "C4: LODO range does not cross 0 in either ocean"),
        ("c5_med_sub", "C5: `S782M` `codamax >= 0.80` 95% CI excludes 0 & no opposite-sign `BAL`/`HEL`"),
        ("supported", "**Outcome Supported**"),
    ]:
        t_val = "PASS" if dec["tempo"][key] else "FAIL"
        r_val = "PASS" if dec["rhythm_dev"][key] else "FAIL"
        lines.append(f"| {label} | {t_val} | {r_val} |")
    lines.append("")

    # Tables for each contrast & outcome
    for c_key, c_title in contrast_labels:
        lines.append(f"## 3.{contrast_labels.index((c_key, c_title)) + 1}. {c_title}")
        lines.append("")
        for o_key, o_title in [("tempo", "Tempo (`ln Dur`)"), ("rhythm_dev", "Rhythm Deviation (`||r_i - r_bar||_2`)")]:
            lines.append(f"### {o_title}")
            lines.append("")
            lines.append(
                "| Dataset | Dates | Strata | Novel / Repeat | CMH | 95% Date-Boot CI | Perm `p` | LODO Range | Equal-Date | Pos-OLS `beta_novel` (95% CI) | Types Same Sign |"
            )
            lines.append("| --- | ---: | ---: | ---: | ---: | :---: | ---: | :---: | ---: | :---: | ---: |")
            for d_key, d_label in ds_labels:
                cell = res[d_key][c_key][o_key]
                cmh = cell["cmh"]
                eq = cell["eq_date"]
                ols = cell["pos_ols_log"]
                pt = cell["per_type"]
                lines.append(
                    f"| {d_label} | {cell['n_dates']} | {cell['n_strata']} | "
                    f"{cell['n_novel']} / {cell['n_repeat']} | "
                    f"{fmt_num(cmh['estimate'])} | {fmt_ci(cmh['ci95'])} | {fmt_p(cmh['perm_p'])} | "
                    f"{fmt_ci(cmh['lodo_range'])} | {fmt_num(eq['estimate'])} | "
                    f"{fmt_num(ols['beta_novel'])} {fmt_ci(ols['ci95'])} | "
                    f"{pt['n_same_sign']}/{pt['n_types_tested']} |"
                )
            lines.append("")

    # Per-type breakdown for Primary A1 Rhythm & Tempo in S19A and S782M_ALL
    lines.append("## 4. Per-Type Heterogeneity on Primary Contrast A1")
    lines.append("")
    for d_key, d_label in [("S19A", "Dominica (`S19A`)"), ("S782M_ALL", "Mediterranean (`S782M_ALL`)")]:
        for o_key, o_label in [("tempo", "Tempo"), ("rhythm_dev", "Rhythm Deviation")]:
            pt_list = res[d_key]["A1_switch_in_within"][o_key]["per_type"]["types"]
            lines.append(f"### {d_label} — A1 {o_label} (types with `>= 2` dates and `>= 10` matched tokens)")
            lines.append("")
            lines.append("| CodaType | Dates | Strata | Novel | Repeat | CMH Estimate |")
            lines.append("| --- | ---: | ---: | ---: | ---: | ---: |")
            for item in pt_list[:12]:
                lines.append(
                    f"| `{item['coda_type']}` | {item['n_dates']} | {item['n_strata']} | "
                    f"{item['n_novel']} | {item['n_repeat']} | {fmt_num(item['cmh'])} |"
                )
            lines.append("")

    # Reproduction commands
    lines.append("## 5. Reproduction Commands")
    lines.append("")
    lines.append("```bash")
    lines.append("python3 -I experiments/coda-type-novelty-timing/score.py --self-test")
    lines.append('python3 -I experiments/coda-type-novelty-timing/score.py --data-dir "$WHALES2HUMAN_INPUTS"')
    lines.append('python3 -I experiments/coda-type-novelty-timing/check.py --data-dir "$WHALES2HUMAN_INPUTS"')
    lines.append("```")
    lines.append("")

    (exp_dir / "report.md").write_text("\n".join(lines), encoding="utf-8")

    # Build concise theory note at destination (theories/failed/coda-type-novelty-timing.md)
    s19_a1_t = res["S19A"]["A1_switch_in_within"]["tempo"]
    s78_a1_t = res["S782M_ALL"]["A1_switch_in_within"]["tempo"]
    s19_a1_r = res["S19A"]["A1_switch_in_within"]["rhythm_dev"]
    s78_a1_r = res["S782M_ALL"]["A1_switch_in_within"]["rhythm_dev"]
    c80_a1_r = res["S782M_CODAMAX80"]["A1_switch_in_within"]["rhythm_dev"]
    bal_a1_r = res["S782M_BAL"]["A1_switch_in_within"]["rhythm_dev"]
    hel_a1_r = res["S782M_HEL"]["A1_switch_in_within"]["rhythm_dev"]
    t33_a1_r = res["S782M_T3340"]["A1_switch_in_within"]["rhythm_dev"]
    s19_a3_t = res["S19A"]["A3_first_in_bout"]["tempo"]
    s78_a3_r = res["S782M_ALL"]["A3_first_in_bout"]["rhythm_dev"]
    s19_a2_t = res["S19A"]["A2_novel_all"]["tempo"]

    tlines: list[str] = []
    tlines.append("# Cross-ocean repetition-priming / novelty timing in sperm whale codas")
    tlines.append("")
    tlines.append(
        f"**Verdict: `{dec['verdict']}`** (exploratory reanalysis of familiar public catalogues `S19A` and `S782M`; no discovery status or progress bar changed). "
        f"[Frozen plan](../../experiments/coda-type-novelty-timing/plan.md) (`{FROZEN_PLAN_SHA}`) · "
        "[Full report](../../experiments/coda-type-novelty-timing/report.md) · "
        "[Scorer](../../experiments/coda-type-novelty-timing/score.py) · "
        "[Independent verifier](../../experiments/coda-type-novelty-timing/check.py) · "
        "[Results JSON](../../experiments/coda-type-novelty-timing/results.json)."
    )
    tlines.append("")
    tlines.append("## Question")
    tlines.append("")
    tlines.append(
        "Do newly switched-in sperm whale codas (`type_t != type_{t-1}`) differ systematically in tempo (`ln Dur`) or rhythm deviation from the stratum centroid (`||r_i - r_bar||_2`) relative to immediately repeated codas (`type_t == type_{t-1}`) of the exact same `(Date, Tag/File, CodaType)` stratum across Dominica DTAG (`S19A`, `Focal == 1`, `TsTo` bout gap `<= 10 s`, deduplicated via `tools/coda-pairs.csv`) and Mediterranean clean recordings (`S782M`, exact-duplicate Balearic rows removed)?"
    )
    tlines.append("")
    tlines.append("## Main Findings (Primary Contrast A1: Mid-Bout / Mid-File Switch-In vs. Repeat)")
    tlines.append("")
    tlines.append(
        f"1. **Tempo (`ln Dur`) — Null and opposite-signed across oceans:** "
        f"Dominica `S19A` CMH = `{fmt_num(s19_a1_t['cmh']['estimate'])}` (95% date-bootstrap CI `{fmt_ci(s19_a1_t['cmh']['ci95'])}`, perm `p = {fmt_p(s19_a1_t['cmh']['perm_p'])}`, `{s19_a1_t['n_dates']}` dates, `{s19_a1_t['n_strata']}` strata, `pos_ols = {fmt_num(s19_a1_t['pos_ols_log']['beta_novel'])}`, `{s19_a1_t['per_type']['n_same_sign']}/{s19_a1_t['per_type']['n_types_tested']}` coda types same sign); "
        f"Mediterranean `S782M` CMH = `{fmt_num(s78_a1_t['cmh']['estimate'])}` (95% CI `{fmt_ci(s78_a1_t['cmh']['ci95'])}`, perm `p = {fmt_p(s78_a1_t['cmh']['perm_p'])}`, `{s78_a1_t['n_dates']}` dates, `{s78_a1_t['n_strata']}` strata, `pos_ols = {fmt_num(s78_a1_t['pos_ols_log']['beta_novel'])}`)."
    )
    tlines.append(
        f"2. **Bout-position guard catches a Dominica onset confound:** "
        f"In `S19A`, first-in-bout codas (`A3`, `pos == 0`) are slower than repeats (`{fmt_num(s19_a3_t['cmh']['estimate'])}`, 95% CI `{fmt_ci(s19_a3_t['cmh']['ci95'])}`, `p = {fmt_p(s19_a3_t['cmh']['perm_p'])}`). Mixing `pos == 0` into `A2` (`novel_all`) yields `{fmt_num(s19_a2_t['cmh']['estimate'])}`, which reverses to `{fmt_num(s19_a2_t['pos_ols_log']['beta_novel'])}` once `ln(1 + pos_in_bout)` is controlled."
    )
    tlines.append(
        f"3. **Rhythm deviation (`||r_i - r_bar||_2`) — Strong in Dominica, weak/inconclusive in pooled Mediterranean:** "
        f"Dominica `S19A` shows noisier rhythms on mid-bout switch-ins: CMH = `{fmt_num(s19_a1_r['cmh']['estimate'])}` (95% CI `{fmt_ci(s19_a1_r['cmh']['ci95'])}`, perm `p = {fmt_p(s19_a1_r['cmh']['perm_p'])}`, LODO `{fmt_ci(s19_a1_r['cmh']['lodo_range'])}`, `pos_ols = {fmt_num(s19_a1_r['pos_ols_log']['beta_novel'])}`, `{s19_a1_r['per_type']['n_same_sign']}/{s19_a1_r['per_type']['n_types_tested']}` types positive). "
        f"Mediterranean `S782M` has the same positive sign but ~4× smaller magnitude and misses both the 95% CI and `p < 0.01` gates: CMH = `{fmt_num(s78_a1_r['cmh']['estimate'])}` (95% CI `{fmt_ci(s78_a1_r['cmh']['ci95'])}`, perm `p = {fmt_p(s78_a1_r['cmh']['perm_p'])}`, LODO `{fmt_ci(s78_a1_r['cmh']['lodo_range'])}`, `pos_ols = {fmt_num(s78_a1_r['pos_ols_log']['beta_novel'])}`; `BAL` `{fmt_num(bal_a1_r['cmh']['estimate'])}`, `HEL` `{fmt_num(hel_a1_r['cmh']['estimate'])}`; `T-3340` 33-row dedup `{fmt_num(t33_a1_r['cmh']['estimate'])}`, `p = {fmt_p(t33_a1_r['cmh']['perm_p'])}`). "
        f"Restricting `S782M` to high-confidence classifications (`codamax >= 0.80`) strengthens `A1` rhythm deviation to `{fmt_num(c80_a1_r['cmh']['estimate'])}` (95% CI `{fmt_ci(c80_a1_r['cmh']['ci95'])}`, `p = {fmt_p(c80_a1_r['cmh']['perm_p'])}`, `{c80_a1_r['per_type']['n_same_sign']}/{c80_a1_r['per_type']['n_types_tested']}` types positive), and `S782M` first-in-file (`A3`) rhythm deviation is `{fmt_num(s78_a3_r['cmh']['estimate'])}` (`p = {fmt_p(s78_a3_r['cmh']['perm_p'])}`)."
    )
    tlines.append("")
    tlines.append("## Next")
    tlines.append("")
    tlines.append(
        f"Test whether the Dominica mid-bout rhythm-deviation signal (`{fmt_num(s19_a1_r['cmh']['estimate'])}`, `p = {fmt_p(s19_a1_r['cmh']['perm_p'])}`) and the `S782M` `codamax >= 0.80` attenuation (`{fmt_num(c80_a1_r['cmh']['estimate'])}`, `p = {fmt_p(c80_a1_r['cmh']['perm_p'])}`) reflect single-caller vs. mixed-caller recording order by repeating this pre-registered rhythm-deviation contrast on an independent focal-tagged ocean dataset with verified caller identity and continuous timestamps."
    )
    tlines.append("")

    dest_path = repo_root / dec["destination"]
    dest_path.write_text("\n".join(tlines), encoding="utf-8")
    print(f"Wrote {exp_dir / 'report.md'} and {dest_path}")


if __name__ == "__main__":
    main()
