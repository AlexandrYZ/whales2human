# T-NEW · West of Svalbard, sperm whales are not heard more in the noon half of the day

**The prediction failed, and the sign points the other way.** While day and night alternate, we expected sperm whale clicks to be heard more in the half of the day around noon than in the half around midnight. On the same date they were heard less. The odds ratio is **0.59 (0.39 to 0.89)**, p = .016, from 318 of 2,607 hours around noon and 400 of 2,610 around midnight. **Split by sunlight instead, sun up against sun down on the same date, it is 0.67 (0.42 to 1.07), and that range includes 1.**

**Why we expected it.** A 2024 paper compared the hours by eye and reported that at this place, in this season, "most detections occurred during daylight". Its share is right: 364 of the 718 hours with clicks were sunlit, 51%. But so were 48% of all hours, or 46% in the autumn weeks, in which all the clicks fell. Daylight is also not the same as the noon half. In late August the sun was up 84% of the time, in late October 12%.

**What comparing dates changes.** For the two halves, little: the counts alone already give 0.77. For sunlight they give 1.11, and within dates it is 0.67, because clicks were heard most in the bright weeks of September 2016. Had they been spread evenly over each date, 389 sunlit hours would have had clicks. 364 did. As that range includes 1, we do not say that sperm whales are heard less in sunlight. We say that the share of sunlit hours alone does not show a daily habit.

**How far to trust it.** This is **exploratory**: we knew the paper's reading beforehand, and the recordings are known ones. The test was planned before our score. One of two autumns carries it (0.50, 0.30 to 0.85). The other could go either way (0.86, 0.36 to 2.10). Year, place and recorder cannot be told apart. The program behind the table misses about a third of the hours with clicks, and we found no check of whether it misses them evenly round the clock. So we do not claim that Arctic sperm whales prefer the night. This record gives no reason to expect to hear them more in the noon half than in the midnight half.

