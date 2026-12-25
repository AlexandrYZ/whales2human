# T-NEW · West of Svalbard, sperm whales are not heard more by day on the same date

**The prediction failed, and the sign points the other way.** A 2024 paper compared the hours by eye. It read that, while day and night alternate, "most detections occurred during daylight" at its site west of Svalbard. We asked the same table a stricter question: on the **same date**, are whales heard more in the half of the day around noon than in the half around midnight? They were heard less, in 318 of 2,607 hours around noon and 400 of 2,610 around midnight. Compared within each date, the odds ratio is **0.59 (0.39 to 0.89)**, p = .016. The two counts alone give 0.77, because they pool dates on which whales were heard often, rarely or not at all.

**Why the count pointed to daylight.** 51% of the hours with whales were sunlit, but so were 48% of all hours recorded, or 46% without the spring days, when no whale was heard. Whales were also heard most in September 2016, when the sun was still up more than half of the time. Had every date been even round the clock, 389 of the 718 hours with whales would have been sunlit. 364 were. The published share in daylight is right. It is not a sign of a daily habit.

**How far to trust it.** Two autumns, each with its own recorder, 23 km apart, and 19 visits (24 hours without whales end a visit, a rule that stood in the program before the score but not in the text of the plan; with 12 hours it would be 35 visits, with 48 hours 11). The first autumn carries it (0.50). The second alone could go either way (0.86, 0.36 to 2.10). Split by sunlight, as in the paper, instead of by noon and midnight, the sign is the same but the range includes 1 (0.67, 0.42 to 1.07). Year, place and recorder cannot be told apart. The program behind the table also finds only about two thirds of the hours with whales, and we found no check of whether it finds as many around noon as around midnight. So we do not say that Arctic sperm whales prefer the night. We say that this record gives no reason to expect more of them by day than by night. Taken together, the two years do not fit twice the odds by day.

