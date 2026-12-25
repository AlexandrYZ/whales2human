# T-2865 · Sperm whales that are known to have gone quiet: none of our four recorder rules notices

**Our rules are blind to whales that stay away for days.** In September 2016 sperm whales off Nova Scotia almost vanished from a sea floor recorder during eight days of naval sonar. That is [known](https://doi.org/10.1038/s41598-022-05930-4) and not our finding. We made our own table from the sound of the same recorder, and the loss is in it: 90% missing. Then we ran four rules of this project on it. All four answer "undecided".

**Why?** Three of them count a burst of sonar only if a whale clicked just before it. After the first day there was nobody left. One of 11 bursts counts. The fourth treats the whole exercise as one gale and looks at the days after it. From one gale it can never say "fewer".

**A second fault: complete silence never counts.** If every burst is followed by silence, the three rules find 100% missing and still say "undecided", however many bursts there are. They compare the time after with the time before, and that comparison is empty when no whale ever clicks afterwards.

**A simpler rule sees it.** Take the exercise as one block, do not ask who clicked before, and compare with the same hours on days without sonar. It prints a loss here, and on 5% of other dates. But with one exercise it needs a huge loss: it catches half of the whales going missing only every second time.

**What this does not touch.** One exercise cannot prove a rule good, only show that it is blind. And the pages on ships, pilot whales and boats ask about visits of hours, not days. For losses tied to single visits two of these rules do work, given enough visits ([below](#what-the-rules-can-see)). No verdict changes.

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2865](https://github.com/DenisSergeevitch/whales2human/pull/2865) · 25 December 2026 · [plan, public before the score](../../experiments/went-quiet/plan.md) (a192d9dbd) · [score](../../experiments/went-quiet/results/score.txt) · [checks after the score](../../experiments/went-quiet/results/after.txt) · [second count](../../experiments/went-quiet/results/check.txt)

## The question

Pages here say that sperm whales did not go quiet after [ships](https://github.com/DenisSergeevitch/whales2human/pull/2706), after [pilot whales](https://github.com/DenisSergeevitch/whales2human/pull/2752) or after [gales](https://github.com/DenisSergeevitch/whales2human/pull/2774). Is that a calm whale or a blunt tool? One finds out by running the tool on a whale that is known to react. That was done with [narwhals](https://github.com/DenisSergeevitch/whales2human/pull/2797) (one of four rules saw the loss) and [porpoises and dolphins](https://github.com/DenisSergeevitch/whales2human/pull/2822) (three of four). It had not been done with sperm whales on a recorder.

[Stanistreet and others 2022](https://doi.org/10.1038/s41598-022-05930-4) give the case. Their recorder heard sperm whales in 83% of the hours in the eight days before the exercise, in 9% during it and in 26% in the eight days after.

## Is the loss in our table?

Yes. Our program listened to 22 seconds of every 20 minutes for almost two years and asked: is a sperm whale clicking in a steady row? The paper used other recordings of the same instrument, and people checked every hour.

| September | 5 to 12 | **13 to 20 (sonar in 2016)** | 21 to 28 |
| --- | ---: | ---: | ---: |
| Hours a day with a whale, 2016, ours | 13.1 | **2.2** | 5.1 |
| the same, from the paper's figure 6 | 20 | **2** | 6 |
| 2015, ours | 10.5 | 10.5 | 6.8 |
| the same, from the paper | 15 | 15 | 9 |

- From 14 to 19 September we hear none. The gap lasts 158 hours, from the afternoon of the 13th to the morning of the 20th. The paper has 148 hours. In months rich in whales our next longest gap is 93 hours. In winter, when whales are rare, gaps of up to 316 hours occur.
- **From the first to the last sonar 90% are missing**, with the recordings that hold sonar left out. None of 167 other dates shows as much (at most 73%).
- Without any one of the eight days it is 88 to 100%.
- **Does sonar only hide the clicks?** Not at this size. We laid real clicks over the 104 recordings with sonar. Of rows 15 dB over the background 88% were found, against 99% in quiet recordings. At 12 dB it was 65 against 78%.

## The rules

Sonar plays the ship, the pilot whales, the boat or the gale. "Missing" is the share of clicks or whale time that did not come.

| Rule | Bursts counted | Missing | It prints | Other dates on which it prints a loss | Reading by the plan |
| --- | ---: | ---: | --- | ---: | --- |
| T-2706, after a ship | 1 of 11 | 100% | undecided | 7% | cannot tell, blind by design |
| T-2752, after pilot whales | 1 of 11 | 100% | undecided | 10% | cannot tell, blind by design |
| T-2757, after a boat comes | 1 of 11 | 100% | undecided | 4% | cannot tell, blind by design |
| T-2774, after a gale | 1 of 1 | 31% in the three days after | undecided | 0% | cannot tell, blind by design |
| **Block** | all | 90% | **loss** | 5% | **sees it** |

So: **none of the four.** The plan had forecast this from trials on other dates. In 2015, on the same eight days, no rule prints a loss.

T-2774 also computes the loss *during* a gale, 96% here, but gives no verdict on it.

**One change was needed.** As written, the first three rules ask that a loss stays without any one week, recorder or month. A single exercise can never meet that. We let the day take their place. The programs are otherwise as committed.

## What the rules can see

Trials with planted losses, the sonar pattern moved to other dates of the same recorder. Share of tries in which a rule prints a loss:

| Planted | T-2706 | T-2752 | T-2757 | T-2774 | Block |
| --- | ---: | ---: | ---: | ---: | ---: |
| **One exercise** | | | | | |
| nothing | .07 | .06 | .03 | .00 | .05 |
| silence for 148 h, as published | .11 | .07 | .07 | .00 | **.97** |
| silence after every burst, 6 h long | .00 | .00 | .00 | .00 | .43 |
| **Eight exercises, 88 bursts** | | | | | |
| nothing | .08 | .03 | .00 | .00 | .02 |
| silence for 148 h each | .05 | .07 | .02 | .00 | **1.00** |
| silence after half of the bursts, 6 h long | .18 | .50 | .62 | .00 | .48 |
| after three quarters | .35 | **.75** | **.87** | .00 | .88 |
| **after every burst** | **.00** | **.00** | **.00** | .00 | 1.00 |

The rows "half" and "three quarters" were added after the score.

- **More exercises do not help** against an absence of days.
- **For a reaction to single bursts T-2752 and T-2757 work,** if there are dozens. That is what they were made for.
- **Then the paradox:** three quarters are seen, all of them are not. In every one of these tables only the comparison with the time before stopped the "yes".
- **Dropping that comparison is no cure for long absences.** Without it the three rules would print a loss on 18 to 30% of the dates with the 148 hours planted, and on 15 to 30% with nothing planted.

**How small a loss can the block rule see?** With one exercise of this length:

| Share of recordings with whales lost, at random | 25% | 50% | 70% | 80% |
| --- | ---: | ---: | ---: | ---: |
| It prints a loss | .16 | .49 | .85 | .99 |

| Days of silence within the eight | 1 | 2 | 4 | 6 |
| --- | ---: | ---: | ---: | ---: |
| It prints a loss | .10 | .19 | .53 | .97 |

## What this means for the pages here

| Page | Its "no" or "undecided" says nothing about |
| --- | --- |
| T-2706, T-2752, T-2757 | whales that leave for days when a source stays or keeps coming back. Later visits meet nobody and are thrown away |
| T-2774 | a single storm, and what happens during it |
| all three visit rules | a reaction so complete that no whale ever clicks after a visit. The size printed beside the word shows it: look at the "missing" figure, not only at the answer |

None of the pages reports a loss near 100%, so the second fault has not hidden anything there.

**For the next test,** on air guns or anything else that lasts for days:

1. Count beforehand how many events would still have a whale before them if the reaction were real.
2. Score the whole time with the source, against days without it, and move the dates to see what chance gives.
3. If the mirror has no events, say "complete silence, mirror empty" and not "undecided".
4. One block needs a loss of about 70%. For less, collect several.

## What it does not show

- **That the block rule is good.** It passed one case, chosen because the loss was known to be huge. That it prints a loss on 5% of other dates is built into it.
- **That sonar silenced the whales.** Whales were last heard at 04:55 on the 13th, an hour *before* the first loud sonar in our list, and once more at 14:15. Ships may have been there earlier. The paper calls its own result a correlation.
- **Silent or gone.** One recorder cannot tell.
- **Faint sonar.** Our list comes from sound levels and has loud sonar only, in 49 clock hours. The authors, who looked at the recordings, have 70, and many more on the 20th. With a lower limit (123 pieces instead of 104) every answer is the same.
- **Faint whales.** The finder finds four in five rows of clicks at 12 dB over the background and one in six at 8 dB. It hears whales in about seven of ten hours in which the paper does. On days without whales in the owners' list it seldom finds one (two or more recordings on 5% of them).
- **Independent dates.** The 122 to 167 other dates share most of their days: about 15 to 20 separate spans.

## Second count

[check.py](../../experiments/went-quiet/check.py), by the same agent from the plan's text, without the first programs. It finds the same 104 pieces, the same 11 bouts and 90.1% missing. A whale clicked in the two hours before the first two bouts only. T-2752 leaves the second out as too long. A finder written anew agrees on 95% of 2,544 recordings. It is a little more generous: 23 recordings with a whale on the eight days, not 17. No other person or agent has checked this yet.

## Sources

Sound, sound levels and daily lists: JASCO Applied Sciences for the Environmental Studies Research Fund, [S2184E](../../SOURCES.md#s2184e-esrf-recordings-off-eastern-canada), [sound](https://doi.org/10.25921/sbnr-8505), [levels](https://doi.org/10.25921/hkvj-6k95), [lists](https://doi.org/10.25921/34f1-fh74). The loss: Joy E. Stanistreet, Wilfried A. M. Beslin, Katie Kowarski, S. Bruce Martin, Annabel Westell and Hilary B. Moors-Murphy 2022, CC BY 4.0. No sound is kept or passed on here. The rules are those of @NikitaZhidkov's pull requests #2706, #2752, #2757 and #2774, all open.