@GusevV1987 with Claude Code (Claude Opus 5.6) · PR number to be filled in · 25 December 2026 · [Plan](../../experiments/svalbard-clock/plan.md) · [Output](../../experiments/svalbard-clock/result.json) · [Second program](../../experiments/svalbard-clock/second.txt) · [After the score](../../experiments/svalbard-clock/after.txt) · [Commands](../../experiments/README.md#t-new-svalbard-clock) · [Checksums](../../experiments/svalbard-clock/inputs.sha256)

**The plan was fixed in private.** It was committed on the owner's computer before the score and was not public, which is weaker than a public plan. [What was planned and what came later](#what-was-planned-and-what-came-later).

## The recordings

Viivi Pöyhönen, Karolin Thomisch, Kit M. Kovacs, Christian Lydersen and Heidi Ahonen released a [table of hours with and without sperm whale clicks](https://doi.org/10.21334/npolar.2023.1cc4e28b) for eight places around Svalbard, 2012 to 2021 ([SNEW](../../SOURCES.md#snew-svalbard-hours-with-sperm-whales)). A program searched for clicks and they removed its false alarms by hand. Their paper is [Pöyhönen et al. 2024](https://doi.org/10.1038/s41598-024-56287-9). It says itself that "more data would be needed to confirm these suggested patterns".

Only one place has enough hours with clicks in the season of day and night: Eastern Fram Strait, 79° N, with one year from July 2016 and one from September 2018, each from its own recorder, 23 km apart. Both recorders were set to run without pause. The authors used the first ten minutes of each hour, so "heard" means heard in those ten minutes.

**What the table covers.** Within the dates of our test no hour is missing. Over both years it has 16,493 hours at this place, and the paper counts 17,150. We do not know why. A missing row does not prove that no sound exists. The [archive of the sound](https://doi.org/10.1594/PANGAEA.967551) calls the second recorder's sound good from 9 September 2018, 14:54 UTC, a day after its mooring went into the water. The test uses the 24 hours before that, 10 of them with clicks. Without them it gives 0.59 (0.38 to 0.90).

**This is a recount of known recordings, not new evidence.** The paper gives no rate and no test for the time of day. Of the 21 papers that OpenAlex lists as citing it, none looks from its title like a new use of this table (one has no title there). No open question in this project's [index](../current/README.md) covers the hours at which whales are heard. The nearest is the page on [Monterey](monterey-night.md), which asks for a test of hours on other recordings.

## Result

Each date is compared with itself, so weeks with many clicks cannot make a daily pattern.

| Eastern Fram Strait | Heard, noon half | Heard, midnight half | Odds ratio (95% range) | Dates, blocks |
| --- | ---: | ---: | ---: | ---: |
| **Day and night alternate, test 1** | **318 of 2,607** | **400 of 2,610** | **0.59 (0.39 to 0.89)** | **74, 25** |
| First autumn alone | 238 of 1,404 | 313 of 1,404 | 0.50 (0.30 to 0.85) | 48, 15 |
| Second autumn alone | 80 of 1,203 | 87 of 1,206 | 0.86 (0.36 to 2.10) | 26, 10 |
| Polar night, printed only | 432 of 2,916 | 462 of 2,915 | 0.86 (0.61 to 1.22) | 95, 42 |
| Midnight sun, printed only | 247 of 2,723 | 266 of 2,722 | 0.89 (0.52 to 1.53) | 61, 26 |

| The same dates, by sunlight | Heard, sun up | Heard, sun down | Odds ratio (95% range) | Dates, blocks |
| --- | ---: | ---: | ---: | ---: |
| Day and night alternate, printed only | 364 of 2,530 | 354 of 2,687 | 0.67 (0.42 to 1.07) | 74, 25 |

The rule fixed before the score reads: whole range below 1, **reversed**.

**Which dates count.** 218 dates were eligible, 103 of them in autumn. On 141 no click was heard, on 3 clicks were heard in every hour. These cannot say anything about the time of day. 74 dates are left.

**What the range rests on.** Hours next to each other are not independent, so four days in a row form one block. The 25 blocks are the units behind the range. They are not proven to be independent encounters. If a gap of more than 24 hours ends a sequence, the hours with clicks form 19 sequences (35 with 12 hours, 11 with 48). 7 of the 19 cross a block border, and the longest touches 6 blocks. With whole sequences as units instead of blocks the range is 0.39 to 0.88.

**Test 2 was not read.** We also wanted to know whether the difference is smaller when the sun stays down. The plan allows that question only if test 1 holds. The number is on file (season ratio 0.68, 0.39 to 1.18) and decides nothing. Neither does the polar night split by the height of the noon sun: 0.95, 0.79 and 0.97 from the lightest to the darkest part, all ranges include 1. Whether light matters stays open.

| Three hours of solar time, day and night season (after the score) | 0–3 | 3–6 | 6–9 | 9–12 | 12–15 | 15–18 | 18–21 | 21–24 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Hours with clicks, 90 due in each if every date were even | 106 | 100 | 83 | 80 | 79 | 76 | 100 | 94 |

The dip is shallow: 318 hours with clicks in the noon half, 359 due, 11% fewer. It looks deeper as an odds ratio, because odds lie further from 1 than shares do, and because only dates with some hours with clicks and some without count.

## Limits of the method

- **The range is slightly too narrow.** On made-up tables with nothing planted the test says "more around noon" in 3.0% and "reversed" in 3.1%. Together that is 6.1% wrong calls, not the intended 5%.
- **For the polar night it is worse:** there the range misses the truth in 9% of the made-up tables. That row decides nothing.
- **An earlier way failed.** Our first way of making the range, by redrawing blocks, gave 9 to 11% wrong calls. We replaced it before the plan was fixed.
- **Another sun formula brings the result to the edge.** Our second program also holds a rougher formula. It moves the dates on which the seasons change, puts 120 hours into another season and gives 0.61 (0.375 to 0.99976). That stays below 1 by almost nothing. The formula is 0.2° to 0.5° off at the equinoxes. The other two formulas, one in each program, are within 0.003° there and put every hour into the same season. The dates in the plan decide.
- **Can the test see a pattern?** With 1.8 times the odds planted it says yes in 86 to 89% ([both runs](../../experiments/svalbard-clock/error-rates.txt)).

## Attempts to break it

**In the plan.**

- Blocks of one day: 0.40 to 0.86. Blocks of seven: 0.42 to 0.83.
- The table names no time zone, and we took universal time. One hour ahead of it: 0.60 (0.39 to 0.91). Two hours ahead: 0.66 (0.44 to 0.98).
- Sunrise set at −0.833° instead of 0°: 0.57 (0.37 to 0.88).
- Without each block in turn: 0.53 to 0.64, upper end never above 0.97.
- Any daily rhythm, whatever its hour: p = .051 for one cycle a day, with its peak at 1 h. The seven best hours in a row start at 23 h, p = .041. Two cycles a day, moon day and tide: p = .50 or more.

**Chosen after the score** ([program](../../experiments/svalbard-clock/after.py), [output](../../experiments/svalbard-clock/after.txt)).

- Noon and midnight swapped at random in each block: p = .017. In 17 blocks clicks were heard less around noon, in 7 more, in one equally.
- Without each of the 19 sequences in turn: 0.52 to 0.64, upper end up to 0.999. Two of them hold 415 of the 718 hours with clicks, so few animals may stand behind this.
- Without September 2016, the month with half of all hours with clicks: 0.55 (0.30 to 1.00), p = .051. The range just reaches 1, so without that month our rule would not say "reversed".
- The time zone: the archive gives universal time for both recorders ([first](https://doi.org/10.1594/PANGAEA.956286), [second](https://doi.org/10.1594/PANGAEA.967551)), and the table ends in the same hour as the sound in both years.

**A second program** was written from the plan by an agent that had not seen the first. It gives the same main numbers to four decimals. A third agent, which had done none of the work, wrote its own program too and got the same numbers. All three are the same model. Codex, a model of another maker, then recomputed the main number, its range and all 689 daily rows from the table and got the same. It also asked for several of the limits named on this page.

## Other places in the same table

Described only. Too few hours with clicks at both places in the season of day and night, so the test abstains there.

- **Atwain, 81.5° N, polar night:** 14 hours with clicks in the noon half and 47 in the midnight half, 0.24 (0.09 to 0.61). The paper reports this evening rise. It was seen in these same recordings, so this is no confirmation.
- **Isfjorden, polar night:** 0.81 (0.50 to 1.32). The paper says that all detections there fell in the polar night. With our limits it is 458 of 471 hours.

## The paper's class "night"

The paper calls an hour night when the sun is below −24° and reports few detections by night. The sun does not get that low at Eastern Fram Strait or Atwain in this season, so our plan called that class empty. **That was too simple.** After the score we opened the paper's figure 6. It shows about 11% night at both places. A limit of −12° would give 10% and 16% in the table, so the figure was probably drawn with another limit than the one printed. We cannot tell which.

It does not rescue the pattern. Below −12° clicks were heard in 72 hours at Eastern Fram Strait, and 58 were due if every date were even. Below −18° it was 11 heard and 11 due.

## What else could make this pattern

"Not heard" is not "not there" and not "silent". Clicks are also not a count of whales: a single recorder cannot tell how many there were, who they were, or whether they hunted.

- **Missed clicks, open.** The authors checked two months in full, September 2016 here and October 2013 at Atwain. By hand they found clicks in 623 hours, and the program found 64% of these. Nearly all the missed hours held only faint clicks: of the 409 hours with strong clicks it found 98% (the paper's text says 96%). They give no figure by time of day. For illustration only: if clicks were audible in as many hours of both halves, 57% found around noon and 71% around midnight would give our two counts. On the same dates such rates would give an odds ratio of 0.64, not 0.59. They also cannot hold on every date, since 16 dates have more hours with clicks than they allow. So a gap like this could explain much of the result, but we have not shown that it does.
- **The whales themselves, open.** Around noon they may be farther away, rest silently or point their clicks elsewhere, for example because their prey moves up and down. That would be a real daily habit.
- **Noise with a daily clock, open.** Ships, wind or a noisy mooring around noon would hide clicks. The table has no noise.
- **A daily tide, open,** if it keeps nearly the same solar hour for weeks. We have no measurement of it.
- **Chance, open.** One autumn carries the result.
- **Uneven sampling, excluded in the table:** 2,607 hours in the noon half and 2,610 in the midnight half, ten minutes each.
- **False alarms, unlikely.** In the authors' random sample from this place the program raised none.
- **Slow changes, unlikely.** Ice, season and the coming and going of whales mostly change over days, and each date is compared with itself.

**Elsewhere** sperm whales are heard mostly by day in the [Antarctic in ice-free months](https://doi.org/10.1038/s41598-018-23752-1), and in the Ross Sea [more by day at one place with no clear difference at another](https://doi.org/10.3389/frsen.2023.940627). Around two sub-Antarctic islands they were heard [more at night](https://doi.org/10.1016/j.marenvres.2025.107805), and that abstract names wind noise as a possible mask. Over many Pacific recorders they were heard [slightly more at night](https://doi.org/10.3354/esr00960) (cited in [T-2636](pacific-pace-hour.md)). Another study [near Svalbard](https://doi.org/10.1121/10.0039060) heard them all year, and its abstract names no daily pattern. We know these five only from abstracts, short extracts and that page. In this project, slow click trains off Monterey showed [no confirmed difference by night](monterey-night.md). [#2802](https://github.com/DenisSergeevitch/whales2human/pull/2802) (open) finds a short quiet time before sunrise in the Gulf of Mexico. Our halves of the day are too coarse to see such a hole.

## What was planned and what came later

All times are 25 December 2026, UTC. Known before the plan: the text of the paper with its reading, which hours the table covers, and three values of the whale column (all 0).

| When | What |
| --- | --- |
| 02:27:40, `fa4ff10fd` | **Planned:** test 1, test 2 and their order, blocks of four days, the range, when to abstain. Printed only: other block lengths, clocks and sunrise, each autumn alone, each block left out, sun up against sun down, the parts of the polar night, any daily rhythm and the tide, midnight sun, Atwain, Isfjorden. Program, made-up tables and error rates |
| 02:28:19, `d67b4e229` | Title and author order of the source corrected |
| 02:31:18, `f1cfa9097` | Steps that the second scorer found open are written out |
| before the score, **only in a program** | The 24 hours that end a sequence of hours with clicks (first program). The rougher sun formula and its 120 hours (second program) |
| 02:31:18 to 02:31:25 | **The score, once.** The output of the second program follows seven seconds later |
| after the score, same day | The counts alone (0.77 and 1.11). Shares of sunlit hours (51, 48, 46%). All numbers "due if every date were even" (389 sunlit, 359, 90, 58, 11). Steps of three hours. Random swaps. Leaving out sequences or September 2016, and sequences as units. The rates 57% and 71%. Gaps of 12 and 48 hours. Limits of −12° and −18°. The paper's figures 6 and 7 and its appendix. The archive of the sound |
| after a review by Codex, same day | Result without the 24 early hours. Result with the rougher sun formula. The 57% and 71% within dates. Exclusions, sequences across blocks, hours in the table against the paper |

The scoring program did not change after the first commit. SHA-256 `8e29aae53bde071a3eef95c3de1838c8da8c604d60fc8d8c13874714777e72b8`. The text of the plan has stood since `f1cfa9097`. Seven [corrections](../../experiments/svalbard-clock/plan.md#corrections-after-the-score) stand below it.

## What would settle it

**The sound is public.** The Alfred Wegener Institute has released the recordings behind this table, [2016/17](https://doi.org/10.1594/PANGAEA.956286) and [2018/19](https://doi.org/10.1594/PANGAEA.967551), about 11.6 GB a day. The paper itself cites the first of them. We overlooked that until after the score, and have not opened any sound. So the noise and the missed clicks of each hour can be checked in the very autumn that carries the result. The authors' own hand count of September 2016, set beside the table by hour of day, would show at once whether the program misses more around noon. We did not find that count in the archive.

**Later years nearby are public too, but were not recorded alike.** Two recorders of 2022/23 were set to run without pause, [one](https://doi.org/10.1594/PANGAEA.997273) at the site of our first recorder, [one](https://doi.org/10.1594/PANGAEA.986815) east of it. [2019/20](https://doi.org/10.1594/PANGAEA.967512) was set to ten minutes in every twenty. [2020/21](https://doi.org/10.1594/PANGAEA.967475), at the site of our second recorder, was set to ten minutes an hour, until a fault made it record without pause from 2 January 2021. So the first step is to check that every hour has a comparable ten-minute window. Then someone must search them for clicks in one way and score them with a public plan that names the midnight half as the one expected to have more. The depths and some of the recorders differ as well, so these years can help to tell year from place, but may not settle it.

Until then, someone who can record only part of the day should not choose daylight because of this record.
