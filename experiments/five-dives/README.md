# Which five dives did the boat hear?

T-2648 · [#4616](https://github.com/DenisSergeevitch/whales2human/pull/4616) · @ivanbaluta · 29 December 2026 · exploratory
· [Plan](plan.md) · [Coverage follow-up](coverage-plan.md) · [Replay](#replay)

**Two boat recordings match the timing of dives 3 and 6 on tag 133a. The five dives in the paper remain unidentified.** A third recording fits the estimated clock and shows the right whale in a photograph. Its click times failed the planned test. Even allowing five minutes of clock error, the first-click files cover at most three of the seven openings on this tag.

## Why 133a is a candidate

[Bøttcher et al., Table I and p. 370](https://marinebioacoustics.wordpress.com/wp-content/uploads/2018/07/bottcher_etal_2018.pdf#page=4)
([S785P](../../SOURCES.md#s785p-pulse-intervals-across-receivers)) report 414 selected clicks recorded on both a tag and a SoundTrap across five dives of whale 4 in May 2016. The tag column has seven dives. [#4615](https://github.com/DenisSergeevitch/whales2human/pull/4615) identified two possible May dates in the public sensor collection. We searched the boat times without assigning that paper number to any whale.

| Date and tag | Published intervals | Reaching 200 m | Deep, ending before removal | Timed matches |
| --- | ---: | ---: | ---: | --- |
| 12 May, sw16_133a | 7 | 7 | 6 | 3 and 6 |
| 12 May, sw16_133b | 8 | 3 | 3 | No tag click list |
| 13 May, sw16_134a | 4 | 4 | 3 | 2 and 4 |

The [published intervals](../labels-use/dives.csv) are a pressure-based proxy. The paper counts dives contributing selected clicks. Those definitions can differ. [Earlier work](../../theories/failed/jocasta.md) connects 133a to Jocasta (5987) and 133b to a calf. The records could omit the true deployment. The apparently attractive alternative of assigning 134a to whale 5 because two of its dives match is also unverified.

**How much does this narrow the search?** If the seven dives are the right seven, there are 21 possible groups of five. Even assuming dives 3 and 6 were included leaves 10 ways to choose three of the other five. Without the truncated last interval there are six possible groups, four including both leads. No retrieved key connects either lead directly to the authors' selection.

## Timing before names

From [S120](../../SOURCES.md#s120-dominica-pulse-intervals), use each first-click boat file on those dates. Compare the first 180 seconds from the first mark against the first ten minutes of **each** of the eleven dives with [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) marks. Allow a shift and a small change in the rate at which the two series line up. Exact thinning and search grid are in the [plan](plan.md#score-before-comparing-names).

Pick the best dive before consulting its date, the camera clock or the whale name. Require at least 60% of retained boat marks to match within 30 ms, with a lead of at least 20 percentage points over both the next dive and the best fit using the same boat gaps in reverse. Then require the same date and a start within 120 s of the [estimated clock](../tag-names/names.txt).

The file numbers below are chronological across both days. Dives are numbered within each tag. The last column uses the [separate photograph rule](../../theories/failed/photo-names.md) for the boat file. It reports context even when timing fails. A tie has no winner.

| File | Date in May | Best tag and dive | Hits / retained | Next dive | Reversed | Decision | Photo ID |
| ---: | ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | 12 | tie | 33/68 | 33 | 35 | fail | 5981 |
| 2 | 12 | 133a 5 | 30/72 | 28 | 27 | fail | ambiguous |
| 3 | 12 | 133a 3 | 66/75 | 32 | 36 | **keep** | absent |
| 4 | 12 | 134a 2 | 28/70 | 26 | 28 | fail | ambiguous |
| 5 | 12 | 133a 7 | 57/156 | 54 | 59 | fail | 5979 |
| 6 | 12 | 133a 5 | 58/110 | 41 | 43 | fail | 5987 |
| 7 | 12 | 133a 6 | 38/47 | 23 | 27 | **keep** | absent |
| 8 | 13 | 134a 2 | 101/155 | 55 | 54 | **keep** | 5981 |
| 9 | 13 | no search | 30 retained | - | - | only 17.710 s | 5979 |
| 10 | 13 | 133a 7 | 16/22 | 15 | 15 | fail | 5987 |
| 11 | 13 | 134a 2 | 22/41 | 21 | 21 | fail | 5979 |
| 12 | 13 | 134a 4 | 146/192 | 61 | 60 | **keep** | absent |
| 13 | 13 | 133a 2 | 35/100 | 34 | 40 | fail | 5981 |

**Why keep dive 5 open?** File 6 gives the expected ID and a clock difference of -17.506 s, close to both accepted matches on 12 May. It needed at least 66 hits and a margin of 22. It got 58 and 15. Tightening the window gives 57 hits. In the opposite direction, file 10 clears 60% but picks the wrong date by a single hit over competing fits. The earlier counts of 109 and 22 in [#2547](../photo-names/after.txt) for files 6 and 10 concern pulse intervals between 2 and 6 ms. Here we start from all 115 and 23 times, then thin close marks.

## What survives

| File | Dive start on tag, s | Tag minus boat, s | Fitted scale | 15 ms hits | Unit scale hits | Longest run at 30 ms |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 7006 | -17.493 | 0.99900 | 64 | 45 | 22 |
| 7 | 17088 | -17.761 | 1.00000 | 37 | 38 | 8 |
| 8 | 4008 | -21.374 | 0.99875 | 98 | 85 | 22 |
| 12 | 10985 | -21.372 | 0.99900 | 144 | 106 | 31 |

- Four of twelve searchable files passed. All four survived 15 ms and moving the camera origin five seconds each way. Repeating within each date leaves the same two leads on each. Dropping 12 May loses both 133a matches. These are two reused dates, with no independent estimate of error.
- **Only file 7 passed at unit scale.** File 3 then gets exactly 60% but only ten more hits than its reversed control. The fitted scales and differences combine clock, propagation and selection effects. They are not measurements of drift.
- No run reached the 48 consecutive marks needed for the [search-click comparison](../../discoveries/click-imprint.md). The longest runs are the same with and without requiring no extra original marks between successive hits.
- Only file 8 has supporting photographs among the four. The clocks themselves used photographs. No photograph in the window does not imply the whale was alone. A copied train, a reflection or a nearby animal could still explain a link. No caller, recipient or reaction is established.

## Could missing openings still be in the workbook?

[After seeing the scores](coverage-plan.md), we kept only filename day and first mark, even for file 9. On 133a **only 3, 5 and 6** can fall in the first ten minutes with ±120 s or ±300 s. Allowing a mark anywhere in a dive with ±120 s expands that to 1 through 6. The corresponding counts on 134a are 2, 3 and 3. Each bound is attainable with distinct files. The opening limit depends on both the window and the assumed clocks.

[Mevorach et al., Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12594971/#Tab3) report 63 first-click recordings for 2016 across units A, FU and J. The workbook gives 59 distinct first-click names, 13 on these two dates. We use names, without assuming four missing files. Of 69 names across recording types, all parse. Seven further names on these two dates are systematic group recordings. Excluding shared names because [the types can overlap](../../theories/current/ipiclock.md), none of those seven passed the same timing test. On the first systematic file, dive 1 on 133a fits the clock (-17.255 s) but has 126/309 hits against 82 and 87. These files do not supplement the first-click sample.

The archive and the paper share a field project and a recording method. The [search and credit record](../../SOURCES.md#s4616d-five-dive-search) documents the missing link. The 133a record was used for training in [#4614](https://github.com/DenisSergeevitch/whales2human/pull/4614). Keep the two dates separate and all versions of each encounter together. No progress check changes.

**What would settle it?** A key from whale 4 to a deployment and the five selected dive starts, or original synchronized per-click selections with a verified link to the paper. Check 7006 and 17088 s first, then the failed 13703 s lead. No contact made.

## Replay

Python 3.12.10, NumPy 2.2.6, from the repository root. Set `D` to a directory outside git containing these files. Use original bytes, with no conversion of the workbooks.

- `S120/IPI_dataset.xlsx` from the [pinned Project CETI release](https://github.com/Project-CETI/Predicting-Mesoscale-Movements-of-Sperm-Whale-Units-in-the-Caribbean-Through-Social-Dynamics/blob/547f93d41a4d0c8fc4fa2dc1bd36a9dd1d3aef0c/IPI_dataset.xlsx)
- `S1645B/Konrad_Sperm_Whale_PhotoID_Dominica_2005_2016.xlsx` from [Dryad via Zenodo](https://zenodo.org/records/4937636)
- `S429C/clall.txt` only from the [T-2648 input instructions](../click-imprint/README.md#inputs-and-commands)

```sh
python3 -I experiments/five-dives/test_match.py
python3 -I experiments/five-dives/match.py "$D"
python3 -I experiments/five-dives/openings.py "$D"
python3 -I experiments/five-dives/match.py "$D" --systematic
```

Expect seven tests, main/tight/fixed/date-only dive counts 4/4/1/4, opening bounds above and no systematic passes. Scale is 1 + step/4000, offset in 5 ms ticks. The three flags use -5, 0 and +5 s on the origin. A separate implementation read the original tables, searched all scales by FFT correlation and recounted individual pairs directly. The primary matches, margins, runs and clock sensitivities agreed. The literature search and reading Table I are manual.
