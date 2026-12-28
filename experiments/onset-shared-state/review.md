# T-4582 · A review of the page before it was offered, and what was done

28 December 2026. A third agent (Claude Code, Fable 5.2) read the first version of [the page](../../tools/onset-state.md) (commit `682f4cdd43`) against [`output.txt`](output.txt), [`extra.txt`](extra.txt), [`recount.txt`](recount.txt), the plan and the programs. It ran the tests, `state.py --measure`, `recount.py asis` and `measure`, two parts of `extra.py`, the table of T-4217 and four fitted cells again, and all came out. It found no fault in the programs that changes a rate. No person reviewed.

**Checked and found right:** all 72 rates, the six excesses and every bold mark of the `minute` table. Every number of "What the tables show", of the other two windows, of the second count and of the table of expectations. The numbers quoted from T-4217, T-2038 and T-3274. The row of LOG.md, apart from the two places below.

## Wrong

| | What the first version said | What is right | Done |
| --- | --- | --- | --- |
| 1 | "With a state of that size no comparison changes" | On 2023, at the measured strength, A, B, F for A and both rules of pages are found about a third more often: 2.2 to 2.8 standard errors as the plan counts, 3.7 to 4.5 study by study | Lead, table section and item 2 rewritten. `extra.py paired` added |
| 2 | "lie on 288 days. 135 are alone on their day" | 288 parts, a date within a season and a length, on 206 dates. 71 are alone on their date | Corrected on the page and in LOG.md |
| 3 | Moved bouts "no less able to see a silence" | 85.3% against 87.5% in T-4217: little less | Corrected |
| 4 | Note on the page of T-4217: "two to three times as often" | The ratios are 1.5 to 3.3 | Corrected |
| 5 | DISCOVERY_REVIEWS.md: "three did not come out" | The program prints "did not come out" for all four | Corrected there, in LOG.md and in the lead |
| 6 | "a state at the ends moves its score by +0.6 and −1.0 points" | Those are the mean scores. Without a state the mean is −0.25, so the shift is +0.9 and −0.8 | Corrected in both ledgers, −0.25 added on the page |
| 7 | The second program "took the same random calls without being told to" | The plan fixes the order, and it reuses the loader and draws of T-4217's second program | Reworded: equal counts show the same rules, no more |
| 8 | "two sets of 2,000 seeds can differ by more than their binomial error says" | Other seeds are separate studies. The two pairs above three are one event | Dropped |
| 9 | The guide of T-2805: "14 and 25% … against random moments and against moved bouts alike" | 14 and 25% is against zero. 17 and 17%, 20 and 18% against the other two, and the rates without a state were missing | Corrected |
| 10 | `day` moves "not the same ones" on the two sets | E2 and G on both | Corrected |

## Too sure

1. **"The comparisons that kept their rate read … (E), or a gate … (D)".** Five were not moved, E is too generous without a state and nearly blind to a silence, none was tested for power under a state, and in `day` on 2022 and 2024 the pattern is the reverse. Item 4 now says all of this and the lead no longer names a cure.
2. **"`day` is not a world of 2,000 studies."** 338 of the 480 recordings that keep a donor are in parts of three to ten, and the dealing check speaks against waving the shift away. It looked at six counts and the page gave one. Rewritten with all six.
3. **"A slow clicker does not begin after a stretch in which the whales were busier or quieter."** It is a mean of one unit. Reworded, with the three limits of the count.
4. **"The fourth missed one clause in one cell."** By the plan it failed. The page now says that none of the four came out.
5. **G "a cure only for the state it is matched to", with `around` as evidence.** `around` is no null. At the ends the tables allow G holds in `quarter` too. Item 6 rewritten, `around` taken out of the count against G.
6. **"What a state that outlasts the onset does."** The window is the same on both sides, so the result holds by construction. Said so.
7. **"No finding changes" named only T-2038.** The verdict within reach is "a drop is seen" of T-3274. It is now in the lead and in DISCOVERY_REVIEWS.md.
8. **"As T-3946 measured"** for a minute. T-3946 measured 20 s. Said so.

## Unclear

Bold also marks a fall: said in the legend, with the note that a quiet state hides a real drop from the rule of T-3274. The plan's "too generous" was nowhere on the page: marked † in the first column. The range "4.2 to 9.4%" lumped three comparisons: given apart. The `quarter` line gave only C at the ends fitted to the 15 s: A, B, F for A and both rules added. "Only steps before the onset are read": the rounding of the onset is now named. Expectation 1 and the plan's "no expectation for E2": named. "The fitted cells before the grid": spelled out.

## Missing

1. **A count study by study.** The cells of a set share their seeds. `extra.py paired`, for the fitted cells of `minute` on both sets and of `quarter` on 2022 and 2024.
2. **The excess in the unit that C reads.** `extra.py clicks`: +4.3% (−3.5 to +13.7) and −2.9% (−13.7 to +7.2), and what six worlds have. The reviewer's own count gave the same two ranges. It changes what the page says about T-3274: the world called "the high end" for the 15 s is the measured value in clicks of 20 s.
3. **The seeds of the second program in part 1.** `extra.py seeds` now has eight cells, five of part 1. All give the counts of the second program but for G.
4. **The thirteen places and the faults of the design had no source in the repository.** [The report of the second count](second-count.md) is now kept.
5. **A table of times.** Added, with the note that one commit holds the first run, the second count and the first page.
6. **The cases of A in part 1,** which the plan promised: in the table of that part. `hour` added to the row of LOG.md.

The scratch files of the reviewer are not kept. Its counts study by study for 2023 at the measured strength (A +84 and −35, B +65 and −24, F for A +72 and −28, "a reaction" +57 and −19, "a drop is seen" +42 and −14) are the ones `extra.py paired` prints.
