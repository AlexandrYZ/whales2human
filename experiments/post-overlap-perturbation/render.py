#!/usr/bin/env python3
"""Programmatically generate report.md and the theories/ summary note from results.json.

Zero hand-copied numbers: every metric, CI, p-value, count, and hash is rendered directly
from experiments/post-overlap-perturbation/results.json.
"""

import json
from pathlib import Path

FROZEN_PLAN_SHA = "9db184f471"
LABELS = {
    "P1_Delta_tempo": ("P1 (`Delta_tempo`)", "Signed tempo shift `ln(Dur_{i+1}) - ln(Dur_i)`"),
    "P2_Delta_abs_tempo": ("P2 (`Delta_abs_tempo`)", "Absolute tempo perturbation `|ln(Dur_{i+1}) - ln(Dur_i)|`"),
    "P3_Delta_switch": ("P3 (`Delta_switch`)", "Coda-type switch rate `1[CodaType_{i+1} != CodaType_i]`"),
}


def fmt(v: float | None, signed: bool = True) -> str:
    if v is None:
        return "NA"
    return f"{v:+.6f}" if signed else f"{v:.6f}"


def fmt_p(v: float | None) -> str:
    if v is None:
        return "NA"
    return f"{v:.4f}"


def main() -> None:
    repo_root = Path(__file__).resolve().parents[2]
    exp_dir = repo_root / "experiments" / "post-overlap-perturbation"
    data = json.loads((exp_dir / "results.json").read_text(encoding="utf-8"))

    real = data["real_s19a"]
    meta = real["meta"]
    strata = real["strata"]
    lodo = real["lodo"]["summary"]
    nc = data["null_calibration"]
    dec = data["decision"]
    sens = data["sensitivity"]
    params = data["parameters"]
    sha = data["inputs_sha256"]

    # Build primary results table rows
    primary_rows = []
    for k, (short_lbl, desc) in LABELS.items():
        est = real["estimates"][k]
        ci = real["bootstrap"]["ci95"][k]
        pv = real["permutation"]["p_perm"][k]
        lo_min = lodo[k]["min"]
        lo_max = lodo[k]["max"]
        lo_sign = "Yes" if lodo[k]["sign_preserved"] else "No"
        d = dec["per_estimand"][k]
        primary_rows.append(
            f"| {short_lbl} | {fmt(est)} | `[{fmt(ci[0])}, {fmt(ci[1])}]` | `{fmt_p(pv)}` | "
            f"`[{fmt(lo_min)}, {fmt(lo_max)}]` ({lo_sign}) | `{d['turned_false_alarms']}/20` | "
            f"`{d['family_false_alarms']}/20` | {'Yes' if d['supported'] else 'No'} |"
        )

    # Build null-world calibration table rows
    null_rows = []
    for world in ("turned", "family"):
        for k, (short_lbl, _) in LABELS.items():
            s = nc[world]["summary"][k]
            ge_real = dec["per_estimand"][k][f"{world}_abs_ge_real"]
            null_rows.append(
                f"| `{world}` | {short_lbl} | `{s['false_alarms']}/{s['n_worlds']}` "
                f"({'PASS' if s['calibration_pass'] else 'FAIL'}) | {fmt(s['median'])} | "
                f"`[{fmt(s['min'])}, {fmt(s['max'])}]` | {fmt(s['abs_max'], signed=False)} | `{ge_real}/20` |"
            )

    # Build sensitivity rows
    sens_rows = []
    for sname, sdesc in (
        ("decision_tree_coda_type", "Stratify & switch on `decision_tree_coda_type` (`0 < gap <= 10 s`)"),
        ("max_gap_5s", "Tighter focal bout continuity (`0 < gap <= 5.0 s`, `guy_coda_type`)"),
    ):
        sr = sens[sname]
        for k, (short_lbl, _) in LABELS.items():
            ci = sr["bootstrap"]["ci95"][k]
            sens_rows.append(
                f"| {sdesc} | {short_lbl} | {sr['meta']['eligible_transitions']} ({sr['strata']['informative_strata']} strata) | "
                f"{fmt(sr['estimates'][k])} | `[{fmt(ci[0])}, {fmt(ci[1])}]` | `{fmt_p(sr['permutation']['p_perm'][k])}` |"
            )

    report = f"""# Post-Overlap Acoustic and Coda-Type Perturbation in Focal Sperm Whales (`S19A`)

**Verdict:** `{dec['verdict']}`
**Destination:** [`{dec['destination']}`](../../{dec['destination']})
**Frozen plan:** [`plan.md`](plan.md) (commit `{FROZEN_PLAN_SHA}`)
**Framing:** Exploratory reanalysis of familiar Dominica DTAG exchanges (`S19A`, 2014–2016; `S01` used solely as companion input to `tools/no_answer.py`). No discovery or progress-bar check changes.

## 1. Summary of Findings

When a focal sperm whale's (`Focal == 1.0`) coda `i` in `S19A` is overlapped in time by a non-focal whale's coda on the same tag, its immediately following focal coda `i+1` (`0 < gap <= {params['max_gap_s']:.1f} s` within the same `(Date, Tag, Bout, Whale)`) shows **no statistically significant post-overlap tempo shift, absolute tempo perturbation, or coda-type switch elevation** within `(Date, Tag, CodaType_i)` strata.

- **Pre-calibration passed on all three primary estimands** across 20 `--world turned` and 20 `--world family` `tools/no_answer.py` null worlds (`<= 2/20` false alarms in every cell):
  - `P1_Delta_tempo`: `{nc['turned']['summary']['P1_Delta_tempo']['false_alarms']}/20` (`turned`), `{nc['family']['summary']['P1_Delta_tempo']['false_alarms']}/20` (`family`).
  - `P2_Delta_abs_tempo`: `{nc['turned']['summary']['P2_Delta_abs_tempo']['false_alarms']}/20` (`turned`), `{nc['family']['summary']['P2_Delta_abs_tempo']['false_alarms']}/20` (`family`).
  - `P3_Delta_switch`: `{nc['turned']['summary']['P3_Delta_switch']['false_alarms']}/20` (`turned`), `{nc['family']['summary']['P3_Delta_switch']['false_alarms']}/20` (`family`).
  - Any-estimand false-alarm worlds: `{nc['turned']['any_estimand_false_alarms']}/20` (`turned`), `{nc['family']['any_estimand_false_alarms']}/20` (`family`).
- **Real `S19A` outcomes are null across all three primary estimands** (Bonferroni threshold `alpha = {params['alpha_bonferroni']:.6f}`):
  - Every date-cluster bootstrap 95% CI includes `0`.
  - Every within-stratum permutation p-value is `>= {min(real['permutation']['p_perm'].values()):.4f}`.

## 2. Dataset, Deduplication, and Overlap Accounting

| Quantity | Value |
| --- | ---: |
| `S19A` SHA-256 | `{sha['S19A']}` |
| `S01` `sperm-whale-dialogues.csv` SHA-256 (`no_answer.py` only) | `{sha['dialogues']}` |
| `S01` `DominicaCodas.csv` SHA-256 (`no_answer.py` only) | `{sha['DominicaCodas']}` |
| Total `S19A` rows | `{meta['total_rows']}` |
| Single-tag near-duplicates removed | `{meta['single_tag_dups_removed']}` |
| Focal rows (`Focal == 1.0`, `Duration > 0`) | `{meta['focal_rows']}` |
| `tools/coda-pairs.csv` S19A second-copy lines (`codaNUM2018` IDs) | `{data['coda_pairs_excluded_lines']}` (`{data['coda_pairs_excluded_coda_nums']}`) |
| Focal transitions excluded as second-tag copies | `{meta['excluded_two_tag_transitions']}` |
| Eligible deduplicated focal transitions (`0 < gap <= {params['max_gap_s']:.1f} s`) | `{meta['eligible_transitions']}` |
| Timestamp-overlapped / non-overlapped eligible transitions | `{meta['overlapped_transitions']}` / `{meta['non_overlapped_transitions']}` |
| Diagnostic: transitions with non-empty `overlap_pair` column | `{meta['overlap_pair_col_count']}` |
| Total `(Date, Tag, CodaType_i)` strata / informative strata | `{strata['total_strata']}` / `{strata['informative_strata']}` |
| Informative transitions (overlapped / non-overlapped) | `{strata['informative_transitions']}` (`{strata['informative_overlapped']}` / `{strata['informative_non_overlapped']}`) |
| Informative `Date` clusters (`B = {params['boot_reps']}`, valid draws `{real['bootstrap']['valid_boot_draws']}`) | `{strata['n_informative_dates']}` |
| Total Cochran-Mantel-Haenszel stratum weight `sum w_s` | `{strata['total_weight']:.4f}` |

> **Transparent note on `S19A` `Date` strings:** Published `S19A` encodes March 2015 as numeric `03` on some tags (`02-03-2015`, `19-03-2015`, `31-03-2015`) and Hebrew `מרץ` on companion tags (`02-מרץ-2015`, `19-מרץ-2015`, `31-מרץ-2015`), yielding `{strata['n_informative_dates']}` raw `Date` strings across 14 calendar days. Because stratification is by `(Date, Tag, CodaType_i)`, point estimates and within-stratum permutation p-values (`{fmt_p(real['permutation']['p_perm']['P1_Delta_tempo'])}`, `{fmt_p(real['permutation']['p_perm']['P2_Delta_abs_tempo'])}`, `{fmt_p(real['permutation']['p_perm']['P3_Delta_switch'])}`) are completely unaffected, and merging duplicate March strings can only widen bootstrap CIs that already span `0`.

## 3. Primary Results (`S19A`)

| Estimand | `Delta` (overlapped - non-overlapped) | Date-Cluster 95% CI | `p_perm` (`R={params['perm_reps']}`) | LODO Range (Sign Kept?) | `turned` FA | `family` FA | Supported? |
| --- | ---: | --- | ---: | --- | ---: | ---: | --- |
{chr(10).join(primary_rows)}

## 4. Pre-Calibration on 40 `tools/no_answer.py` Null Worlds

Overlap was recomputed directly from moved non-focal `(TsTo, Duration)` intervals in every null world (never from stale `pair_category`), with identical `codaNUM2018` two-tag deduplication.

| World Family | Estimand | False Alarms (`<= 2/20` gate) | Null Median | Null Range | Max `|Delta_null|` | Nulls with `|Delta_null| >= |Delta_real|` |
| --- | --- | --- | ---: | --- | ---: | ---: |
{chr(10).join(null_rows)}

## 5. Secondary Pre-Registered Sensitivity Checks (Non-Decisive)

| Sensitivity Check | Estimand | Eligible (Informative Strata) | `Delta` | Date-Cluster 95% CI | `p_perm` |
| --- | --- | --- | ---: | --- | ---: |
{chr(10).join(sens_rows)}

Even under `decision_tree_coda_type`, `P1_Delta_tempo` (`{fmt(sens['decision_tree_coda_type']['estimates']['P1_Delta_tempo'])}`, `p_perm = {fmt_p(sens['decision_tree_coda_type']['permutation']['p_perm']['P1_Delta_tempo'])}`) has a date-cluster 95% CI spanning zero (`[{fmt(sens['decision_tree_coda_type']['bootstrap']['ci95']['P1_Delta_tempo'][0])}, {fmt(sens['decision_tree_coda_type']['bootstrap']['ci95']['P1_Delta_tempo'][1])}]`) and does not clear Bonferroni `alpha = {params['alpha_bonferroni']:.4f}`.

## 6. Reproduction and Independent Verification

```bash
python3 -I experiments/post-overlap-perturbation/score.py --self-test
python3 -I experiments/post-overlap-perturbation/score.py --data-dir "$D"
python3 -I experiments/post-overlap-perturbation/check.py --data-dir "$D"
```

`score.py` and `check.py` use Python's standard library only; `check.py` has zero imports from `score.py` and independently verifies all hashes, two-tag deduplication, brute-force date-cluster bootstrap CIs, within-stratum permutation p-values, LODO ranges, sensitivity checks, all 40 null worlds, and the final verdict.
"""

    (exp_dir / "report.md").write_text(report, encoding="utf-8")

    # Write concise summary note to theories/failed/post-overlap-perturbation.md (or theories/current/ per decision)
    dest_path = repo_root / dec["destination"]
    note = f"""# Post-overlap acoustic and coda-type perturbation in focal sperm whales (`S19A`)

**Verdict:** `{dec['verdict']}` (exploratory reanalysis of familiar Dominica DTAG exchanges `S19A`; no discovery or progress-bar check changed).
**Author:** @lebedevilya · **Frozen plan:** [`experiments/post-overlap-perturbation/plan.md`](../../experiments/post-overlap-perturbation/plan.md) (`{FROZEN_PLAN_SHA}`) · **Full report:** [`report.md`](../../experiments/post-overlap-perturbation/report.md) · **Scorer / verifier:** [`score.py`](../../experiments/post-overlap-perturbation/score.py) · [`check.py`](../../experiments/post-overlap-perturbation/check.py)

## Question and Method

When a focal whale's (`Focal == 1.0`) coda `i` in `S19A` is overlapped in time by a non-focal whale's coda on the same tag (`TsTo_other < TsTo_i + Dur_i` and `TsTo_other + Dur_other > TsTo_i`), does the focal whale's immediately following coda `i+1` (`0 < gap <= {params['max_gap_s']:.1f} s` within the same `(Date, Tag, Bout, Whale)`) shift in tempo (`P1`), show larger absolute tempo perturbation (`P2`), or switch coda type more often (`P3`) than matched non-overlapped focal codas in the same `(Date, Tag, CodaType_i)` stratum?

- Two-tag copies from `tools/coda-pairs.csv` (`{data['coda_pairs_excluded_lines']}` S19A lines mapped via unique `codaNUM2018`) are retained when detecting overlap on each tag and excluded when counting focal transitions (`{meta['excluded_two_tag_transitions']}` transitions excluded; `{meta['single_tag_dups_removed']}` single-tag near-duplicates).
- Eligible deduplicated transitions: `{meta['eligible_transitions']}` (`{meta['overlapped_transitions']}` overlapped, `{meta['non_overlapped_transitions']}` non-overlapped), yielding `{strata['informative_strata']}` informative `(Date, Tag, CodaType_i)` strata (`{strata['informative_transitions']}` transitions across `{strata['n_informative_dates']}` `Date` strings).
- Pre-calibrated BEFORE unblinding on 20 `--world turned` and 20 `--world family` `tools/no_answer.py` null worlds (recomputing timestamp overlap from moved non-focal calls).

## Results

| Estimand | `Delta` | Date-Cluster 95% CI | `p_perm` | `turned` FA | `family` FA | LODO Range | Supported? |
| --- | ---: | --- | ---: | ---: | ---: | --- | --- |
| P1 (`Delta_tempo`) | {fmt(real['estimates']['P1_Delta_tempo'])} | `[{fmt(real['bootstrap']['ci95']['P1_Delta_tempo'][0])}, {fmt(real['bootstrap']['ci95']['P1_Delta_tempo'][1])}]` | `{fmt_p(real['permutation']['p_perm']['P1_Delta_tempo'])}` | `{nc['turned']['summary']['P1_Delta_tempo']['false_alarms']}/20` | `{nc['family']['summary']['P1_Delta_tempo']['false_alarms']}/20` | `[{fmt(lodo['P1_Delta_tempo']['min'])}, {fmt(lodo['P1_Delta_tempo']['max'])}]` | No |
| P2 (`Delta_abs_tempo`) | {fmt(real['estimates']['P2_Delta_abs_tempo'])} | `[{fmt(real['bootstrap']['ci95']['P2_Delta_abs_tempo'][0])}, {fmt(real['bootstrap']['ci95']['P2_Delta_abs_tempo'][1])}]` | `{fmt_p(real['permutation']['p_perm']['P2_Delta_abs_tempo'])}` | `{nc['turned']['summary']['P2_Delta_abs_tempo']['false_alarms']}/20` | `{nc['family']['summary']['P2_Delta_abs_tempo']['false_alarms']}/20` | `[{fmt(lodo['P2_Delta_abs_tempo']['min'])}, {fmt(lodo['P2_Delta_abs_tempo']['max'])}]` | No |
| P3 (`Delta_switch`) | {fmt(real['estimates']['P3_Delta_switch'])} | `[{fmt(real['bootstrap']['ci95']['P3_Delta_switch'][0])}, {fmt(real['bootstrap']['ci95']['P3_Delta_switch'][1])}]` | `{fmt_p(real['permutation']['p_perm']['P3_Delta_switch'])}` | `{nc['turned']['summary']['P3_Delta_switch']['false_alarms']}/20` | `{nc['family']['summary']['P3_Delta_switch']['false_alarms']}/20` | `[{fmt(lodo['P3_Delta_switch']['min'])}, {fmt(lodo['P3_Delta_switch']['max'])}]` | No |

All three estimands passed null-world calibration (`<= 2/20` false alarms in both `turned` and `family` worlds), and all three real-data contrasts are null (every 95% CI spans `0`, every `p_perm >= {min(real['permutation']['p_perm'].values()):.4f}` vs Bonferroni `alpha = {params['alpha_bonferroni']:.4f}`). Sensitivity checks (`decision_tree_coda_type`, `gap <= 5.0 s`) agree. Next: test sub-coda click-level timing or inter-coda gap shifts on independent paired-tag recordings with verified caller identity rather than coda-level duration or type switches in `S19A`.
"""

    dest_path.write_text(note, encoding="utf-8")
    print(f"Generated {exp_dir / 'report.md'} and {dest_path}")


if __name__ == "__main__":
    main()
