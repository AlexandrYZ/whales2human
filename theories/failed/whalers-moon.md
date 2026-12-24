# T-2770 · Did whalers meet more sperm whales at some phases of the moon?

**No swing worth counting.** American whalers met sperm whales about as often at every phase of the moon. Between the best and the worst phase the rate differed by 7%, as false months of 24 to 39 days often give (p .32). A difference of 17% or more between any two phases is excluded at 95%. An older claim, more sperm whales at new and full moon, is not supported either.

**What it means here.** The moon can be struck from the list of causes that make two sperm whales look alike from day to day, as far as being met at the surface goes. Even at the limit of 17%, two whales that both followed the moon would be met on the same day only 1.004 times as often as by chance. **It does not show that whales ignore the moon when they hunt at night.**

2026-12-24 · planned test, scored once · @NikitaZhidkov with Claude Code · [#2770](https://github.com/DenisSergeevitch/whales2human/pull/2770) · [Plan](../../experiments/whalers-moon/plan.md) and programs public before the score ([75d818d](https://github.com/NikitaZhidkov/whales2human/commit/75d818d03b24f907025a6a03720faf64316f28dd)) · [Output](../../experiments/whalers-moon/results/score.txt) · [Replay](../../experiments/whalers-moon/README.md)

## The question

Whales near each other do things together, and we often cannot tell company from a shared cause. The moon is a shared cause with exact dates. Many squid rise and sink with moonlight, and sperm whales eat squid.

Whaling ships kept a log for every day at sea, with or without whales. That gives what most sighting lists lack: the days on which nothing was seen.

Others looked before, in other ways. [Holm and Jonsgård 1959](https://icrwhale.org/pdf/SC037167-172.pdf) reported the largest Norwegian catches in the Antarctic near ocean banks at new and full moon (we know the paper only from this later report). [Whitehead 1996](https://doi.org/10.2307/5778) found no link with signs of feeding off Galápagos. Recorders on the sea floor disagree from place to place ([Pacific](https://doi.org/10.3354/esr00960), [Ireland](https://doi.org/10.3354/meps13594), [South Africa and Antarctica](https://doi.org/10.3389/fevo.2026.1918874)). Here, [calls did not follow the moon](moon.md) on 383 dates. We found no earlier test on the American logbooks.

## The test

[American Offshore Whaling Logbook Data](https://whalinghistory.org/av/logs/aowl/), CC BY 4.0, by the New Bedford Whaling Museum, the Nantucket Historical Association and Mystic Seaport Museum.

| Set | Voyages | Ship-days | Days with sperm whales |
| --- | ---: | ---: | ---: |
| Daily logs, copied by Maury (1850s) and the Census of Marine Life (2000s) | 754 | 442,683 | 14,210 |
| Catch charts, copied by Townsend (1930s), other voyages, held out | 627 | 393,972 | 8,006 |

Each ship was compared only with itself inside one lunar month, so that good grounds, seasons and crews drop out. Chance came from 600 false months run through the same program. They keep runs of good days, gaps, and ships that share a date.

A "yes" needed three things: a curve in the daily logs, the same curve in the catch charts, and more of it in sperm whales than in baleen whales. Baleen whales share the crew but not the squid. If sailors only kept a better watch by moonlight, both would follow the moon.

## Result

| Planned step | Result | |
| --- | --- | --- |
| Any curve in the daily logs? | p .32 (needed: under .05) | no |
| Same curve in the catch charts? | p .070 (needed: under .05) | no |
| More than in baleen whales? | p .078 (needed: under .02) | no |
| Largest swing still allowed, 95% | 16.8% (needed for a "no": under 20%) | **no swing worth counting** |

| | Days used | Swing, best to worst phase | Allowed up to |
| --- | ---: | ---: | ---: |
| Sperm whales, daily logs | 13,783 | 6.6% | 16.8% |
| Baleen whales, daily logs | 37,207 | 2.8% | 10.0% |
| Sperm whales, catch charts | 7,479 | 6.5% | 21.2% |

Days are used if the ship logged at least half of that lunar month. 427 days with sperm whales in the daily logs and 527 in the charts fall out by this rule.

**The claim of 1959 (planned).** The rate in the weeks around new and full moon was 0.2% lower than in the weeks between, not higher. More than 2% higher is excluded at 95%. This is the average over the American grounds. Catches near Antarctic banks could still differ.

**By eighths of the lunar month**, from a second program with its own reading of the file. 1 is the ship's own mean.

| Slice begins at | Sperm whales, daily logs | Sperm whales, catch charts | Baleen whales, daily logs |
| --- | ---: | ---: | ---: |
| New moon | 0.99 | 1.01 | 0.99 |
| | 1.01 | 1.00 | 0.99 |
| First quarter | 0.99 | 1.04 | 1.00 |
| | 1.03 | 0.99 | 0.98 |
| Full moon | 0.98 | 0.98 | 1.00 |
| | 0.98 | 0.96 | 1.00 |
| Last quarter | 1.03 | 1.04 | 1.02 |
| | 0.99 | 0.98 | 1.01 |
| Standard error of each | 0.02 | 0.03 | 0.01 |

It sees no curve in any set either (sum of squares 5.3, 7.3 and 6.4, about 7 expected by chance).

## Could the test have seen one?

Before the score, curves were planted in the real tables with a false month as the moon.

| Planted swing | Curve found in the daily logs | Wrong "no" |
| --- | ---: | ---: |
| none | 5% (false alarm) | |
| 10% | 55 to 75% | 13 to 25% |
| 15% | 90 to 99% | 0 to 4% |
| 20% | 100% | 0% |

A full "yes" came out in 0.5% of runs with nothing planted. A planted moonlit watch, 20 to 30% more of every whale at full moon, passed as a sperm whale effect in 3 to 6%.

So a swing of 10% would often be missed. "No" here means less than about 17%, not zero.

## What we tried against it (chosen after the score, unless marked)

- **Are the dates right?** Two teams copied nine of the same voyages. Of 176 days on which the Census has sperm whales, Maury's rows have them on the same date in 122, a day earlier in 39 and a day later in 45. In three of the nine voyages Maury's rows name no sperm whale on any of these days. The dates agree, the species less so.
- **Dates moved by a day either way (planned).** The curve hardly changes.
- **Both sets joined.** Swing 6%, p .19, allowed up to 15%.
- **A hint, not a finding.** In both sets the rate is a little higher about four days before new and full moon. It is the largest of four terms, 2.3 times its noise. One term as large turns up in 11% of false months. In struck whales it is stronger (swing 13%, p .09), in the second half of the sightings stronger than in the first. New logs would have to show it.
- **Seas apart.** Tropics p .13, north of them .85, south .74, Atlantic .90, Pacific and Indian Ocean .27. These parts are small: swings up to 20 to 36% stay possible in each. Curves of opposite sign in different seas could cancel in the total.
- **Only the first day of a run.** Swing 9%, p .11, allowed up to 19%.
- **Pilot whales, grampus and killer whales.** Swing 14%, p .27, only 3,627 days: undecided.
- **Other units (planned).** With the voyage or the lunar month as the unit, the errors are the same size (0.013 to 0.014).

## What it does not show

- Lookouts saw whales by day. Hunting depth, hunting at night and calling could follow the moon without any trace here.
- A ship meets whales if they are near and at the surface. If both changed in opposite ways, the rate would stay flat.
- "Whale" without a species is mostly right whale in Maury's books, says the archive. Some may be sperm whales.
- The catch charts leave out empty days. We counted every day between a voyage's first and last catch as a day at sea.
- Nothing here concerns a caller or a listener.

## Next

For matching from day to day, other shared causes matter more than the moon. For hunting, depth by phase of the moon on tags that ran for weeks would be the test.

## Choices and changes

- Step 3 stood at .05 in the first draft of the plan. It was tightened to .02 after trials with a planted moonlit watch and before any score. The limit for a "no" went from 25% to 20%, also before the score, once the noise was known.
- The plan quotes synthetic voyages run before that change. The [rerun](../../experiments/whalers-moon/results/synthetic.txt) with the final rule is beside it.
- The published plan said that a baleen curve like that of sperm whales would mean "cannot tell". That case did not arise.
- Both programs were written by the same agent. No other person has checked this.