@GusevV1987 with Claude Code (Claude Opus 5.6) · PR number to be filled in · 25 December 2026 · [Plan](../../experiments/svalbard-clock/plan.md) · [Output](../../experiments/svalbard-clock/result.json) · [Second program](../../experiments/svalbard-clock/second.txt) · [After the score](../../experiments/svalbard-clock/after.txt) · [Commands](../../experiments/README.md#t-new-svalbard-clock) · [Checksums](../../experiments/svalbard-clock/inputs.sha256)

**The plan was fixed in private.** It was committed on the owner's computer before the score and was not public, which is weaker than a public plan. [Commits and times](#the-plan-and-what-changed).

## The recordings

Viivi Pöyhönen, Karolin Thomisch, Kit M. Kovacs, Christian Lydersen and Heidi Ahonen released, for eight places around Svalbard, [every recorded hour of 2012 to 2021 with or without sperm whale clicks](https://doi.org/10.21334/npolar.2023.1cc4e28b) ([SNEW](../../SOURCES.md#snew-svalbard-hours-with-sperm-whales)). A program searched for clicks and they removed its false alarms by hand. At Eastern Fram Strait they used the first ten minutes of each hour, so "heard" means heard in those ten minutes. Their paper is [Pöyhönen et al. 2024](https://doi.org/10.1038/s41598-024-56287-9). It says itself that "more data would be needed to confirm these suggested patterns". Only one place has enough hours with whales in the season of day and night: Eastern Fram Strait, 79° N, with one year from July 2016 and one from September 2018.

**This is a recount of known recordings, not new evidence.** We knew the paper's reading before we wrote the plan, and predicted the same. For the time of day the paper gives no rate and no test, and it shows hours of the clock for Atwain only. Of the 21 papers that OpenAlex lists as citing it, none looks from its title like a new use of this table (one has no title there). No open question in this project's [index](../current/README.md) covers the hours at which whales are heard. The nearest is the page on [Monterey](monterey-night.md), which asks for a test of hours on other recordings.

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

**Test 2 was not read.** We also wanted to know whether the difference is smaller when the sun stays down. The plan allows that question only if test 1 holds. The number is on file (season ratio 0.68, 0.39 to 1.18) and decides nothing. Neither does the polar night split by the height of the noon sun: 0.95, 0.79 and 0.97 from the lightest to the darkest part, all ranges include 1. Whether light matters stays open.

| Three hours of solar time, day and night season | 0–3 | 3–6 | 6–9 | 9–12 | 12–15 | 15–18 | 18–21 | 21–24 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Hours with whales, 90 due in each if every date were even | 106 | 100 | 83 | 80 | 79 | 76 | 100 | 94 |

The dip is shallow: 318 hours with whales around noon, 359 due, 11% fewer. It looks deeper as an odds ratio, because odds lie further from 1 than shares do, and because only dates with some whales and some empty hours count.

## Attempts to break it

**In the plan.** The sign holds in each of these.

- Blocks of one day: 0.40 to 0.86. Blocks of seven: 0.42 to 0.83.
- The table names no time zone, and we took universal time. One hour ahead of it: 0.60 (0.39 to 0.91). Two hours ahead: 0.66 (0.44 to 0.98). After the score we found that the [archive of the sound](https://doi.org/10.1594/PANGAEA.956286) gives universal time for both recorders ([the second](https://doi.org/10.1594/PANGAEA.967551)), and that the table ends in the same hour as the sound in both years.
- Sunrise set at −0.833° instead of 0°: 0.57 (0.37 to 0.88).
- Without each block in turn: 0.53 to 0.64, upper end never above 0.97.
- Sun up against sun down on the same date: 0.67 (0.42 to 1.07). This range includes 1.
- Any daily rhythm, whatever its hour: p = .051 for one cycle a day, with its peak at 1 h. The seven best hours in a row start at 23 h, p = .041. Two cycles a day, moon day and tide: p = .50 or more.

**Chosen after the score** ([program](../../experiments/svalbard-clock/after.py), [output](../../experiments/svalbard-clock/after.txt)).

- All numbers "due if every date were even" (389, 359, 90, 58 and 11) and the table in steps of three hours. They explain the result and decide nothing.
- Noon and midnight swapped at random in each block: p = .017. In 17 blocks whales were heard less around noon, in 7 more, in one equally.
- Without each of the 19 visits in turn: 0.52 to 0.64, upper end up to 0.999. Two visits hold 415 of the 718 hours with whales, so few animals may stand behind this.
- Whole visits as units instead of four-day blocks: 0.39 to 0.88.
- Without September 2016, the month with half of all hours with whales: 0.55 (0.30 to 1.00), p = .051. The range just reaches 1, so without that month our rule would not say "reversed".

**A second program** was written from the plan by an agent that had not seen the first. It gives the same main numbers to four decimals. A third agent, which had done none of the work, wrote its own program too, got the same numbers, and found several of the limits named on this page. All are the same model, so this checks the arithmetic and the wording, not the idea.

**Can the test see a pattern?** On made-up tables with nothing planted it calls "more by day" in 3.0% and "reversed" in 3.1%. With 1.8 times the odds planted it says yes in 86 to 89% ([both runs](../../experiments/svalbard-clock/error-rates.txt)).

## Other places in the same table

Described only. Too few hours with whales at both sites in the season of day and night, so the test abstains there.

- **Atwain, 81.5° N, polar night:** 14 hours with whales around noon and 47 around midnight, 0.24 (0.09 to 0.61), 12 visits. The paper reports this evening rise. It was seen in these same recordings, so this is no confirmation.
- **Isfjorden, polar night:** 0.81 (0.50 to 1.32). The paper says that all whales there were heard in the polar night. With our limits it is 458 of 471 hours.

## The paper's class "night"

The paper calls an hour night when the sun is below −24° and reports few detections by night. **With −24° no hour at Eastern Fram Strait or Atwain was night in that season.** The sun does not get that low there. Our plan therefore called that class empty.

**That was too simple.** After the score we opened the paper's figure 6. It shows about 11% night at both places. A limit of −12° would give 10% and 16% in the table, −24° gives none, so the figure was probably drawn with another limit than the one printed. We cannot tell which.

It does not rescue the pattern. Below −12° whales were heard in 72 hours at Eastern Fram Strait, and 58 were due if every date were even. Below −18° it was 11 heard and 11 due. Few hours with whales are dark there because few hours are dark: 14% of those recorded lie below −12°, 3.5% below −18°.

## What else changes between noon and midnight

"Not heard" is not "not there" and not "silent".

- **Missed whales, open.** The authors checked two months in full, September 2016 here and October 2013 at Atwain. By hand they found whales in 623 hours. The program found 64% of these. The table has 402. Nearly all the missed hours held only faint clicks: of the 409 hours with strong clicks it found 98% (the paper's text says 96%). So the table mostly shows hours with strong clicks. If the program found 57% around noon and 71% around midnight, that alone would make our result. The 64% is in the appendix, which we opened after the score. The paper's text, which we knew, gives the 623 hours and the 96%.
- **The whales themselves, open.** Around noon they may be farther away, rest silently or point their clicks elsewhere, for example because their prey moves up and down. That would be a real daily habit, but not fewer whales.
- **Noise with a daily clock, open.** Ships, wind or a noisy mooring around noon would hide whales. The table has no noise.
- **A daily tide, open,** if it keeps nearly the same solar hour for weeks. Both autumns have the same phase.
- **Recording schedule, excluded.** Every hour was sampled alike, 2,607 around noon and 2,610 around midnight.
- **False alarms removed by hand, unlikely.** In the authors' random sample from this place the program raised none.
- **Slow changes, unlikely.** Ice, season and the coming and going of whales mostly change over days, and each date is compared with itself.
- **Chance, open.** One autumn carries the result.

Clicks are also not a count of whales. A single recorder cannot tell how many there were, who they were, or whether they hunted.

**Elsewhere** whales are heard mostly by day in the [Antarctic in ice-free months](https://doi.org/10.1038/s41598-018-23752-1), and in the Ross Sea [more by day at one place with no clear difference at another](https://doi.org/10.3389/frsen.2023.940627). Around two sub-Antarctic islands they were heard [more at night](https://doi.org/10.1016/j.marenvres.2025.107805), and that abstract names wind noise as a possible mask. Over many Pacific recorders they were heard [slightly more at night](https://doi.org/10.3354/esr00960) (cited in [T-2636](pacific-pace-hour.md)). Another study [near Svalbard](https://doi.org/10.1121/10.0039060) heard them all year, and its abstract names no daily pattern. We know these five only from abstracts, short extracts and that page. In this project, slow click trains off Monterey showed [no confirmed difference by night](monterey-night.md). [#2802](https://github.com/DenisSergeevitch/whales2human/pull/2802) (open) finds a short quiet time before sunrise in the Gulf of Mexico. Our halves of the day are too coarse to see such a hole.

## The plan and what changed

| 25 December 2026, UTC | Commit | |
| --- | --- | --- |
| 02:27:40 | `fa4ff10fd` | Plan, program, made-up tables and error rates |
| 02:28:19 | `d67b4e229` | Title and author order of the source corrected |
| 02:31:18 | `f1cfa9097` | Steps that the second scorer found open are written out |
| 02:31:18 to 02:31:25 | | The program scores the table once. The output of the second program follows seven seconds later |

The scoring program did not change after the first commit. SHA-256 `8e29aae53bde071a3eef95c3de1838c8da8c604d60fc8d8c13874714777e72b8`. Known before the score: the text of the paper, which hours were recorded, and three values of the whale column (all 0). We opened figures 6 and 7 and the appendix only afterwards.

## What would settle it

**The sound is public.** The Alfred Wegener Institute has released the recordings behind this table, [2016/17](https://doi.org/10.1594/PANGAEA.956286) and [2018/19](https://doi.org/10.1594/PANGAEA.967551), about 11.6 GB a day. The paper itself cites the first of them. We overlooked that until after the score. So the noise and the missed whales of each hour can be checked in the very autumn that carries the result. The authors' own hand count of September 2016, set beside the table by hour of day, would show at once whether the program misses more whales around noon. We did not find that count in the archive.

**So are later years nearby:** [2019/20](https://doi.org/10.1594/PANGAEA.967512), [2020/21](https://doi.org/10.1594/PANGAEA.967475), and two recorders of 2022/23 ([one](https://doi.org/10.1594/PANGAEA.986815), [two](https://doi.org/10.1594/PANGAEA.997273)). One of 2022/23 (two) stands at the site of our first recorder and 2020/21 at the site of our second, both at about 300 m depth instead of 808 and 836 m. That can separate year from place. We found them after the score and have not opened any sound. Someone must first search them for clicks, in the first ten minutes of each hour. Then score them the same way, with a public plan that names the midnight half as the one expected to have more.

Until then, someone who can record only part of the day should not choose daylight because of this record.
