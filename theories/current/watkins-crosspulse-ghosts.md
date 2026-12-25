# T-2952: Cross-pulse duplicate ("ghost") sources contaminate 10–39% of sources in the #2762 Watkins master click tables

**Pre-registered verdict: CONFIRMED (3 of 3 frozen criteria passed on 12 `trusted=yes` held-out scoring tables across 5 independent dates).**

- **Track:** `T-2952` — Parent: [#2762](https://github.com/DenisSergeevitch/whales2human/pull/2762) (`ponikarovskii/whales2human`, commit `9a224fa134aab37dd9d3e5de34f42d7fa4485183`); Related: [#2823](https://github.com/DenisSergeevitch/whales2human/pull/2823), [#2846](https://github.com/DenisSergeevitch/whales2human/pull/2846), [#2879](https://github.com/DenisSergeevitch/whales2human/pull/2879), [#2880](https://github.com/DenisSergeevitch/whales2human/pull/2880), [#2881](https://github.com/DenisSergeevitch/whales2human/pull/2881), and `@mussolene`'s paired-tag cross-pulse note ([#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8038061055)).
- **Owner:** `@antonakulov` with Antigravity (Gemini), which wrote the frozen plan, primary pure-stdlib audit (`audit.py`), and report. A separate blind verifier agent implemented an independent recount (`recount.py`) from `plan.md` alone before reading `audit.py` or `result.txt`.
- **Frozen plan:** [`plan.md`](../../experiments/watkins-crosspulse-ghosts/plan.md), [`audit.py`](../../experiments/watkins-crosspulse-ghosts/audit.py), and [`inputs.sha256`](../../experiments/watkins-crosspulse-ghosts/inputs.sha256) were committed and pushed publicly in draft PR [#2952](https://github.com/DenisSergeevitch/whales2human/pull/2952) at commit `838d88f205b930620bf7d636bb5f8bb06fe01a37` **before any of the 17 scoring tapes (24 click tables) were opened**. No code or threshold changed after opening the scoring tables.
- **Scope:** Methodological audit of derived click tables ([S1818M](../../SOURCES.md#s1818m-watkins-master-tapes) via `#2762`). No biological claim, no listener claim, **no W01 scoring (no clicks past click 9 evaluated)**, and no change to the discovery table or translation progress bar.

## One-paragraph takeaway

In `#2762`'s published click tables, one sperm whale routinely generates a **phantom second "source" at a different apparent delay** because `separate.py` detects multi-pulse click peaks (`p0`, `p1`, `IPI = 2–9 ms`) or early reflections (`<= 60 ms`) separately on the reference channel (`SPACE = 0.003 s`) and cross-correlates the trailing pulse with the leading pulse on the non-reference channel. Both tracks point to the **same arrival timestamp on the non-reference hydrophone** (`u = t + d` when `ref = 0`, `u = t - d` when `ref = 1`, within `0.6–0.8 ms`). Because `merge_pulses()` only merges clicks within a single track and `drop_echoes()` skips any trailing track louder than its leader (`separate.py` line 188) or below 60% single-leader overlap, these duplicates survive into the published tables. On the 12 held-out `trusted=yes` scoring tables across 5 unseen dates, every table shows a **15.9× to 60.2×** one-sided time-reversal asymmetry (`6.2×–20.6×` above source-preserving delay rotation), **20.3%** of all sources (`1,018 / 5,019`; median date `17.6%`, up to `38.6%` on `81019_23`) are flagged as `ghost_50` duplicates against **`0.04%`** (`2 / 5,019`) on the opposite-sign placebo (**509:1**), and **22.4%** (`228 / 1,018`) are louder than their primary leader. Removing `ghost_50` sources eliminates **59.3%** (`1,698 -> 691`) of apparent simultaneous two-direction short-burst overlaps on trusted scoring tables (and **82.6%** on `81019_23_corrected`), while leaving `#2762`'s W01 **NO-GO** verdict unchanged (`7 -> 10` clean openings across scoring dates, far below `#1680`'s 45).

## Pre-registered verdict (12 held-out `trusted=yes` scoring tables, 5 dates)

| Frozen criterion (`plan.md`) | Threshold | Observed on held-out scoring `trusted=yes` | Result |
| --- | --- | --- | --- |
| 1. One-sided non-reference-channel collision signature (`R_asym` and `R_ctrl`) | `>= 3.0×` and `>= 2.0×` on `>= 10/12` tables & `5/5` dates | **12/12 tables** (`15.9×–60.2×` asym; `6.2×–20.6×` ctrl) & **5/5 dates** (`20.7×–41.7×` asym; `6.7×–13.7×` ctrl) | **PASS** |
| 2. Material `ghost_50` source share above opposite-sign time-reversal placebo | Median date `ghost_50 >= 10.0%` & `n_g50 >= 5 × max(1, n_g50_opp)` on `5/5` dates | Median date **`17.6%`** (range `9.9%–37.7%`; pooled `1,018/5,019 = 20.3%`); **`5/5` dates** clear placebo (`53×–430×`; pooled `1,018 vs 2 = 509×`) | **PASS** |
| 3. Louder-trailer `drop_echoes()` bypass (`med_lvl[ghost] > med_lvl[leader]`) | `>= 10.0%` of pooled `ghost_50` sources | **`228 / 1,018 (22.4%)`** (by date: `12.4%–44.3%`) | **PASS** |

### Date-level results (`trusted=yes` scoring dates vs development baseline)

| Split | Date | Trusted tables | `N_dom` | `N_opp` (time-rev) | `R_asym` | `N_ctrl` (rot) | `R_ctrl` | `ghost_50` sources | `ghost_50` clicks | Opp. placebo `ghost_50` | Louder-trailer (`drop_echoes` bypass) |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Scoring** | `1981-11-12` (`81019`) | 2 | 10,097 | 242 | **41.7×** | 1,286.7 | **7.8×** | **430 / 1,140 (37.7%)** | 34.3% | 0 / 1,140 (0.00%) | 63 / 430 (14.7%) |
| **Scoring** | `1983-11-09` (`83022`) | 2 | 5,848 | 163 | **35.9×** | 501.0 | **11.7×** | **186 / 1,150 (16.2%)** | 12.8% | 0 / 1,150 (0.00%) | 23 / 186 (12.4%) |
| **Scoring** | `1984-03-20` (`84015`) | 2 | 4,044 | 187 | **21.6×** | 419.3 | **9.6×** | **106 / 602 (17.6%)** | 12.7% | 2 / 602 (0.33%) | 47 / 106 (44.3%) |
| **Scoring** | `1990-04-06` (`90026`) | 2 | 11,411 | 552 | **20.7×** | 1,697.7 | **6.7×** | **135 / 1,359 (9.9%)** | 6.5% | 0 / 1,359 (0.00%) | 29 / 135 (21.5%) |
| **Scoring** | `1994-05-05` (`94002`, `94003`) | 4 | 3,899 | 119 | **32.8×** | 285.0 | **13.7×** | **161 / 768 (21.0%)** | 15.3% | 0 / 768 (0.00%) | 66 / 161 (41.0%) |
| **Scoring pooled** | **5 independent dates** | **12** | **35,299** | **1,263** | **27.9×** | **4,189.7** | **8.4×** | **1,018 / 5,019 (20.3%)** | **15.5%** | **2 / 5,019 (0.04%)** | **228 / 1,018 (22.4%)** |
| Dev (seen) | `1990-04-05` (`90018`, `90019`) | 4 | 22,483 | 1,387 | 16.2× | 1,901.3 | 11.8× | 578 / 2,626 (22.0%) | 17.5% | 4 / 2,626 (0.15%) | 134 / 578 (23.2%) |
| Dev (seen) | `1990-10-14` (`90036`, `90040`) | 3 | 8,697 | 326 | 26.7× | 606.0 | 14.4× | 196 / 949 (20.7%) | 14.5% | 0 / 949 (0.00%) | 74 / 196 (37.8%) |

**Within-tape reference-channel sign flips confirm the algebraic mechanism:** on four different tapes where `separate.py` chose opposite reference channels for pair `1-2` vs pair `3-4`, the collision asymmetry flips cleanly across `t + d` vs `t - d` on the same recording:
- `83022` (scoring): `1-2` -> `1,459` vs `32` (`45.6×`, `ref=0`); `3-4` -> `131` vs `4,389` (`33.5×`, `ref=1`).
- `94002` (scoring): `1-2` -> `340` vs `18` (`18.9×`, `ref=0`); `3-4` -> `24` vs `1,445` (`60.2×`, `ref=1`).
- `94003` (scoring): `1-2` -> `870` vs `18` (`48.3×`, `ref=0`); `3-4` -> `59` vs `1,244` (`21.1×`, `ref=1`).
- `90040` (dev): `1-2` -> `96` vs `2,624` (`27.3×`, `ref=1`); `3-4` -> `1,895` vs `50` (`37.9×`, `ref=0`).

## All 32 tables (including `trusted=no` scoring tables and sensitivity `81019_23_corrected`)

The same one-sided signature holds across **10 of 11 `trusted=no` scoring tables** (`6.2×–52.0×` asymmetry, `4.5×–11.8×` above delay-rotation control, `0.0%–0.1%` opposite-sign placebo, `1.9%–32.3%` `ghost_50` source share); the sole exception (`84017_12`) has only 16 sources and 2 collisions (`2` vs `0`). On the post-hoc sensitivity table `81019_23_corrected` (which repairs channel 3's 0.207 s jump at 16.7 min), the contamination is slightly higher (`38.8%` `ghost_50` sources, `242 / 623`, `35.4×` asymmetry, `0.0%` placebo).

Sensitivity across ghost attribution thresholds (`35%`, `50%`, `60%`) preserves the exact same structure on every table (full 32-table output in [`result.txt`](../../experiments/watkins-crosspulse-ghosts/result.txt)):
- `81019_23`: `g35 = 48.6%`, `g50 = 38.6%`, `g60 = 27.3%` (median ghost lag `6.6 ms`, consistent with sperm whale IPI).
- `83022_34`: `g35 = 30.0%`, `g50 = 17.4%`, `g60 = 7.7%` (median ghost lag `20.9 ms`, early surface reflection).
- `84015_34`: `g35 = 24.0%`, `g50 = 17.2%`, `g60 = 10.3%` (median ghost lag `4.9 ms`, IPI).
- `94002_34` / `94003_34`: `g50 = 25.0%` / `25.7%` (median ghost lag `18.5` / `18.6 ms`, surface reflection).

## Secondary downstream diagnostics

1. **Apparent simultaneous two-direction short-burst overlaps collapse when `ghost_50` sources are removed:**
   - Pooled across the 12 `trusted=yes` scoring tables: **`1,698 -> 691 (-59.3%)`**.
   - Largest reductions: `81019_23_corrected` (`488 -> 85`, `-82.6%`), `81019_23` (`535 -> 149`, `-72.1%`), `81019_13` (`624 -> 179`, `-71.3%`), `83022_34` (`91 -> 53`, `-41.8%`), `84015_34` (`131 -> 86`, `-34.4%`).
   - Pooled across the 11 `trusted=no` scoring tables: **`8,000 -> 4,589 (-42.6%)`**; across the 7 `trusted=yes` development tables: **`724 -> 419 (-42.1%)`**.
   - **Implication:** Any downstream two-whale overlap, turn-taking, or `#1415`-style second-whale bout analysis run directly on `#2762`'s published click tables will treat a single caller's own `p1` or surface reflection as a simultaneously clicking second whale from a different bearing.

2. **W01 clicks 1–9 openings (`#2762`'s NO-GO verdict stands unchanged):**
   - Strictly reading clicks 1–9 only (reproducing `#2762` `count.txt` openings and clean counts identically on all 22 counted tables, without inspecting clicks 10+ or scoring W01):
   - On `81019_23`, **11 of 45** W01 openings are themselves `ghost_50` tracks, and removing `ghost_50` sources doubles clean openings from **`3 -> 6`** (`1` spoiled solely by its own `u_dom` ghost, `3` spoiled solely by `ghost_50` sources).
   - On `83022_34`, **2 of 7** openings are `ghost_50` tracks (`1` spoiled solely by its own `u_dom` ghost; clean stays `0`).
   - Across all counted scoring tapes that pass `#2762`'s shift gate, non-ghost clean openings rise only from **`7 -> 10`** (`6` on `1981-11-12`, `1` on `1983-11-11`, `2` on `1984-03-21`, `1` on `1994-05-05`), still far below `#1680`'s gate of 45 across 4 dates with `>= 5` each. **`#2762`'s NO-GO verdict is unchanged.**

3. **Cross-pair multi-label splits (`3-4 -> 1-2` on one-clock tapes `83022`, `84015`, and dev `90040`):**
   - On `90040` (dev), `50 / 71 (70.4%)` of multi-label splits in pair `1-2` fall inside `|Delta d_12| in [3, 25]` ms (`32` in `3–10 ms`, `18` in `10–25 ms`).
   - On held-out one-clock scoring tapes `83022` and `84015`, the `3–25 ms` share is smaller — **`35 / 143 (24.5%)`** on `83022` and **`17 / 53 (32.1%)`** on `84015` — and post-hoc collapse of `1-2` `ghost_50` tracks to their primary leaders improves 100%-pure `3-4 -> 1-2` source matching only modestly (`83022`: `39/231 -> 42/231` = `16.9% -> 18.2%`; `84015`: `29/96 -> 33/96` = `30.2% -> 34.4%`).
   - **Honest limit:** Post-hoc table-level ghost removal alone does **not** rescue `#2846`'s cross-pair ordinary-track matching. Because GCC-PHAT can also lock onto `p1` or a reflection on the *non-reference* channel (splitting one reference-channel click stream across interleaved delays without creating simultaneous `t_other` duplicates) and because `ACTIVE = 3.0 s` fragments tracks independently on each pair, a reliable repair requires waveform-level changes.

## Independent blind SQLite recount and plan-text ambiguities

A separate blind verifier agent implemented [`recount.py`](../../experiments/watkins-crosspulse-ghosts/recount.py) (pure Python stdlib + in-memory SQLite range/interval joins, checking both SHA-256 and Git blob OIDs for all 36 pinned inputs) strictly from [`plan.md`](../../experiments/watkins-crosspulse-ghosts/plan.md) alone before reading `audit.py` or `result.txt` ([`recount.txt`](../../experiments/watkins-crosspulse-ghosts/recount.txt)).

- **100% exact match on every primary and core secondary figure:**
  - **512 / 512** per-table primary/secondary metrics across all 32 tables (`n_clk`, `n_src`, `N+`, `N-`, `ref`, `R_asym`, `N_ctrl`, `R_ctrl`, `g35%`, `g50%`, `g60%`, `opp_g50%`, `gclk50%`, `louder_50`, `quieter_50`) match identically (**0 mismatches**).
  - **64 / 64** burst-overlap counts (`ovRaw`, `ovCln`) across all 32 tables match identically (`1,698 -> 691` scoring trusted, `724 -> 419` dev trusted, `8,000 -> 4,589` scoring untrusted, `488 -> 85` `81019_23_corrected`).
  - **7 / 7** date-level summaries, the pooled totals, and the **3 / 3 CONFIRMED** pre-registered verdict match identically (and sensitivity replacing `81019_23` with `81019_23_corrected` remains **CONFIRMED**, louder-trailer `229 / 1,041 = 22.0%`).
  - **3 / 3** cross-pair multi-label split diagnostics match identically (`90040`: `46 -> 52 / 145`, `50/71` in `3–25 ms`; `83022`: `39 -> 42 / 231`, `35/143`; `84015`: `29 -> 33 / 96` with recursive chain collapse vs `32 / 96` with 1-step collapse, `17/53`).
- **Two secondary definitions underspecified in `plan.md` (disclosed with counts under both readings, per `AGENTS.md`):**
  1. **W01 clicks 1–9 `pace` formula (§3.1):** `plan.md` cited "the verbatim rule of `#2762`" without copying `#2762`'s two-line conditional pace rule (`k = 1 if gaps[1] > gaps[0] else 0; pace = median(gaps[k+1:k+7] if gaps[k] >= 0.1 - 1e-10 else gaps[:6])`). Under the blind reading `median(gaps[:8])` (`recount.txt`), `81019_23` gives `43` openings (`3` clean -> `6` after removing `ghost_50`, `12` self-ghost) and `90040_34` gives `36` (`10` clean -> `12`); scored totals across shift-passing scoring tapes become `3 -> 6` (still NO-GO). Plugging `#2762`'s verbatim `pace` formula into the independent SQLite pipeline matches `audit.py` on **22 / 22 counted tables × 7 fields (154 / 154 cells)** with 0 discrepancies.
  2. **Median ghost lag (`lag` column):** `plan.md` did not specify whether `lag` pools all matched `(trailing, leading)` partner pairs per source (`audit.py`) or restricts to the primary leader's closest-in-`u` match (`recount.py` `lagS_ms`, plus click-level `lagC_ms` and `|Delta d|` `dd_ms`). Most trusted scoring tables agree within `0.0–1.4 ms` (`81019_23`: `6.6` vs `6.61 ms`; `84015_34`: `4.9` vs `3.80 ms`), with slightly larger differences on multi-echo tables (`83022_34`: `20.9` vs `23.55 ms`; `94003_34`: `18.6` vs `20.73 ms`). Using `audit.py`'s all-partner pooling inside the SQLite query gives 0 mismatches across all 32 tables.
  3. **Cross-pair 1-step vs recursive chain collapse (§3.3):** `plan.md` did not distinguish 1-step vs recursive parent resolution for `ghost_50` collapse; both agree on `90040` (`52/145`) and `83022` (`42/231`), and differ by one track on `84015` (`32/96 = 33.3%` 1-step vs `33/96 = 34.4%` chain). Neither changes the conclusion that table-level collapse alone cannot rescue `#2846`.

## Practical fix for the next Watkins 4-hydrophone separation

Before re-running W01, `#1415`, `#2823`, or `#2846` on `#2762`'s 22 master tapes (especially the one-clock four-hydrophone tapes `83022`, `84015`, `87023`, and drift-corrected `90040`):
1. **Collapse multi-pulse click detections (`>= 12 ms` refractory or envelope peak grouping) on the reference channel before delay tracking**, or explicitly veto cross-track click pairs that map to the same non-reference arrival time `t_other = t +/- d` within `<= 0.8 ms`.
2. **Remove the amplitude-ordering gate in `drop_echoes()` (`separate.py` line 188: `if med[s] < med[j]: continue`)** and match against pooled leading clicks rather than one `ACTIVE = 3.0 s` track fragment, since `22.4%` (`228 / 1,018`) of `ghost_50` sources on trusted scoring tables are louder than their primary leader.
3. **Include multi-pulse (`p0 + p1`, with `p1` sometimes louder than `p0`) synthetic trains in planted-train validation**, because single-pulse planted clicks do not trigger the `p1 -> p0` cross-pulse ghost failure mode.

## Claim limits and data credit

- **Claim limits:** This audit diagnoses an algorithmic artifact in `#2762`'s derived click tables (`separate.py`). It does not access raw audio, does not identify named whales, makes no biological claim, and does not score W01 or any listener hypothesis. A small residual of coincidental non-reference-channel collisions exists in dense audio (quantified by `N_opp` and `N_ctrl`), and `ghost_50` is a conservative lower bound on cross-pulse contamination (as shown by `g35` reaching `21%–49%` on trusted scoring tables and by non-reference-channel switching in the cross-pair diagnostic).
- **Credits and terms:** Original recordings by **William A. Watkins and colleagues** (WHOI); **William A. Watkins Collection, courtesy of the New Bedford Whaling Museum and WHOI** ([S1818M](../../SOURCES.md#s1818m-watkins-master-tapes), non-commercial use only). Derived click tables and separator code by `@ponikarovskii` in [#2762](https://github.com/DenisSergeevitch/whales2human/pull/2762) (`9a224fa134aab37dd9d3e5de34f42d7fa4485183`), pinned by SHA-256 and Git blob OID in [`inputs.sha256`](../../experiments/watkins-crosspulse-ghosts/inputs.sha256). No audio and no `#2762` click tables are bundled in this PR.
