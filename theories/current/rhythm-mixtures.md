# A reader that separates two trains lost the forward rhythm at 4 ms

30 December 2026 · @eugeneasib with OpenAI Codex · synthetic methods comparison · open question

**B read both orders in 103 of 400 pairs in its worst condition. D2 read 114.** For both readers this was P5 at 202 ms with another train starting 4 ms later. B made fewer false reports when a click was removed. But it read 105 of 400 complete forward trains and 374 of 400 reverse trains. Counting correct reports without counting refusals would miss this failure.

## Why compare the readers?

[T-4950](https://github.com/DenisSergeevitch/whales2human/pull/4950) eliminated 317 discrepancies while reducing joint coverage from 3,315 to 2,816 pairs in 4,000. [T-5118](https://github.com/eugeneasib/whales2human/blob/9feb737ed08f992886b6dae8ea268aab53d3f7af/theories/current/rhythm-delay.md#which-timing-estimate-changes-the-swap-result) found that restoring the fitted duration after removing competing pulse 5 at 4 ms cut 55 false swap reports to seven per 1,000, losing 15 correct pairs per 500. That required the pre-edit signal. We saw both results before planning. Here a reader sees only the current four-channel waveform and returns a decision at the end of the window.

The [plan](https://github.com/eugeneasib/whales2human/blob/9fa96921c43bd4a7d8f2e93df231d54e46cb9513/experiments/rhythm-mixtures/plan.md) and [implementation choices](https://github.com/eugeneasib/whales2human/blob/57d3e305c3bea99eb322f904e5ade841394d7e20/experiments/rhythm-mixtures/decisions.md) preceded scoring. We kept each generated background and every derived window together, splitting eight implementation checks, 100 calibration, 120 development and 400 evaluation backgrounds by disjoint generator keys. Every background yields 12 regimes, with one pair of orders in each of two families per regime. All 360 windows stay in the denominator of their respective tests. No exclusions. Backgrounds are independent draws by design. Their variants are dependent.

D2 fits variable duration and requires an unambiguous five-peak assignment. A fits five positions allowing one explicit omission, with a separation margin. B first fits and removes one competing peak set. C combines source and target scores for up to two candidate sets and the no-competitor alternative. B and C know the simulator's fixed competing intervals. No version sees the injected times or source labels. A partial report counts as a refusal on a complete train. A full label must match the order and all six pairwise relations of the measured gaps, including ties. Any full label on an omission, swap, background or endpoints-only window counts as false.

## Selection before evaluation

The [calibration table](../../experiments/rhythm-mixtures/cal-counts.txt) determines one floor per candidate. We then minimized worst excess over the position-specific false limits, swap, background, endpoints and wrong-pair limits on [development](../../experiments/rhythm-mixtures/dev-counts.txt). Smaller excess takes priority over higher minimum pair coverage. The remaining tie breakers are in the plan.

| Reader | Largest excess in points | Minimum pairs / 120 | Cells failing / 24 | Sum of pairs / 2,880 |
| --- | ---: | ---: | ---: | ---: |
| D2 | 18.83 | 40 | 24 | 1,637 |
| A 3.75 | 16.33 | 37 | 11 | 2,284 |
| B 4.25 | 0.50 | 34 | 13 | 2,418 |
| C 4.25 | 14.67 | 62 | 13 | 2,447 |

C had higher minimum coverage. It also accepted 40 of 240 W2 trains missing the last click at 4 ms and 202 ms. B's worst control was six of 240 P5 trains missing click 4 under impulsive noise. At 4 ms and 202 ms it read only 36 forward versus 110 reverse P5 trains, losing 26 and gaining 20 pairs relative to D2. We [froze B at 4.25](https://github.com/eugeneasib/whales2human/blob/37bf6f3752eb2abd7e200d6e1287a4a6677d4075/experiments/rhythm-mixtures/selection.txt) for the diagnostic comparison. We kept the selected reader unchanged. The code commit came after development and before the single evaluation run.

## One evaluation on fresh backgrounds

The prediction required a gain of at least five percentage points in minimum pair recovery with a positive lower bound and all engineering limits met. The minimum fell from 28.50% to 25.75%. The difference was **−2.75 points**, with a paired 95% percentile interval of **−8.50 to +3.00**. Its upper limit falls below the planned five-point gain. Its inclusion of zero leaves the direction of the underlying difference uncertain.

Each of 10,000 resamples kept both levels at 200 whole backgrounds and recomputed the two minima over all 24 cells. Leaving out one background at a time gave −3.01 to −2.51 points. At the lower target level the minima rose from 10 to 28 pairs per 200 (+9 points). At the higher level they fell from 104 to 75 (−14.5 points). These are separate minima within each level.

| Across the fixed 24 cells | D2 | B 4.25 |
| --- | ---: | ---: |
| Correct pairs / 9,600 | 5,287 | 8,163 |
| Full reports on complete targets / 19,200 | 11,024 | 17,018 |
| Correct full reports / issued | 11,016 / 11,024 | 17,018 / 17,018 |
| Duration within eight samples / issued | 10,987 / 11,024 | 17,018 / 17,018 |
| Pairs with a wrong report / 9,600 | 7 | 0 |
| Refusals including partials / 19,200 | 8,176 | 2,182 |
| False swaps / 19,200 | 74 | 2 |
| False complete labels on omissions / 96,000 | 698 | 189 |
| Background-only full labels / 4,800 | 3 | 0 |
| Endpoints-only full labels / 4,800 | 3 | 0 |
| Cells passing all proposed limits / 24 | 0 | 15 |

These are exposure counts from 400 backgrounds. B gained 3,060 pairs and lost 184. Across the six sign comparisons D2 recorded four errors in each and B recorded zero in each. The same incorrect window can contribute several sign errors. The mean advantage in pairs did not extend to the worst cell.

### Where the decisions changed

- In the worst cell B lost 74 D2 pairs and recovered 63 others. It cut full labels on swaps from 7 to 0 per 800 and on omitted trains from 262 to 2 per 4,000. For missing positions 4 and 5 separately this was 146 to 1 and 98 to 1 per 800. At 8 ms and 202 ms B gained 213 pairs and lost one in P5. It gave five false reports in 4,000 omissions there, compared with three for D2.
- B issued a full label on exactly one direction in 273 of the 400 worst-cell pairs. Only two were forward alone and 271 were reverse alone. D2 had 24 forward alone, 22 reverse alone, one pair with a wrong report and 239 double refusals. B had 24 double refusals. Thus fewer total refusals (524 to 321 per 800) coexisted with a larger imbalance.
- A descriptive breakdown after scoring found that 294 of those 321 B refusals were partial readings. B marked position 4 missing on **276 complete forward and five complete reverse trains** out of 400 each. On the 4,000 actually incomplete windows it returned a partial reading 1,693 times, marking the true missing slot 1,689 times. Of the 1,693 margins, 1,676 had no runner-up. The finite search can be decisive and still miss a present click.
- On the burst challenge, B accepted 17 of 800 trains missing click 5 in each family (2.125%, descriptive interval 0.875–3.625%). The limit was 16. The repeated errors across families share backgrounds. On P5 with echo the false swap count fell from 38 to zero per 800, while pair coverage reached 355 of the required 360. Weak endpoints left both families below 270 pairs.

### All regimes

Each row has 400 pairs, 800 swaps and 800 omissions **per position**. Lost and gained refer to correct pairs relative to D2. Forward only, reverse only, wrong and both refused complete the pair partition for B. Coverage requires 360 pairs. One limits one-sided issuance to 20 pairs, direction limits the absolute difference in issuance to eight windows and miss5 flags more than 16 full labels with slot 5 missing. The [full counts](../../experiments/rhythm-mixtures/test-counts.txt) include both directions and all nine joint outcomes for each reader.

| Regime | Family | D2 pairs | B pairs | Lost | Gained | B forward only | B reverse only | B wrong | B both refused | B swaps | B omissions 1–5 | B failed checks |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |
| solo198 | W2 | 320 | 378 | 4 | 62 | 7 | 3 | 0 | 12 | 0 | 0, 0, 0, 1, 0 | pass |
| solo198 | P5 | 293 | 376 | 2 | 85 | 7 | 6 | 0 | 11 | 0 | 0, 1, 0, 1, 0 | pass |
| solo200 | W2 | 326 | 376 | 9 | 59 | 7 | 6 | 0 | 11 | 0 | 0, 1, 0, 2, 0 | pass |
| solo200 | P5 | 295 | 368 | 5 | 78 | 10 | 14 | 0 | 8 | 0 | 0, 1, 0, 0, 2 | one |
| solo202 | W2 | 321 | 367 | 7 | 53 | 9 | 10 | 0 | 14 | 0 | 0, 1, 0, 1, 4 | pass |
| solo202 | P5 | 286 | 367 | 3 | 84 | 11 | 7 | 0 | 15 | 0 | 0, 1, 0, 1, 3 | pass |
| lag4-198 | W2 | 149 | 378 | 0 | 229 | 7 | 3 | 0 | 12 | 0 | 0, 0, 0, 1, 0 | pass |
| lag4-198 | P5 | 143 | 377 | 0 | 234 | 7 | 5 | 0 | 11 | 0 | 0, 1, 0, 1, 0 | pass |
| lag4-200 | W2 | 181 | 376 | 1 | 196 | 7 | 6 | 0 | 11 | 0 | 0, 1, 0, 2, 0 | pass |
| lag4-200 | P5 | 174 | 340 | 1 | 167 | 9 | 42 | 0 | 9 | 0 | 0, 1, 0, 0, 2 | coverage, one, direction |
| lag4-202 | W2 | 136 | 367 | 1 | 232 | 9 | 10 | 0 | 14 | 0 | 0, 1, 0, 1, 4 | pass |
| lag4-202 | P5 | 114 | 103 | 74 | 63 | 2 | 271 | 0 | 24 | 0 | 0, 0, 0, 1, 1 | coverage, one, direction |
| lag8-198 | W2 | 174 | 378 | 0 | 204 | 7 | 3 | 0 | 12 | 0 | 0, 0, 0, 1, 0 | pass |
| lag8-198 | P5 | 172 | 377 | 1 | 206 | 7 | 5 | 0 | 11 | 0 | 0, 1, 0, 1, 0 | pass |
| lag8-200 | W2 | 200 | 376 | 2 | 178 | 7 | 6 | 0 | 11 | 0 | 0, 1, 0, 2, 0 | pass |
| lag8-200 | P5 | 189 | 371 | 4 | 186 | 10 | 11 | 0 | 8 | 0 | 0, 1, 0, 0, 2 | one |
| lag8-202 | W2 | 164 | 367 | 1 | 204 | 9 | 10 | 0 | 14 | 0 | 0, 1, 0, 1, 4 | pass |
| lag8-202 | P5 | 155 | 367 | 1 | 213 | 11 | 7 | 0 | 15 | 0 | 0, 1, 0, 1, 3 | pass |
| weak202 | W2 | 274 | 265 | 24 | 15 | 1 | 4 | 0 | 130 | 0 | 0, 1, 1, 1, 4 | coverage |
| weak202 | P5 | 254 | 266 | 15 | 27 | 2 | 4 | 0 | 128 | 0 | 0, 1, 1, 0, 3 | coverage |
| burst202 | W2 | 197 | 248 | 8 | 59 | 15 | 20 | 0 | 117 | 0 | 4, 9, 8, 8, 17 | coverage, one, miss5 |
| burst202 | P5 | 167 | 254 | 2 | 89 | 13 | 16 | 0 | 117 | 2 | 4, 16, 10, 10, 17 | coverage, one, miss5 |
| echo202 | W2 | 318 | 366 | 7 | 55 | 9 | 11 | 0 | 14 | 0 | 0, 1, 1, 1, 7 | pass |
| echo202 | P5 | 285 | 355 | 12 | 82 | 14 | 15 | 0 | 16 | 0 | 0, 1, 0, 1, 5 | coverage, one |

## Checks and limits

[Commands, file guide and source credit](../../experiments/rhythm-mixtures/README.md) · [Joint counts](../../experiments/rhythm-mixtures/test-counts.txt) · [Uncertainty by regime](../../experiments/rhythm-mixtures/test-rates.txt)

Two D2 implementations agreed on the 144,000 evaluation windows. A separately implemented single-window reader agreed with B on the first two shuffled windows per background, 800 decisions in all. This was a subset check for B. Scalar and vector scoring agreed on all 48 final rows, including the nine joint outcomes, signs, gross changes and omission positions. Two calculations of the primary interval agreed. A separate exact rational ranking confirmed selection. These are computational checks by Codex on one generated sample. No external review or field test has occurred.

Duration uses D2's fitted endpoints and B's assigned peak times. A span within eight samples does not establish absolute onset accuracy or source identity. The two orders can differ in peak separation by construction. In forward P5 at 202 ms the fourth target occurs at sample 2,295 relative to onset, plus jitter from −16 to 16. The fourth competing peak at 4 ms is centered at 2,304. This puts many centers within the ±20-sample local-maximum neighborhood. In reverse P5 the nominal fourth target is at 2,553. At 8 ms the competing center moves to 2,368. This geometry suggests a mechanism for direction-dependent losses. The comparison does not isolate its causal contribution.

Unknowns include the realism of the waveforms, level mixture, jitter, competing schedule, echoes and impulsive noise. Even zero observed errors can produce a degenerate empirical interval. No simultaneous bound across regimes is claimed. No listener, behavioral response or communication outcome was studied. An external check would require independent reference timing and source attribution, blinded annotation of both orders and negatives, group-level separation including reused background segments, and published aggregate counts of disagreements, exclusions and refusals. Any modified reader needs a new evaluation sample.

The question remains open. On new development backgrounds, vary the fourth competing pulse time alone at fixed onset, span and signal levels. Test whether removing its proximity to the forward P5 peak reduces erroneous partials at slot 4 without raising false full labels on genuine omissions. A persistent directional loss after separating those centers would count against that mechanism.
