#!/usr/bin/env python3
"""Programmatically render report.md and the summary theory note directly from results.json.

Zero hand-copied numbers.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXP_DIR = Path(__file__).resolve().parent
RESULTS_PATH = EXP_DIR / "results.json"
REPORT_PATH = EXP_DIR / "report.md"


def fmt_rho(x: float) -> str:
    return f"{x:+.4f}"


def fmt_p(x: float) -> str:
    return f"{x:.4f}"


def fmt_ci(ci) -> str:
    if not ci:
        return "—"
    return f"[{ci[0]:+.4f}, {ci[1]:+.4f}]"


def build_report(data: dict) -> str:
    h = data["hygiene"]
    dec = data["decision"]
    prim = data["primary_n500_min5"]
    sens = data["sensitivities"]
    p_nnd = prim["correlations"]["mean_NND"]
    p_spr = prim["correlations"]["mean_Spread"]
    p_mpd = prim["correlations"]["mean_MPD"]
    loco_nnd = prim["loco"]["mean_NND"]
    loco_spr = prim["loco"]["mean_Spread"]

    lines = [
        "# Report: Repertoire Packing vs. Acoustic Expansion Across Pacific Sperm Whale Clans (`S02`)",
        "",
        f"- **Verdict:** `{dec['verdict']}` (summary note: [`{dec['destination']}`](../../{dec['destination']}))",
        f"- **Frozen plan:** [`plan.md`](plan.md) (commit `{data['frozen_plan_commit']}`)",
        f"- **Input:** [`S02`](../../SOURCES.md#s02-pacific-codas) (`{data['input']['filename']}`, SHA-256 `{data['input']['sha256']}`)",
        "- **Framing:** Exploratory reanalysis of familiar public catalogue `S02` ($n = 7$ Pacific clans); no discovery status or progress bar changes.",
        "",
        "## Data Hygiene & Exact Deduplication",
        "",
        f"- Raw rows read: **{h['raw_rows']:,}**",
        f"- Dropped (missing/NA metadata): **{h['dropped_missing_meta']:,}**",
        f"- Dropped (invalid `nclicks`): **{h['dropped_nclicks']:,}**",
        f"- Dropped (invalid `year`): **{h['dropped_year']:,}**",
        f"- Dropped (ICI range or tail check): **{h['dropped_ici']:,}**",
        f"- Dropped (exact duplicates): **{h['dropped_exact_dup']:,}**",
        f"- Eligible exact-deduped rows kept: **{h['kept_rows']:,}** across **{len(prim['clans'])}** named clans.",
        "",
        "## Primary Result (`N = 500`, `B = 200`, `min_type_n = 5`, `n = 7` clans)",
        "",
        "Within-same-`nclicks` exact Euclidean `(ln Duration, normalized ICI rhythm)` space:",
        "",
        "| Estimand | Spearman `rho` | Exact 2-sided `p` (`5,040` perms) | Exact 1-sided `p` | Rarefaction-draw 95% CI | LOCO range (`n = 6`) | LOCO sign stability |",
        "| --- | ---: | ---: | ---: | --- | --- | ---: |",
        (
            f"| Crowding: `rho(K, mean_NND)` (predicts `< 0`) | `{fmt_rho(p_nnd['rho'])}` | "
            f"`{fmt_p(p_nnd['p_two_sided'])}` | `{fmt_p(p_nnd['p_one_sided'])}` | "
            f"`{fmt_ci(p_nnd.get('draw_rho_ci95'))}` | "
            f"`[{loco_nnd['min_rho']:+.4f}, {loco_nnd['max_rho']:+.4f}]` | "
            f"{loco_nnd['n_predicted_sign']}/{loco_nnd['n_subsets']} negative |"
        ),
        (
            f"| Expansion: `rho(K, mean_Spread)` (predicts `> 0`) | `{fmt_rho(p_spr['rho'])}` | "
            f"`{fmt_p(p_spr['p_two_sided'])}` | `{fmt_p(p_spr['p_one_sided'])}` | "
            f"`{fmt_ci(p_spr.get('draw_rho_ci95'))}` | "
            f"`[{loco_spr['min_rho']:+.4f}, {loco_spr['max_rho']:+.4f}]` | "
            f"{loco_spr['n_predicted_sign']}/{loco_spr['n_subsets']} positive |"
        ),
        (
            f"| Diagnostic: `rho(K, mean_MPD)` (predicts `> 0`) | `{fmt_rho(p_mpd['rho'])}` | "
            f"`{fmt_p(p_mpd['p_two_sided'])}` | `{fmt_p(p_mpd['p_one_sided'])}` | "
            f"`{fmt_ci(p_mpd.get('draw_rho_ci95'))}` | — | — |"
        ),
        "",
        "### Pre-registered Decision Gate Evaluation",
        "",
        f"- **Crowding support:** `{dec['crowding_support']}` — "
        + ", ".join(f"`{k}={v}`" for k, v in sorted(dec["crowding_checks"].items())),
        f"- **Expansion support:** `{dec['expansion_support']}` — "
        + ", ".join(f"`{k}={v}`" for k, v in sorted(dec["expansion_checks"].items())),
        "",
        "## Per-Clan Rarefaction Means (`N = 500`, `B = 200`, `min_type_n = 5`)",
        "",
        "| Clan | Eligible codas | `K_rarefied` | `K_paired` | `mean_NND` | `mean_Spread` | `mean_MPD` | `Spread_rhythm_only` | `Spread_dur_within_k` | `NND_dur_overall` | `Spread_dur_overall` |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]

    for c in sorted(prim["clans"], key=lambda x: prim["per_clan"][x]["K"], reverse=True):
        pc = prim["per_clan"][c]
        lines.append(
            f"| `{c}` | {prim['clan_counts'][c]:,} | {pc['K']:.2f} | {pc['K_paired']:.2f} | "
            f"{pc['mean_NND']:.4f} | {pc['mean_Spread']:.4f} | {pc['mean_MPD']:.4f} | "
            f"{pc['Spread_rhythm_only']:.4f} | {pc['Spread_dur_within_k']:.4f} | "
            f"{pc['NND_dur_overall']:.4f} | {pc['Spread_dur_overall']:.4f} |"
        )

    lines.extend(
        [
            "",
            "## Acoustic Space Decomposition (`N = 500`, `B = 200`, `min_type_n = 5`)",
            "",
            "| Metric | Spearman `rho` | Exact 2-sided `p` | Exact 1-sided `p` | Rarefaction-draw 95% CI |",
            "| --- | ---: | ---: | ---: | --- |",
        ]
    )

    decomp_keys = [
        ("Within-`nclicks` rhythm-only `Spread`", "Spread_rhythm_only"),
        ("Within-`nclicks` rhythm-only `NND`", "NND_rhythm_only"),
        ("Within-`nclicks` duration-only `Spread`", "Spread_dur_within_k"),
        ("Within-`nclicks` duration-only `NND`", "NND_dur_within_k"),
        ("Overall 1D `ln Duration` `NND`", "NND_dur_overall"),
        ("Overall 1D `ln Duration` `Spread`", "Spread_dur_overall"),
        ("Overall 1D `ln Duration` `Range`", "Range_dur_overall"),
    ]
    for label, mk in decomp_keys:
        c = prim["correlations"][mk]
        lines.append(
            f"| {label} | `{fmt_rho(c['rho'])}` | `{fmt_p(c['p_two_sided'])}` | "
            f"`{fmt_p(c['p_one_sided'])}` | `{fmt_ci(c.get('draw_rho_ci95'))}` |"
        )

    lines.extend(
        [
            "",
            "## Sensitivity Analyses",
            "",
            "| Run | Clans (`n`) | `N_eff` | `min_type_n` | `rho_NND` (`p2`) | `rho_Spread` (`p2`) | `Spread_rhythm_only` (`p2`) | LOCO `mean_Spread` |",
            "| --- | ---: | ---: | ---: | --- | --- | --- | --- |",
        ]
    )

    sens_rows = [
        ("Primary (`N = 500`, `min = 5`)", prim),
        ("Rarefaction `N = 300`, `min = 5`", sens["rarefaction_n300_min5"]),
        ("Rarefaction `N = 500`, `min = 10`", sens["rarefaction_n500_min10"]),
        ("Full sample (unrarefied), `min = 5`", sens["full_sample_min5"]),
        ("Post-1993 (`year >= 1994`), `min = 5`", sens["post_1993_min5"]),
        ("Fine-grid (non-10ms), `min = 5`", sens["fine_grid_min5"]),
    ]
    for label, blk in sens_rows:
        cn = blk["correlations"]["mean_NND"]
        cs = blk["correlations"]["mean_Spread"]
        cr = blk["correlations"]["Spread_rhythm_only"]
        ls = blk["loco"]["mean_Spread"]
        neff = "all" if blk["n_eff"] is None else str(blk["n_eff"])
        lines.append(
            f"| {label} | {len(blk['clans'])} | {neff} | {blk['min_type_n']} | "
            f"`{fmt_rho(cn['rho'])}` (`{fmt_p(cn['p_two_sided'])}`) | "
            f"`{fmt_rho(cs['rho'])}` (`{fmt_p(cs['p_two_sided'])}`) | "
            f"`{fmt_rho(cr['rho'])}` (`{fmt_p(cr['p_two_sided'])}`) | "
            f"`[{ls['min_rho']:+.4f}, {ls['max_rho']:+.4f}]` ({ls['n_predicted_sign']}/{ls['n_subsets']} > 0) |"
        )

    post93 = sens["post_1993_min5"]
    if post93["excluded_clans"]:
        excl_str = ", ".join(f"`{k}` ({v} rows)" for k, v in sorted(post93["excluded_clans"].items()))
        lines.extend(
            [
                "",
                f"Note on post-1993 sensitivity: excluded clans with `< 100` eligible rows after 1993: {excl_str}.",
            ]
        )

    lines.extend(
        [
            "",
            "## Leave-One-Clan-Out Detail (Primary `N = 500`, `min_type_n = 5`)",
            "",
            "| Dropped clan | `rho(K, mean_NND)` (`n = 6`) | `rho(K, mean_Spread)` (`n = 6`) |",
            "| --- | ---: | ---: |",
        ]
    )
    for sub_n, sub_s in zip(loco_nnd["subsets"], loco_spr["subsets"]):
        lines.append(
            f"| `{sub_n['dropped_clan']}` | `{fmt_rho(sub_n['rho'])}` | `{fmt_rho(sub_s['rho'])}` |"
        )

    lines.extend(
        [
            "",
            "## Limitations & Statistical Power",
            "",
            f"- **Small-$N$ clan power:** With $n = {p_spr['n']}$ Pacific clans ({p_spr['n_perms']:,} exact permutations), two-sided exact permutation $p \\le 0.05$ requires $|\\rho| \\ge 0.7857$ (`p = {fmt_p(p_spr['p_two_sided'])}`). A single rank swap shifts `rho_Spread` to `{fmt_rho(sens['rarefaction_n500_min10']['correlations']['mean_Spread']['rho'])}` (`p = {fmt_p(sens['rarefaction_n500_min10']['correlations']['mean_Spread']['p_two_sided'])}`), as observed in the `min_type_n = 10` and `fine_grid_min5` sensitivities.",
            "- **Rarefaction CI interpretation:** Rarefaction-draw 95% intervals quantify subsampling stability across the `B = 200` draws at fixed $n = 7$ clans, not additional clan-level degrees of freedom.",
            "- **Clan-label circularity ([T-2419](../../theories/current/clan-name-leak.md)):** `S02` clan labels derive from repertoire-level coda clustering (Hersh et al. 2022). Independent non-acoustic clan assignments or out-of-Pacific clan catalogues are needed to test biological generality.",
            "",
        ]
    )

    return "\n".join(lines)


def build_theory_note(data: dict) -> str:
    h = data["hygiene"]
    dec = data["decision"]
    prim = data["primary_n500_min5"]
    sens = data["sensitivities"]
    p_nnd = prim["correlations"]["mean_NND"]
    p_spr = prim["correlations"]["mean_Spread"]
    p_rhy = prim["correlations"]["Spread_rhythm_only"]
    p_dur_nnd = prim["correlations"]["NND_dur_overall"]
    p_dur_spr = prim["correlations"]["Spread_dur_overall"]
    loco_nnd = prim["loco"]["mean_NND"]
    loco_spr = prim["loco"]["mean_Spread"]
    s_n300 = sens["rarefaction_n300_min5"]["correlations"]
    s_m10 = sens["rarefaction_n500_min10"]["correlations"]
    s_full = sens["full_sample_min5"]["correlations"]
    s_p93 = sens["post_1993_min5"]
    s_fg = sens["fine_grid_min5"]["correlations"]

    pc_sh = prim["per_clan"]["SH"]
    pc_ri = prim["per_clan"]["RI"]
    pc_fp = prim["per_clan"]["FP"]
    pc_reg = prim["per_clan"]["REG"]
    pc_po = prim["per_clan"]["PO"]

    lines = [
        "# Do Pacific sperm whale clans with larger coda repertoires crowd or expand their acoustic space?",
        "",
        (
            f"**Pre-registered verdict: `{dec['verdict']}` (exploratory, $n = {p_spr['n']}$ clans in `S02`).** "
            f"Controlling for sampling effort via equal-sample rarefaction (`N = {prim['n_eff']}` codas/clan, `B = {prim['n_draws']}` draws, `min_type_n = {prim['min_type_n']}`), "
            f"Pacific clans with larger coda repertoires ($\\bar{{K}}$) occupy a **broader within-click-count rhythm–tempo dispersion** "
            f"(`rho(K, mean_Spread) = {fmt_rho(p_spr['rho'])}`, exact two-sided permutation `p = {fmt_p(p_spr['p_two_sided'])}` across `{p_spr['n_perms']:,}` permutations; "
            f"rarefaction-draw 95% CI `{fmt_ci(p_spr['draw_rho_ci95'])}`; LOCO `[{loco_spr['min_rho']:+.4f}, {loco_spr['max_rho']:+.4f}]`, "
            f"`{loco_spr['n_predicted_sign']}/{loco_spr['n_subsets']}` positive) rather than crowding coda types closer together "
            f"(`rho(K, mean_NND) = {fmt_rho(p_nnd['rho'])}`, exact two-sided `p = {fmt_p(p_nnd['p_two_sided'])}`; "
            f"rarefaction-draw 95% CI `{fmt_ci(p_nnd['draw_rho_ci95'])}`; LOCO `[{loco_nnd['min_rho']:+.4f}, {loco_nnd['max_rho']:+.4f}]`)."
        ),
        "",
        (
            f"@lebedevilya with Antigravity · 2026-12-28 · exploratory reanalysis of familiar public catalogue "
            f"[S02](../../SOURCES.md#s02-pacific-codas) (no discovery status or progress bar changes) · "
            f"[frozen plan (`{data['frozen_plan_commit']}`)](../../experiments/clan-acoustic-packing/plan.md) · "
            f"[full report](../../experiments/clan-acoustic-packing/report.md) · "
            f"[scorer](../../experiments/clan-acoustic-packing/score.py) · "
            f"[stdlib verifier](../../experiments/clan-acoustic-packing/check.py)"
        ),
        "",
        "## What was tested",
        "",
        (
            f"Across **{h['kept_rows']:,}** eligible exact-deduped codas (from **{h['raw_rows']:,}** raw rows; "
            f"**{h['dropped_exact_dup']:,}** exact duplicates removed) in the 7 named Pacific clans of `S02`, "
            "we asked whether larger repertoires are accommodated by **acoustic crowding** (smaller nearest-neighbor distance `mean_NND` between type centroids) "
            "or **acoustic expansion** (larger dispersion `mean_Spread` around the click-count centroid). "
            "To eliminate cross-dimension metric distortion, primary distances are computed strictly **within the same `nclicks` stratum** "
            "in exact Euclidean `(ln Duration, normalized ICI rhythm)` space, alongside overall 1D `ln Duration` spacing and rhythm-only vs. duration-only decompositions."
        ),
        "",
        "## Key numbers",
        "",
        "| Check | `n` clans | `rho(K, mean_NND)` (`p2`) | `rho(K, mean_Spread)` (`p2`) | `rho(K, Spread_rhythm_only)` (`p2`) |",
        "| --- | ---: | --- | --- | --- |",
        (
            f"| **Primary (`N = 500`, `min = 5`)** | {p_spr['n']} | "
            f"`{fmt_rho(p_nnd['rho'])}` (`{fmt_p(p_nnd['p_two_sided'])}`) | "
            f"**`{fmt_rho(p_spr['rho'])}` (`{fmt_p(p_spr['p_two_sided'])}`)** | "
            f"`{fmt_rho(p_rhy['rho'])}` (`{fmt_p(p_rhy['p_two_sided'])}`) |"
        ),
        (
            f"| Rarefaction `N = 300`, `min = 5` | {len(sens['rarefaction_n300_min5']['clans'])} | "
            f"`{fmt_rho(s_n300['mean_NND']['rho'])}` (`{fmt_p(s_n300['mean_NND']['p_two_sided'])}`) | "
            f"`{fmt_rho(s_n300['mean_Spread']['rho'])}` (`{fmt_p(s_n300['mean_Spread']['p_two_sided'])}`) | "
            f"`{fmt_rho(s_n300['Spread_rhythm_only']['rho'])}` (`{fmt_p(s_n300['Spread_rhythm_only']['p_two_sided'])}`) |"
        ),
        (
            f"| Stricter type count `N = 500`, `min = 10` | {len(sens['rarefaction_n500_min10']['clans'])} | "
            f"`{fmt_rho(s_m10['mean_NND']['rho'])}` (`{fmt_p(s_m10['mean_NND']['p_two_sided'])}`) | "
            f"`{fmt_rho(s_m10['mean_Spread']['rho'])}` (`{fmt_p(s_m10['mean_Spread']['p_two_sided'])}`) | "
            f"`{fmt_rho(s_m10['Spread_rhythm_only']['rho'])}` (`{fmt_p(s_m10['Spread_rhythm_only']['p_two_sided'])}`) |"
        ),
        (
            f"| Full sample (unrarefied), `min = 5` | {len(sens['full_sample_min5']['clans'])} | "
            f"`{fmt_rho(s_full['mean_NND']['rho'])}` (`{fmt_p(s_full['mean_NND']['p_two_sided'])}`) | "
            f"`{fmt_rho(s_full['mean_Spread']['rho'])}` (`{fmt_p(s_full['mean_Spread']['p_two_sided'])}`) | "
            f"`{fmt_rho(s_full['Spread_rhythm_only']['rho'])}` (`{fmt_p(s_full['Spread_rhythm_only']['p_two_sided'])}`) |"
        ),
        (
            f"| Post-1993 (`year >= 1994`, `PO` has 0 rows) | {len(s_p93['clans'])} | "
            f"`{fmt_rho(s_p93['correlations']['mean_NND']['rho'])}` (`{fmt_p(s_p93['correlations']['mean_NND']['p_two_sided'])}`) | "
            f"`{fmt_rho(s_p93['correlations']['mean_Spread']['rho'])}` (`{fmt_p(s_p93['correlations']['mean_Spread']['p_two_sided'])}`) | "
            f"`{fmt_rho(s_p93['correlations']['Spread_rhythm_only']['rho'])}` (`{fmt_p(s_p93['correlations']['Spread_rhythm_only']['p_two_sided'])}`) |"
        ),
        (
            f"| Fine-grid timing (non-10ms), `min = 5` | {len(sens['fine_grid_min5']['clans'])} | "
            f"`{fmt_rho(s_fg['mean_NND']['rho'])}` (`{fmt_p(s_fg['mean_NND']['p_two_sided'])}`) | "
            f"`{fmt_rho(s_fg['mean_Spread']['rho'])}` (`{fmt_p(s_fg['mean_Spread']['p_two_sided'])}`) | "
            f"`{fmt_rho(s_fg['Spread_rhythm_only']['rho'])}` (`{fmt_p(s_fg['Spread_rhythm_only']['p_two_sided'])}`) |"
        ),
        "",
        "## Mechanism & caveats",
        "",
        (
            f"- **Rhythm-shape expansion drives the signal:** Within click counts, normalized rhythm-shape spread tracks repertoire size most strongly "
            f"(`rho = {fmt_rho(p_rhy['rho'])}`, `p = {fmt_p(p_rhy['p_two_sided'])}`). "
            f"Larger rarefied repertoires (`SH` `K = {pc_sh['K']:.2f}`, `RI` `{pc_ri['K']:.2f}`, `FP` `{pc_fp['K']:.2f}`) have much wider rhythm-shape spread "
            f"(`{pc_sh['Spread_rhythm_only']:.4f}`, `{pc_ri['Spread_rhythm_only']:.4f}`, `{pc_fp['Spread_rhythm_only']:.4f}`) than smaller repertoires "
            f"(`REG` `K = {pc_reg['K']:.2f}`, spread `{pc_reg['Spread_rhythm_only']:.4f}`; `PO` `K = {pc_po['K']:.2f}`, spread `{pc_po['Spread_rhythm_only']:.4f}`). "
            f"By contrast, overall 1D `ln Duration` spacing across all click counts shows no monotonic trend "
            f"(`NND_dur_overall rho = {fmt_rho(p_dur_nnd['rho'])}`, `p = {fmt_p(p_dur_nnd['p_two_sided'])}`; "
            f"`Spread_dur_overall rho = {fmt_rho(p_dur_spr['rho'])}`, `p = {fmt_p(p_dur_spr['p_two_sided'])}`)."
        ),
        (
            f"- **Small-$N$ boundary sensitivity:** With only $n = {p_spr['n']}$ clans, `p = {fmt_p(p_spr['p_two_sided'])}` sits right at the `0.05` threshold; "
            f"a single rank swap in `min_type_n = 10` (`rho = {fmt_rho(s_m10['mean_Spread']['rho'])}`, `p = {fmt_p(s_m10['mean_Spread']['p_two_sided'])}`) "
            f"or `fine_grid_min5` (`rho = {fmt_rho(s_fg['mean_Spread']['rho'])}`, `p = {fmt_p(s_fg['mean_Spread']['p_two_sided'])}`) "
            f"crosses `p = 0.05`, though all `6/6` or `7/7` LOCO subsets remain positive in every specification."
        ),
        (
            "- **Exploratory & clan-label caveat ([T-2419](clan-name-leak.md)):** Because `S02` clan labels come from repertoire-level coda clustering, "
            "this result is exploratory and needs out-of-Pacific replication or independent social-unit clan labels to confirm biological generality."
        ),
        "",
    ]

    return "\n".join(lines)


def main() -> None:
    with open(RESULTS_PATH, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    REPORT_PATH.write_text(build_report(data), encoding="utf-8")
    dest_path = ROOT / data["decision"]["destination"]
    dest_path.write_text(build_theory_note(data), encoding="utf-8")
    print(f"RENDERED {REPORT_PATH} and {dest_path}")


if __name__ == "__main__":
    main()
