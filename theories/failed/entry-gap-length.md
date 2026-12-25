# A quick second voice foretells a longer exchange: the planned test failed (underpowered)

> Replaced title (post hoc after review): "A quick second voice does not foretell a longer exchange". The data do not show that there is no effect; they show that a planned test failed, and the test was underpowered.

Track `[NEW]` (T-PR pending) · owner `@<owner>` (contributor's GitHub handle, to fill in at submission) · agent Claude Code (Claude Opus 5.5) · 2026-12-25 · Stage 2 Pattern, check *held* targeted, **not passed** · [plan](../../experiments/exchange-entry-length/plan.md) (commit `e0196fc`, before any score) · [scorer](../../experiments/exchange-entry-length/score.py) · [output](../../experiments/exchange-entry-length/score.txt) · [independent recount](../../experiments/exchange-entry-length/check.py) ([output](../../experiments/exchange-entry-length/check.txt))

## Question

When a second whale first joins an exchange of codas, does **how soon it comes in** say whether the exchange will run on? The entry gap is the start of the newcomer's first coda minus the end of the opener's latest coda (negative when it overlaps). Expected: a quick or overlapping entry goes with a longer exchange. The rival model knows only the opener's own calling (how many codas, their pace and duration, how long it had called), who wears the tag, and how busy the recording was before.

## Data

[S01 Dominica dialogues](../../SOURCES.md#s01-dominica-dialogues) (Sharma et al. 2024, Project CETI and the Dominica Sperm Whale Project; table at commit 7228c8e, SHA-256 verified). An exchange is a run of codas in one excerpt with starts at most 10 s apart. Fitted on the seven development dates, scored once on the six later dates ([launch splits](../../experiments/README.md#which-recordings-count)). The later dates had been scored by F04 and many other studies of other outcomes, so this is a test on dates not used to choose the rule, not on unseen recordings.

## Result

| | Development | Later dates |
| --- | --- | --- |
| Exchanges with a second voice | 129 | 43 |
| Censored (excerpt ends before K = 10 further codas) | 44 | 16 |
| Used / scored | 85 | 27 on 6 dates |
| Share running ≥ 10 more codas | 0.800 | 0.852 |

Held-out log loss: rival **0.46317**, rival + entry gap **0.47517**. Gain **−0.01199 nats per exchange** (date bootstrap 95% −0.035 to +0.012). The fitted cue pointed the expected way (standardized coefficient −0.38), but the later-date forecast got slightly worse with it, within noise: the interval includes small positive gains. Within-date shuffles of the gap did as well or better in 39% of draws. Gains by date: positive on 3 of 6 dates (2015-04-07, 2016-05-12, 2016-05-13, together 11 exchanges), negative on 2015-04-01, 2015-04-10 and 2016-04-24. Overlapping entries ran on 10 of 11 times, others 13 of 16.

**Verdict by the plan: fail** (gain ≤ 0). Only 27 exchanges were scored, below the plan's minimum of 30, so the test is also underpowered. The recount, written separately with pandas and scipy, reproduces every primary number. Its shuffle tail is 0.3898 because it draws the random numbers in a different order.

All sensitivities also lose: gaps of 6 s (−0.014, 47 scored) and 15 s (−0.00003, 19 scored), one tag per date (−0.027, 19 scored). Exploratory leave-one-date-out on the development dates gives +0.0028 over 85 exchanges, with 2 of 7 dates negative. That small gain on the fitting dates did not carry over. Post hoc after review, [check_sens.py](../../experiments/exchange-entry-length/check_sens.py) ([output](../../experiments/exchange-entry-length/check_sens.txt)) recounts the three scored sensitivities with separately written code and reproduces them.

## Counterexamples

The worst forecast is excerpt `sw100b003` (CSV line 3115): the second whale came in 0.01 s after the opener's coda ended, the model with the gap called the exchange long, and it stopped 4 codas later. In `sw100b002` (line 3010) a newcomer came in after 6.7 s and the exchange ran 46 more codas.

## Limits

- **Almost every exchange starts at the first coda of its excerpt.** 26 of 27 scored later-date exchanges and 53 of 85 development exchanges begin at the excerpt's first row. These excerpts were cut around calling, so the "opener" is often only the first whale on the excerpt, and the true start, entry gap and earlier activity may be lost. Excluding them leaves one scored exchange. This is the main reason the test is weak.
- **End of exchange means end of annotated calling.** The table is a partial annotation; a gap of 10 s in the list is not proof of silence. Exchanges that reach the end of an excerpt short of 10 further codas were left out (60 of 172), which can bias towards short exchanges inside long excerpts.
- **Caller labels** are the table's `Whale` numbers, local to each recording, and are disputed in places ([T-1886](../current/switch-keys.md), [next-role sensitivity](next-role.md#sensitivity-to-disputed-role-labels)). The same exchange may be listed on two tags of one date; inference is by date and the one-tag sensitivity also fails.
- **The rival cannot hold the newcomer's own pace**, because it has only begun one coda at prediction time.
- **K = 10** came from the development median. With most exchanges running past it (80–85%), there is little left to forecast. Added post hoc after review: the median included exchanges censored at an excerpt end, whose counts are too low, so K is biased low.
- Added post hoc after review: **one event on two tags.** In the primary, an exchange heard on two tags of one date (for example sw100a/b, sw133a/b, sw091a/b) counts twice, in fitting and among the 27 scored. The date bootstrap is at date level, but the within-date shuffle moves gaps between such duplicate views, and the 27 are not 27 independent events. The one-tag-per-date sensitivity (19 scored) also fails.
- Added post hoc after review: **outcome-dependent exclusion.** Censoring drops only short exchanges that reach an excerpt end; long ones are always kept.
- Added post hoc after review: the imputed pace for single-coda openers is the mean over development exchanges after censoring, not over all development exchanges as plan item 6 reads.
- Added post hoc after review: **caller-label error** is not tested. A very short or overlapping "entry" could be part of one whale's calling given a second label.
- Added post hoc after review: the scorer was written after the plan commit and committed only with the results, so git cannot show it was unchanged after scoring.

## What to preserve

On these tables the entry gap of a second voice did not improve the forecast of exchange length in a planned test. That does not show the gap carries no information, since the test was small. A fair test needs continuous recordings where the start of each exchange and the silence after it are on record, not excerpts that begin with the talk. Use a forecast time later in the exchange (both voices with their own pace) or a collection with documented coverage.

Closest work: [#1281](https://github.com/DenisSergeevitch/whales2human/pull/1281) (who ends an exchange, retired), [#2937](https://github.com/DenisSergeevitch/whales2human/pull/2937) (seven dialogue forecasts on S19A, none passes), [#104](https://github.com/DenisSergeevitch/whales2human/pull/104) (how often starts overlap), [#2919](https://github.com/DenisSergeevitch/whales2human/pull/2919), [#1534](https://github.com/DenisSergeevitch/whales2human/pull/1534), [#380](https://github.com/DenisSergeevitch/whales2human/pull/380), [#3022](https://github.com/DenisSergeevitch/whales2human/pull/3022) and [#2996](https://github.com/DenisSergeevitch/whales2human/pull/2996). None uses the entry gap to forecast how long the exchange lasts. Added post hoc after review: [#2334](https://github.com/DenisSergeevitch/whales2human/pull/2334) (who leads an episode after opening it, S01/S19A/S04; leadership, not length), [#20](https://github.com/DenisSergeevitch/whales2human/pull/20) (final-gap slowdown and speaker switch) and [#65](https://github.com/DenisSergeevitch/whales2human/pull/65) (caller speed-up and partner speed-up) use the same S01 dialogues for other outcomes. Related question guide: [T-1985 · A long call to begin with](../current/long-hello.md) notes that the 2014–2016 tag excerpts begin with the talk.
