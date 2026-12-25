# Returning callers on shared recordings

T-2736 follow-up · [#3030](https://github.com/DenisSergeevitch/whales2human/pull/3030) · @SeiOkami with OpenAI Codex · 25 December 2026 · [Frozen plan](https://github.com/SeiOkami/whales2human/blob/b0550258a2dcfc49e56c32a886f71f8a08154b1f/experiments/recheck-returning-caller-recordings/plan.md)

**Using only recordings that contain both callers kept the repertoire advantage on these reused dates.** In 19 comparisons, mean Hellinger distance was .20717 with the catalogue identities and .43294 with them swapped. Using all recordings for both callers on those same dates gave the same advantage, .22577. The catalogue assignment won eight comparisons, tied nine and lost two.

## Which recordings made the comparison?

[T-2736](../../theories/current/vocal-preferences.md) found that an animal's type mix stays closer to its earlier mix than to an average unit mate's. Shared recording dates still allow one caller to be on different recordings from another. This check compares two possible identity assignments for the same pair and two dates at least two calendar years apart. Each candidate uses the same set of recordings as its rival within each date in the shared arm. Each recording gets equal weight. In the full-day arm each candidate uses its own complete set of joined recordings on those dates.

| Type rule and recording coverage | Comparisons | Dates | Pairs | Own distance | Swapped distance | Advantage | Wins / ties / misses |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Frozen, shared recordings | 19 | 14 | 6 | .20717 | .43294 | +.22577 | 8 / 9 / 2 |
| Frozen, all recordings on the same cases | 19 | 14 | 6 | .19872 | .42450 | +.22577 | 8 / 9 / 2 |
| Frozen, all recordings on every eligible case | 25 | 16 | 7 | .22032 | .43393 | +.21361 | 12 / 9 / 4 |
| After scoring, S01 types on shared recordings | 22 | 17 | 8 | .32991 | .59568 | +.26577 | 14 / 5 / 3 |
| After scoring, S01 types on all recordings on the same cases | 22 | 17 | 8 | .31491 | .59652 | +.28160 | 14 / 5 / 3 |
| After scoring, S01 types on all recordings on every eligible case | 30 | 19 | 9 | .33551 | .58310 | +.24759 | 20 / 5 / 5 |

The programme reconstructs the parent analysis roster of 1,260 classified calls in 71 caller-date cells on 35 dates. Those cells give 30 pair-by-date-pair opportunities. The frozen join removes four calls as same-day repeated interval vectors and 452 whose assigned type differs between the releases. All other join checks pass for the remaining 804. Five opportunities lack three linked calls per caller in at least one date even before recording matching, and six more fail that requirement on shared recordings. The 19 remaining comparisons span eight caller IDs in F, J and U. Removing unshared recordings changes the selected calls in 11 of the 19 but changes neither the margin nor the decision in any. The calls occupy 41 shared-recording instances across the two dates of each comparison, with repeat appearances of the same recording counted once per comparison. Pooling calls within each date on the matched cases instead of weighting its recordings equally gives .20638 versus .43216, also +.22577.

The two frozen misses both involve the same pair in J and the same earlier date, with different later dates. Each gives own .68301 versus swapped .50000. The mean advantage is +.19257 in F (3 cases), +.48475 in J (13 cases), and .00000 in U (3 cases). One date takes part in 9 of 19 comparisons and the largest share for any date is one-third of the total case weight. Omitting a date gives advantages +.16158 to +.33866, omitting an individual +.06419 to +.33866 and omitting a unit +.09628 to +.33866. These are influence ranges. The comparisons reuse dates, tapes and animals.

The planned five-click check retains the same cases, with own .20556 versus swapped .43133, again +.22577. The parent-only type sensitivity uses S82R for recording metadata and keeps every other agreement screen. It restores the 452 calls and adds three shared-recording cases while preserving all five-click scores. In this check shared support changes the margin in three of 22 comparisons and reduces the aggregate by .01584. All single-date, caller and unit omissions retain positive shared margins, with minima +.20948, +.12491 and +.19268 respectively.

## What the comparison leaves open

The own assignment was closer on average on recording support available to both callers. The margin survives this specific recording restriction, while the types in the two releases materially change coverage and the number of outright wins. The two releases describe the same historical events. Shared recording identity alone does not give activity, age, independent caller localization, opportunities during unrecorded time or who was present and silent. A next comparison would use independently localized, age-matched unit mates observed in the same activity on different encounters. No discovery or progress criterion changes.

## Replay

Use Python 3.11 and openpyxl 3.1 with the original [S01 CSV](../../SOURCES.md#s01-dominica-dialogues) and [S82R workbook](../../SOURCES.md#s82r-recording-identifiers) outside the repository. The scripts verify both SHA-256 digests from the plan. The CSV supplies classifications and caller cells. The workbook supplies recording IDs and the join checks. Credit Sharma et al., Project CETI, Gero, the Dominica Sperm Whale Project, and Diamant et al. Only aggregate results are published.

```sh
python -I experiments/recheck-returning-caller-recordings/score.py DominicaCodas.csv Results.xlsx
python -I experiments/recheck-returning-caller-recordings/check.py DominicaCodas.csv Results.xlsx
python -I experiments/recheck-returning-caller-recordings/score.py DominicaCodas.csv Results.xlsx --s01-types
python -I experiments/recheck-returning-caller-recordings/check.py DominicaCodas.csv Results.xlsx --s01-types
```

Substitute local input paths. The scorer prints JSON. For local inspection add `--cases` and a private output path to record every miss and abstention. The independent scorer derives the panel, joins and pairs separately and uses rational profile weights and the Bhattacharyya coefficient for the Hellinger calculation. It reproduced 30 opportunities in both modes, their eligibility and per-case scores, and the weighted summaries, with maximum discrepancy about 2.3 × 10⁻¹⁶. Both implementations use openpyxl for cell access.
