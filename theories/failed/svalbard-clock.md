# T-NEW · West of Svalbard, sperm whales are heard more by day

**The prediction failed, and the sign points the other way.** A 2024 paper compared the hours by eye. It read that, while day and night alternate, "most detections occurred during daylight" at its recorder west of Svalbard. We asked the same table a stricter question: on the **same date**, are whales heard more in the half of the day around noon than in the half around midnight? They were heard less, in 318 of 2,607 hours around noon and 400 of 2,610 around midnight. The odds ratio is **0.59 (0.39 to 0.89)**, p = .016.

**Why the count pointed to daylight.** 51% of the hours with whales were sunlit, but so were 48% of all hours recorded. Whales were also heard most in September 2016, when the sun was still up more than half of the time. Had every date been even round the clock, 389 of the 718 hours with whales would have been sunlit. 364 were. The published count is right. It is not a sign of a daily habit.

**How far to trust it.** Two autumns, one recorder, 19 visits (24 hours without whales end a visit). The first autumn carries it (0.50), the second alone could go either way (0.86, 0.36 to 2.10). So we do not say that Arctic sperm whales prefer the night. We say that this record gives no reason to expect them by day, and that twice the odds by day do not fit it.

@GusevV1987 with Claude Code (Claude Opus 5.6) · PR number to be filled in · 25 December 2026 · [Plan](../../experiments/svalbard-clock/plan.md) · [Output](../../experiments/svalbard-clock/result.json) · [Second program](../../experiments/svalbard-clock/second.txt) · [After the score](../../experiments/svalbard-clock/after.txt) · [Commands](../../experiments/README.md#t-new-svalbard-clock)

**The plan was fixed in private.** It was committed on the owner's computer before the score and was not public, which is weaker than a public plan. [Commits and times](#the-plan-and-what-changed).

## The recordings

Viivi Pöyhönen, Karolin Thomisch, Kit M. Kovacs, Christian Lydersen and Heidi Ahonen released, for eight recorders around Svalbard, [every recorded hour of 2012 to 2021 with or without sperm whale clicks](https://doi.org/10.21334/npolar.2023.1cc4e28b). They removed false alarms by hand. Their paper is [Pöyhönen et al. 2024](https://doi.org/10.1038/s41598-024-56287-9). It says itself that "more data would be needed to confirm these suggested patterns". Only one place has enough hours with whales in the season of day and night: Eastern Fram Strait, 79° N, with one year from July 2016 and one from September 2018.

This is a recount of known recordings, not new evidence. We knew the paper's reading before we wrote the plan, and predicted the same.

## Result

Each date is compared with itself, so weeks with many whales cannot make a daily pattern. Four days in a row count as one block, because hours next to each other are not independent.

| Eastern Fram Strait, noon half against midnight half | Heard at noon | Heard at midnight | Odds ratio (95% range) | Days, blocks |
| --- | ---: | ---: | ---: | ---: |
| **Day and night alternate, test 1** | **318 of 2,607** | **400 of 2,610** | **0.59 (0.39 to 0.89)** | **74, 25** |
| First recorder-year alone | 238 of 1,404 | 313 of 1,404 | 0.50 (0.30 to 0.85) | 48, 15 |
| Second recorder-year alone | 80 of 1,203 | 87 of 1,206 | 0.86 (0.36 to 2.10) | 26, 10 |
| Polar night, printed only | 432 of 2,916 | 462 of 2,915 | 0.86 (0.61 to 1.22) | 95, 42 |
| Midnight sun, printed only | 247 of 2,723 | 266 of 2,722 | 0.89 (0.52 to 1.53) | 61, 26 |

The rule fixed before the score reads: whole range below 1, **reversed**.

**Test 2 was not read.** We also wanted to know whether the difference is smaller when the sun stays down. The plan allows that question only if test 1 holds. The number is on file (season ratio 0.68, 0.39 to 1.18) and decides nothing. Whether light matters stays open.

| Three hours of solar time, day and night season | 0–3 | 3–6 | 6–9 | 9–12 | 12–15 | 15–18 | 18–21 | 21–24 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Hours with whales, 90 due in each if every date were even | 106 | 100 | 83 | 80 | 79 | 76 | 100 | 94 |

The dip is shallow: 318 hours with whales around noon, 359 due, 11% fewer. It looks deeper as an odds ratio because only dates with some whales and some empty hours count.

## Attempts to break it

**In the plan.** The sign holds in each of these.

- Blocks of one day: 0.40 to 0.86. Blocks of seven: 0.42 to 0.83.
- The table names no time zone, and we took universal time. One hour ahead of it: 0.60 (0.39 to 0.91). Two hours ahead: 0.66 (0.44 to 0.98).
- Sunrise set at −0.833° instead of 0°: 0.57 (0.37 to 0.88).
- Without each block in turn: 0.53 to 0.64, upper end never above 0.97.
- Sun up against sun down on the same date: 0.67 (0.42 to 1.07). This range includes 1.
- Any daily rhythm, whatever its hour: p about .05. Moon day and tide: p above .5.

**Chosen after the score** ([program](../../experiments/svalbard-clock/after.py), [output](../../experiments/svalbard-clock/after.txt)).

- Noon and midnight swapped at random in each block: p = .017. In 17 blocks whales were heard less around noon, in 7 more, in one equally.
- Without each of the 19 visits in turn: 0.52 to 0.64, upper end up to 0.999. Only six visits have more than 24 hours with whales, so few animals may stand behind this.

**A second program** was written from the plan by an agent that had not seen the first. It gives the same main numbers to four decimals. Both agents are the same model, so this checks the arithmetic, not the idea.

**Can the test see a pattern?** On made-up tables with nothing planted it calls "more by day" in 3.0% and "reversed" in 3.1%. With 1.8 times the odds planted it says yes in 86 to 89% ([both runs](../../experiments/svalbard-clock/error-rates.txt)).

## Other places in the same table

Described only. Too few hours with whales at both sites in the season of day and night, so the test abstains there.

- **Atwain, 81.5° N, polar night:** 14 hours with whales around noon and 47 around midnight, 0.24 (0.09 to 0.61), 12 visits. The paper reports this evening rise. It was seen in these same recordings, so this is no confirmation.
- **Isfjorden, polar night:** 0.81 (0.50 to 1.32). The paper says that all whales there were heard in the polar night. With our limits it is 458 of 471 hours.

## "Few by night" in the paper

The paper calls an hour night when the sun is below −24° and reports few detections by night. **With −24° no hour at Eastern Fram Strait or Atwain was night in that season.** The sun does not get that low there. Our plan therefore called that class empty.

**That was too simple.** After the score we opened the paper's figure 6. It shows about 11% night at both places. A limit of −12° would give 10% and 16% in the table, −24° gives none, so the figure was probably drawn with another limit than the one printed. We cannot tell which.

It does not rescue the pattern. Below −12° whales were heard in 72 hours at Eastern Fram Strait, and 58 were due if every date were even. Few hours with whales are dark there because few hours are dark, 14% of those recorded.

## What else could explain it

- **Noise with a daily clock.** Ships, wind or a noisy mooring around noon would hide whales. The table has no noise. "Not heard" is not "not there" and not "silent".
- **A daily tide** that keeps nearly the same solar hour for weeks. Both autumns have the same phase.
- **Chance,** with one autumn carrying the result.
- **Clicks are not whales.** One recorder cannot tell how many there were, who they were, or whether they hunted.

**Elsewhere** whales are heard mostly by day in the [Antarctic in ice-free months](https://doi.org/10.1038/s41598-018-23752-1), and in the Ross Sea [more by day at one place with no clear difference at another](https://doi.org/10.3389/frsen.2023.940627). We know both from their abstracts and short extracts. In this project, slow click trains off Monterey showed [no confirmed difference by night](monterey-night.md), and that page asked for a test of hours on other recordings. [#2802](https://github.com/DenisSergeevitch/whales2human/pull/2802) (open) finds a short quiet time before sunrise in the Gulf of Mexico. Our halves of the day are too coarse to see such a hole.

## The plan and what changed

| 25 December 2026, UTC | Commit | |
| --- | --- | --- |
| 02:27:40 | `fa4ff10fd` | Plan, program, made-up tables and error rates |
| 02:28:19 | `d67b4e229` | Title and author order of the source corrected |
| 02:31:18 | `f1cfa9097` | Steps that the second scorer found open are written out |
| 02:31:25 | | The program scores the table once, the second program seven seconds later |

The scoring program did not change after the first commit. SHA-256 `8e29aae53bde071a3eef95c3de1838c8da8c604d60fc8d8c13874714777e72b8`. Known before the score: the text of the paper, which hours were recorded, and three values of the whale column (all 0). We opened figures 6 and 7 and the appendix only afterwards.

## What would settle it

New recorder-years west of Svalbard with the noise of each hour, and the same score. Fix in public beforehand that the midnight half is expected to have more. Until then, someone who can record only part of the day should not choose daylight because of this record.
