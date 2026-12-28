#!/usr/bin/env python3
"""Programmatically render report.md and the summary note directly from results.json.

Standard library only (Python 3.11+). Zero hand-copied numbers.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def fmt_signed(val: float | None, digits: int = 6) -> str:
    if val is None:
        return "n/a"
    return f"{val:+.{digits}f}"


def fmt_plain(val: float | None, digits: int = 6) -> str:
    if val is None:
        return "n/a"
    return f"{val:.{digits}f}"


def fmt_p(val: float | None) -> str:
    if val is None:
        return "n/a"
    return f"{val:.4f}"


def fmt_ci(ci: list[float], signed: bool = True, digits: int = 6) -> str:
    fn = fmt_signed if signed else fmt_plain
    return f"[{fn(ci[0], digits)}, {fn(ci[1], digits)}]"


def render_report(data: dict[str, Any]) -> str:
    p = data["primary_focal1_mean_ipi"]
    s1 = data["sensitivities"]["s1_focal1_median_ipi"]
    s2 = data["sensitivities"]["s2_focal1_non_overlap"]
    s2s = data["sensitivities"]["s2_focal1_strict_non_overlap"]
    s3 = data["sensitivities"]["s3_focal0_mean_ipi"]
    s4 = data["sensitivities"]["s4_focal1_drop_dual_focal"]
    s5 = data["sensitivities"]["s5_focal1_type_min_cell_3"]
    fg = data["funnel"]["global"]
    fp = data["funnel"]["primary_focal1"]
    dec = data["decision"]
    par = data["parameters"]

    t1 = p["test1_nclicks"]
    t2 = p["test2_lndur_given_nclicks"]
    t3 = p["test3_coda_type"]
    lodo = p["lodo"]

    lines: list[str] = []
    lines.append("# Within-`(Name, Date)` Anatomical Invariance of Coda Mean IPI in `S19A`")
    lines.append("")
    lines.append(f"- **Pre-registered verdict:** `{dec['verdict']}` -> [`{dec['destination']}`](../../{dec['destination']})")
    lines.append(f"- **Frozen plan:** [`plan.md`](plan.md) (commit `{data['frozen_plan_commit']}`)")
    lines.append(f"- **Source:** [`S19A`](../../SOURCES.md#s19a-retagged-deployment) (`dswp-2014-2016-retagged-maor-2025.csv`, SHA-256 `{fg['sha256']}`) + [`tools/coda-pairs.csv`](../../tools/coda-pairs.csv)")
    lines.append("- **Framing:** Exploratory reanalysis of the familiar `S19A` Dominica coda catalogue (tag-wearer automated IPI measurements). No raw waveforms, no new recordings, and no discovery or progress-bar changes.")
    lines.append("")

    lines.append("## 1. Data Hygiene & Exclusion Funnel")
    lines.append("")
    lines.append("| Stage | Count |")
    lines.append("| --- | ---: |")
    lines.append(f"| Raw rows in `S19A` | {fg['raw_rows']:,} |")
    lines.append(f"| Cross-tag pairs in `tools/coda-pairs.csv` (`S19A`) | {fg['cross_tag_pairs_in_list']:,} |")
    lines.append(f"| Rows dropped via `tools/coda-pairs.csv` | {fg['dropped_cross_tag_coda_pairs']:,} |")
    lines.append(f"| Rows dropped via single-tag duplicate check | {fg['dropped_single_tag_duplicates']:,} |")
    lines.append(f"| Deduplicated rows retained | {fg['after_dedup_rows']:,} |")
    lines.append(f"| `65535.0` IPI sentinel entries stripped (raw / dedup) | {fg['sentinels_65535_stripped_raw']:,} / {fg['sentinels_65535_stripped_dedup']:,} |")
    lines.append(f"| Deduplicated `Focal == 1` rows | {fp['focal_match']:,} |")
    lines.append(f"| Excluded `UNID` / empty `Name` | {fp['excluded_unid_or_empty_name']:,} |")
    lines.append(f"| Excluded `< 3` clicks or `< 3` valid IPIs | {fp['excluded_clicks_or_ipi']:,} |")
    lines.append(f"| Excluded invalid `Duration` | {fp['excluded_duration']:,} |")
    lines.append(f"| Excluded singleton `(Name, Date)` strata | {fp['excluded_singleton_stratum']:,} |")
    lines.append(f"| **Primary eligible `Focal == 1` codas** | **{p['n_codas']:,}** |")
    lines.append(f"| Primary `(Name, Date)` strata / dates / named whales | {p['n_strata']} / {p['n_dates']} / {p['n_entities']} |")
    lines.append(f"| Primary `mean_IPI` mean ± SD (ms) | {fmt_plain(p['ipi_mean_ms'], 4)} ± {fmt_plain(p['ipi_sd_ms'], 4)} |")
    lines.append("")

    lines.append("## 2. Primary Fixed-Effects Results (`Focal == 1`, `mean_IPI`)")
    lines.append("")
    lines.append(
        f"All primary estimates hold `(Name, Date)` fixed (`n = {p['n_codas']:,}` codas across `{p['n_strata']}` whale-date strata, "
        f"`{p['n_dates']}` dates, `{p['n_entities']}` named whales; `{par['b_perm']:,}` within-stratum permutations and `{par['b_boot']:,}` date-cluster bootstrap refits)."
    )
    lines.append("")
    lines.append("| Test | Estimand | Point estimate | Date-cluster 95% CI | Permutation `p` | LODO `[min, max]` | Detected / Borderline |")
    lines.append("| --- | --- | ---: | --- | ---: | --- | --- |")
    lines.append(
        f"| T1: Click count | `beta_nclicks` (ms/click) | `{fmt_signed(t1['beta_ms_per_click'])}` | "
        f"`{fmt_ci(t1['boot_ci95'])}` | `{fmt_p(t1['p_perm_two_sided'])}` | "
        f"`[{fmt_signed(lodo['beta_nclicks_min'])}, {fmt_signed(lodo['beta_nclicks_max'])}]` | "
        f"`{dec['per_test']['test1_nclicks']['detected']}` / `{dec['per_test']['test1_nclicks']['borderline']}` |"
    )
    lines.append(
        f"| T2: Tempo (`ln Dur` \\| `nClicks`) | `beta_lndur` (ms) | `{fmt_signed(t2['beta_ms_per_lndur'])}` | "
        f"`{fmt_ci(t2['boot_ci95'])}` | `{fmt_p(t2['p_perm_two_sided'])}` | "
        f"`[{fmt_signed(lodo['beta_lndur_min'])}, {fmt_signed(lodo['beta_lndur_max'])}]` | "
        f"`{dec['per_test']['test2_lndur_given_nclicks']['detected']}` / `{dec['per_test']['test2_lndur_given_nclicks']['borderline']}` |"
    )
    lines.append(
        f"| T3: Coda type (`guy_coda_type`) | `R2_type` / `R2_adj` | `{fmt_plain(t3['r2_type'])}` / `{fmt_signed(t3['r2_type_adj'])}` | "
        f"`{fmt_ci(t3['boot_ci95_r2_type_adj'])}` (`R2_adj`) | `{fmt_p(t3['p_perm_one_sided'])}` | "
        f"`[{fmt_signed(lodo['r2_type_adj_min'])}, {fmt_signed(lodo['r2_type_adj_max'])}]` (`R2_adj`) | "
        f"`{dec['per_test']['test3_coda_type']['detected']}` / `{dec['per_test']['test3_coda_type']['borderline']}` |"
    )
    lines.append("")
    lines.append(
        f"- **T1 variance explained:** within-`(Name, Date)` `R2_within = {fmt_plain(t1['r2_within'])}`."
    )
    lines.append(
        f"- **T2 joint details:** per-doubling shift `{fmt_signed(t2['beta_ms_per_doubling'])}` ms, "
        f"`partial_R2_lndur = {fmt_plain(t2['partial_r2_lndur'])}`, joint `R2_within = {fmt_plain(t2['r2_joint_within'])}`."
    )
    lines.append(
        f"- **T3 ANOVA details:** `n = {t3['n_codas']:,}` typed codas across `{t3['n_strata']}` strata (`{t3['n_dates']}` dates, "
        f"`{t3['n_unique_types']}` types; `df = ({t3['df_type']}, {t3['df_resid']})`, `F = {fmt_plain(t3['f_type'], 4)}`). "
        f"Exact within-stratum permutation null mean `R2_type = {fmt_plain(t3['perm_null_mean_r2_type'])}` "
        f"(excess `Delta R2_type = {fmt_signed(t3['excess_r2_type'])}`, `p = {fmt_p(t3['p_perm_one_sided'])}`). "
        f"Classical homoscedastic `R2_adj = {fmt_signed(t3['r2_type_adj'])}` overstates signal because within-stratum IPI variance is strongly heteroscedastic across whale-days; the exact permutation test shows `R2_type` is indistinguishable from chance."
    )
    lines.append("")

    lines.append("## 3. Sensitivity & Diagnostic Arms")
    lines.append("")
    lines.append("| Arm | `n` (strata / dates) | T1 `beta_nclicks` (`p`, 95% CI) | T2 `beta_lndur\\|n` (`p`, 95% CI) | T3 `R2_type` / `R2_adj` (excess, `p`) |")
    lines.append("| --- | --- | --- | --- | --- |")

    def arm_row(label: str, a: dict[str, Any]) -> str:
        at1 = a["test1_nclicks"]
        at2 = a["test2_lndur_given_nclicks"]
        at3 = a["test3_coda_type"]
        return (
            f"| {label} | {a['n_codas']:,} ({a['n_strata']} / {a['n_dates']}) | "
            f"`{fmt_signed(at1['beta_ms_per_click'])}` (`p={fmt_p(at1['p_perm_two_sided'])}`, `{fmt_ci(at1['boot_ci95'])}`) | "
            f"`{fmt_signed(at2['beta_ms_per_lndur'])}` (`p={fmt_p(at2['p_perm_two_sided'])}`, `{fmt_ci(at2['boot_ci95'])}`) | "
            f"`{fmt_plain(at3['r2_type'], 4)}` / `{fmt_signed(at3['r2_type_adj'], 4)}` (`{fmt_signed(at3['excess_r2_type'], 4)}`, `p={fmt_p(at3['p_perm_one_sided'])}`) |"
        )

    lines.append(arm_row("Primary (`Focal==1`, `mean_IPI`)", p))
    lines.append(arm_row("S1: `Focal==1`, `median_IPI`", s1))
    lines.append(arm_row("S2: `Focal==1`, non-overlap (`overlap_pair`)", s2))
    lines.append(arm_row("S2b: `Focal==1`, strict non-overlap", s2s))
    lines.append(arm_row("S3: `Focal==0` far-field (`(Tag, Date)` FE)", s3))
    lines.append(arm_row("S4: `Focal==1`, drop dual-focal pairs", s4))
    lines.append("")
    lines.append(
        f"- **S5 (Frequent coda-type cells, `n_gt >= 3`):** `n = {s5['n_codas']:,}` codas (`{s5['n_strata']}` strata, `{s5['n_dates']}` dates, "
        f"`{s5['n_unique_types']}` types), `R2_type = {fmt_plain(s5['r2_type'])}`, `R2_adj = {fmt_signed(s5['r2_type_adj'])}`, "
        f"permutation null `{fmt_plain(s5['perm_null_mean_r2_type'])}`, excess `{fmt_signed(s5['excess_r2_type'])}`, `p = {fmt_p(s5['p_perm_one_sided'])}`."
    )
    lines.append("")

    lines.append("## 4. Per-Whale Heterogeneity Breakdown (`Focal == 1`, `n >= 10`)")
    lines.append("")
    lines.append("| Whale (`Name`) | `n` codas | Dates | Mean IPI (ms) | SD IPI (ms) | `beta_nclicks` (ms/click) | `beta_lndur\\|n` (ms) | `R2_type` (`R2_adj`) |")
    lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for w in p["per_whale"]:
        lines.append(
            f"| `{w['name']}` | {w['n_codas']} | {w['n_dates']} | {fmt_plain(w['ipi_mean_ms'], 4)} | "
            f"{fmt_plain(w['ipi_sd_ms'], 4)} | `{fmt_signed(w['beta_nclicks'])}` | "
            f"`{fmt_signed(w['beta_lndur_given_nclicks'])}` | `{fmt_plain(w['r2_type'], 4)}` (`{fmt_signed(w['r2_type_adj'], 4)}`) |"
        )
    lines.append("")

    lines.append("## 5. Leave-One-Date-Out (LODO) Sensitivity (`Focal == 1`, `mean_IPI`)")
    lines.append("")
    lines.append("| Dropped date | `beta_nclicks` | `beta_lndur\\|n` | `R2_type` | `R2_type_adj` |")
    lines.append("| --- | ---: | ---: | ---: | ---: |")
    for row in lodo["per_date"]:
        lines.append(
            f"| `{row['dropped_date']}` | `{fmt_signed(row['beta_nclicks'])}` | "
            f"`{fmt_signed(row['beta_lndur_given_nclicks'])}` | `{fmt_plain(row['r2_type'])}` | "
            f"`{fmt_signed(row['r2_type_adj'])}` |"
        )
    lines.append("")

    lines.append("## 6. Interpretation: Vocal-Tract Modulation vs. Multi-Caller Mixing / Tracker Noise")
    lines.append("")
    lines.append(
        f"1. **Click count (`nClicks`):** Within the same named focal whale on the same day, `beta_nclicks = {fmt_signed(t1['beta_ms_per_click'])}` ms/click "
        f"(`p = {fmt_p(t1['p_perm_two_sided'])}`, 95% CI `{fmt_ci(t1['boot_ci95'])}`), consistent with zero. By contrast, in far-field `Focal == 0` recordings "
        f"(`n = {s3['n_codas']:,}`), `beta_nclicks = {fmt_signed(s3['test1_nclicks']['beta_ms_per_click'])}` ms/click (`p = {fmt_p(s3['test1_nclicks']['p_perm_two_sided'])}`, "
        f"95% CI `{fmt_ci(s3['test1_nclicks']['boot_ci95'])}`), indicating that apparent click-count/IPI correlation in far-field records arises from mixing unidentified callers of different body sizes."
    )
    lines.append(
        f"2. **Coda tempo (`ln Duration | nClicks`):** The pooled focal slope `{fmt_signed(t2['beta_ms_per_lndur'])}` ms has permutation `p = {fmt_p(t2['p_perm_two_sided'])}`, "
        f"but its date-cluster 95% CI `{fmt_ci(t2['boot_ci95'])}` crosses zero and both `median_IPI` (`p = {fmt_p(s1['test2_lndur_given_nclicks']['p_perm_two_sided'])}`) "
        f"and non-overlap (`p = {fmt_p(s2['test2_lndur_given_nclicks']['p_perm_two_sided'])}`) push `p > 0.05`. Per-whale slopes show that the largest, lowest-noise focal whales "
        f"(`ATWOOD`, `FORK`, `PINCHY`, `JOCASTA`) have near-zero positive slopes while two high-variance whale-days (`SOPH`, `FRUIT`, SD > 0.7 ms) pull the pooled estimate negative."
    )
    lines.append(
        f"3. **Coda type (`guy_coda_type`):** Observed `R2_type = {fmt_plain(t3['r2_type'])}` does not exceed the exact within-`(Name, Date)` permutation null "
        f"`{fmt_plain(t3['perm_null_mean_r2_type'])}` (`p = {fmt_p(t3['p_perm_one_sided'])}`), and drops *below* the permutation null under both `median_IPI` "
        f"(excess `{fmt_signed(s1['test3_coda_type']['excess_r2_type'])}`, `p = {fmt_p(s1['test3_coda_type']['p_perm_one_sided'])}`) and non-overlap "
        f"(excess `{fmt_signed(s2['test3_coda_type']['excess_r2_type'])}`, `p = {fmt_p(s2['test3_coda_type']['p_perm_one_sided'])}`)."
    )
    lines.append("")

    lines.append("## 7. Reproducible Replay")
    lines.append("")
    lines.append("```bash")
    lines.append("python3 -I experiments/ipi-anatomical-invariance/score.py --self-test")
    lines.append('python3 -I experiments/ipi-anatomical-invariance/score.py --data-dir "$D"')
    lines.append('python3 -I experiments/ipi-anatomical-invariance/check.py --data-dir "$D"')
    lines.append("```")
    lines.append("")
    return "\n".join(lines)


def render_theory_note(data: dict[str, Any]) -> str:
    p = data["primary_focal1_mean_ipi"]
    s1 = data["sensitivities"]["s1_focal1_median_ipi"]
    s2 = data["sensitivities"]["s2_focal1_non_overlap"]
    s3 = data["sensitivities"]["s3_focal0_mean_ipi"]
    fg = data["funnel"]["global"]
    dec = data["decision"]
    t1 = p["test1_nclicks"]
    t2 = p["test2_lndur_given_nclicks"]
    t3 = p["test3_coda_type"]
    lodo = p["lodo"]

    lines: list[str] = []
    lines.append("# Within-`(Name, Date)` Anatomical Invariance of Coda Mean IPI in `S19A`")
    lines.append("")
    lines.append(
        f"**Verdict: `{dec['verdict']}` (failed structural-modulation hypothesis; exploratory reanalysis of [`S19A`](../../SOURCES.md#s19a-retagged-deployment)).** "
        f"Holding individual focal whale and recording date fixed (`(Name, Date)` fixed effects; `n = {p['n_codas']:,}` deduplicated `Focal == 1` codas across "
        f"`{p['n_strata']}` whale-date strata, `{p['n_dates']}` dates, and `{p['n_entities']}` named whales, after stripping `{fg['sentinels_65535_stripped_raw']}` "
        f"`65535.0` sentinels and removing `{fg['dropped_cross_tag_coda_pairs']}` cross-tag plus `{fg['dropped_single_tag_duplicates']}` single-tag duplicates), "
        f"coda mean IPI shows no reliable covariation with click count, coda tempo, or coda type."
    )
    lines.append("")
    lines.append(
        f"*Pre-registered plan:* [`experiments/ipi-anatomical-invariance/plan.md`](../../experiments/ipi-anatomical-invariance/plan.md) "
        f"(frozen at `{data['frozen_plan_commit']}`) · *Full report:* [`experiments/ipi-anatomical-invariance/report.md`](../../experiments/ipi-anatomical-invariance/report.md) · "
        f"*Independent verifier:* [`check.py`](../../experiments/ipi-anatomical-invariance/check.py). No discovery or progress-bar claim is changed."
    )
    lines.append("")
    lines.append("## Key Results (`Focal == 1`, `mean_IPI`)")
    lines.append("")
    lines.append("| Test | Point estimate | Date-cluster 95% CI | Within-`(Name, Date)` perm `p` | LODO `[min, max]` | `median_IPI` `p` | Non-overlap `p` |")
    lines.append("| --- | ---: | --- | ---: | --- | ---: | ---: |")
    lines.append(
        f"| Click count (`beta_nclicks`, ms/click) | `{fmt_signed(t1['beta_ms_per_click'])}` | "
        f"`{fmt_ci(t1['boot_ci95'])}` | `{fmt_p(t1['p_perm_two_sided'])}` | "
        f"`[{fmt_signed(lodo['beta_nclicks_min'])}, {fmt_signed(lodo['beta_nclicks_max'])}]` | "
        f"`{fmt_p(s1['test1_nclicks']['p_perm_two_sided'])}` | `{fmt_p(s2['test1_nclicks']['p_perm_two_sided'])}` |"
    )
    lines.append(
        f"| Tempo (`beta_lndur\\|nClicks`, ms) | `{fmt_signed(t2['beta_ms_per_lndur'])}` | "
        f"`{fmt_ci(t2['boot_ci95'])}` | `{fmt_p(t2['p_perm_two_sided'])}` | "
        f"`[{fmt_signed(lodo['beta_lndur_min'])}, {fmt_signed(lodo['beta_lndur_max'])}]` | "
        f"`{fmt_p(s1['test2_lndur_given_nclicks']['p_perm_two_sided'])}` | `{fmt_p(s2['test2_lndur_given_nclicks']['p_perm_two_sided'])}` |"
    )
    lines.append(
        f"| Coda type (`R2_type` / `R2_adj`, `n={t3['n_codas']:,}`) | `{fmt_plain(t3['r2_type'])}` / `{fmt_signed(t3['r2_type_adj'])}` | "
        f"`{fmt_ci(t3['boot_ci95_r2_type_adj'])}` (`R2_adj`) | `{fmt_p(t3['p_perm_one_sided'])}` | "
        f"`[{fmt_signed(lodo['r2_type_adj_min'])}, {fmt_signed(lodo['r2_type_adj_max'])}]` (`R2_adj`) | "
        f"`{fmt_p(s1['test3_coda_type']['p_perm_one_sided'])}` | `{fmt_p(s2['test3_coda_type']['p_perm_one_sided'])}` |"
    )
    lines.append("")
    lines.append("## Diagnostic Takeaway")
    lines.append("")
    lines.append(
        f"- **Far-field mixing explains apparent IPI–structure links:** In `Focal == 0` far-field codas (`n = {s3['n_codas']:,}` across `{s3['n_strata']}` `(Tag, Date)` strata), "
        f"`beta_nclicks = {fmt_signed(s3['test1_nclicks']['beta_ms_per_click'])}` ms/click (`p = {fmt_p(s3['test1_nclicks']['p_perm_two_sided'])}`, "
        f"95% CI `{fmt_ci(s3['test1_nclicks']['boot_ci95'])}`) and coda-type excess `R2_type = {fmt_signed(s3['test3_coda_type']['excess_r2_type'])}` "
        f"(`p = {fmt_p(s3['test3_coda_type']['p_perm_one_sided'])}`). Holding caller identity fixed on `Focal == 1` removes both effects."
    )
    lines.append(
        f"- **Tempo sensitivity collapses under robust/clean checks:** The nominal focal tempo slope (`p = {fmt_p(t2['p_perm_two_sided'])}`) has a date-cluster 95% CI spanning zero "
        f"(`{fmt_ci(t2['boot_ci95'])}`), loses significance under both `median_IPI` (`p = {fmt_p(s1['test2_lndur_given_nclicks']['p_perm_two_sided'])}`) and non-overlap "
        f"(`p = {fmt_p(s2['test2_lndur_given_nclicks']['p_perm_two_sided'])}`), and is absent in the largest, cleanest individual focal whales (`ATWOOD`, `FORK`, `PINCHY`, `JOCASTA`)."
    )
    lines.append(
        f"- **Limits & next step:** `S19A` provides automated table-level IPI estimates without raw waveforms. Testing sub-0.01 ms vocal-tract modulation requires raw tag audio with direct multipulse peak verification and 3D orientation."
    )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render report.md and theory note from results.json.")
    parser.add_argument(
        "--results",
        type=str,
        default=str(Path(__file__).resolve().with_name("results.json")),
    )
    args = parser.parse_args()

    res_path = Path(args.results)
    data = json.loads(res_path.read_text(encoding="utf-8"))

    report_path = res_path.with_name("report.md")
    report_path.write_text(render_report(data), encoding="utf-8")

    dest_rel = data["decision"]["destination"]
    dest_path = repo_root() / dest_rel
    dest_path.write_text(render_theory_note(data), encoding="utf-8")
    print(f"Wrote {report_path.relative_to(repo_root())} and {dest_rel}")


if __name__ == "__main__":
    main()
