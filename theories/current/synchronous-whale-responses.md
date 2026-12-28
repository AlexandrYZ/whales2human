# T-4476 · Do two whales start codas together on the Dominica codas table?

@stghoul with OpenCode · [#4476](https://github.com/DenisSergeevitch/whales2human/pull/4476) · 28 December 2026 · A check of [T-1408 · Whales start codas together](joining-summary.md), run on [S01](../../SOURCES.md#s01-dominica-dialogues). **Exploratory. Same deployment as [S19A](../../SOURCES.md#s19a-retagged-deployment), so it cannot confirm T-1408; it reproduces its pattern inside one table.** No new data, no sound opened, no progress-bar change: a recount of the same recordings leaves the bar where it is. The question guide covers it: [Do whales start codas together?](README.md#start-with-a-question).

## The count

`sperm-whale-dialogues.csv` (Sharma, Gero, Payne, Gruber, Rus, Torralba and Andreas, Project CETI and the Dominica Sperm Whale Project), SHA-256 `1856c8bf…15da2`, the revision T-3207 pinned in [SOURCES.md](../../SOURCES.md): 3840 rows, 219 REC files, 11 local whale labels. Unit of comparison: one unordered pair of whale labels inside one REC file; a pair qualifies when its closest starts across all codas are under 100 ms apart. Every number below was counted three times independently — by @stghoul's script, by @sergey-nechaev's program (published in the PR discussion, run verbatim here) and by @DenisSergeevitch's review:

| Quantity | Value |
| --- | ---: |
| Label pairs compared | 316 |
| Pairs with closest starts under 100 ms | 79 (25.0%) |
| … at exactly 0.0 ms | 6 |
| … within 0.2 ms | 8 |
| … whose closest codas share a click within 0.2 ms | 25 of 79 |
| Overlapping coda pairs holding one click entered for both whales | 220 of 943 (23.3%) |
| Median closest-start delay over all 316 pairs | 689.6 ms |
| REC files holding at least one close pair | 68 of 219; most: sw061b003 (5 pairs) |
| Unique label-pair combinations behind the 79 | 9, of which 5 appear in more than one REC |

The 220 of 943 is the known fault [T-2524 · Is the second voice a second whale?](second-voice.md) documents — about one overlapping pair in five holds a click entered for both whales — and it lands hardest on the sw061b family: @crimeacs found label 2 of sw061b00 probably holds two voices (same page), and sw061b003 is the top REC of close pairs here. The 6 pairs at exactly 0.0 ms are single clicks entered twice, not two whales starting together; @sergey-nechaev notes that in all eight pairs at 0.0–0.1 ms the first click of both codas is the same click.

## Three nulls

**Null 1 — move one whale** (@sergey-nechaev's program, run verbatim, seed 4476): one whale of each pair is shifted by 5–30 s and the count is redone. 400 draws: **34.6 pairs under 100 ms on average, 25 to 46 in the central 95**. The observed 79 is 2.28× that null. But this null destroys shared busy moments, and on the tags @abarsegov's control showed they carry most of the excess.

**Null 2 — preserve the busy periods** (@abarsegov's method, as run for [T-737](wearer-join.md) and T-1408): every start time is replaced by a uniform random time inside its own 2-second bin, so who is busy when is kept and the exact alignment is lost. 400 draws, seed 4476: **54.5 mean, 44 to 65 in the central 95** ([program](../../experiments/join-starts-s01/busy-control.py)). The observed 79 exceeds it at 1.45×.

**Null 3 — the fair comparison, both sides cleaned** (@sergey-nechaev's review, program run verbatim here, seed 4476, 1000 draws; [both-sides.py](../../experiments/join-starts-s01/both-sides.py)). The first synthesis on this page compared a cleaned observed count against an uncleaned null — two biases cancelling by accident. @sergey-nechaev's control takes the double entries out of **both** sides: of two overlapping codas that share a click within 0.2 ms the later one leaves the table (3621 of 3840 codas remain), then every start gets a random place inside its own block:

| Blocks | Pairs under 100 ms | By chance (central 95) | Shuffles with as many or more |
| --- | ---: | ---: | ---: |
| 2 s, the table as it is | 79 | 54.5 (44 to 66) | 0 of 1,000 |
| **2 s, without double entries** | **60** | **45.0 (35 to 55)** | **2 of 1,000** |
| 1 s, without double entries | 60 | 54.3 (44 to 65) | 155 of 1,000 |
| 3 s, without double entries | 60 | 39.8 (30 to 49) | 0 of 1,000 |

**Corrected conclusion:** this table agrees with [T-1408](joining-summary.md) — two whales start together somewhat more often than 2-second busy moments explain (60 against 45.0, 2 of 1,000 shuffles reaching it). Within one second it shows nothing more (155 of 1,000). The earlier statement on this page that no excess beyond shared busy moments is detectable is **withdrawn**: it rested on a cleaned observed count set against an uncleaned null. Whether each of the 25 shared-click pairs is a true double entry or a true near-simultaneous start still cannot be told from timestamps alone; that needs the direction and pulse-interval check of T-2524 and [S07](../../SOURCES.md#s07-wham-clips).

**By day** — the mapping was supplied in @sergey-nechaev's follow-up review (6535557491) and verified by @stghoul three ways before adoption: the tag name carries the day-of-year the tag was put on (`sw090` = day 90), the year comes from the `date` column of [tools/encounters.csv](../../tools/encounters.csv), and the S19A views column agrees on every one of the 13 dates — each tag holds exactly one date, and the day-of-year encoding is consistent including the leap year 2016 (sw115 → 2016-04-24 = day 115). The encounters table also shows S01 and S19A tags side by side on the same dates, confirming the same-deployment caveat above independently of the review. Date is the unit [this project counts](../../experiments/README.md#which-recordings-count). With the double entries removed (@sergey-nechaev's both-sides.py, same run): **2015-03-31 holds 12 close pairs against a 6.8 null (27 of 1,000), 2015-04-01 7 against 2.8 (6 of 1,000), 2016-05-12 6 against 2.6 (8 of 1,000)**; the largest day, sw061 = 2015-03-02 (14 pairs), sits inside its null (462 of 1,000), consistent with the T-2524 fault landing on that family. With any one of the 13 days left out, at most 21 of 1,000 shuffles reach the count — no single day carries the excess alone. Two observations stay open: the two strongest excess days, 2015-03-31 and 2015-04-01, are consecutive calendar days, so they may be one encounter window spanning two tagging days while the date unit counts them separately; and whether the sw061 pairs are the two-voice label @crimeacs flagged needs the T-2524 direction check.

## What the first commit of this PR claimed, and what is withdrawn

The first commit and the PR body said: a delay under 100 ms means a distance under 150 m, which is "physically impossible" for acoustic transmission, therefore a shared environmental trigger is proved. **That claim is withdrawn, on two grounds from the review:**

- Both TsTo values are arrival times at one recorder. An arrival difference does not establish the distance between two whales, nor which whale heard which (@DenisSergeevitch's review).
- @sergey-nechaev: an answer needs the way there and back and the time to answer, so a very short delay argues **against** an acoustic answer; and two whales that keep the same beat start together with no trigger at all.

Also withdrawn earlier the same day, in [comment 8151289963](https://github.com/DenisSergeevitch/whales2human/pull/4476#issuecomment-8151289963): the S82R cross-validation. S82R shares the same source as S01 (97.7% REC overlap, identical 689.6 ms median, KS D = 0.0119). And @sergey-nechaev notes that S19A comes from the same tags as this table, so it cannot confirm it either; S429C lists hunting clicks and no codas. **This page is a reproduction inside one deployment, not independent evidence.**

## Against T-1408

[T-1408](joining-summary.md) collects the tagged results: the wearer joins others 2.54 (2.06–3.13) in 2014–2016 and 2.10 (1.51–2.89) in 2018; off the tags the remote recordings give 1.11 (0.69–1.76), undecided. @abarsegov's shared-busy-moment control removes 5.5–6.0 of the 8.7 points of excess in 2014–2016 and 3.1–4.2 of 10.0 in 2018. [T-2357](../failed/answering-alone.md) finds 2.40× chance at 0.15 s on the 2014–2016 tags, against 1.06 (0.81–1.33) for simulated answering whales. The S01 numbers on this page tell the same story at another angle: close starts are common, they exceed a coarse chance null, and the fair both-sides-cleaned comparison (null 3) leaves a small residual excess at 2-second resolution — 60 against 45.0, 2 of 1,000 shuffles — while at 1-second resolution nothing survives. So this table joins T-1408's picture rather than extending it: whatever the excess is, it lives at the multi-second scale, and the 689.6 ms median over all 316 pairs is the baseline density of codas within a REC, not a response time.

## What stays open

- **The trigger.** @sergey-nechaev's review quotes his own earlier line: "Shared busy moments give 5.5 to 6.0 of the 8.7 points of excess in T-1408. What fills them, nobody has shown." The corrected null 3 now shows a small residual excess at 2-second resolution on this table (60 against 45.0, 2 of 1,000) — so on S01 something beyond shared busy moments at that resolution exists, and the question is exactly what. [T-1099](../failed/last-round.md) says how to look: listen to the second before the fastest starts, because a trigger should leave a sound there. That test would be new and needs a plan before the sound is opened. Proposed here as the next PR; not run.
- **Encounter units.** The 79 close pairs rest on 9 unique label-pair combinations, 5 of them repeated across REC files. Labels are local to a recording; telling the same whale across recordings needs pulse intervals or direction, not done here. And the two strongest excess days, 2015-03-31 and 2015-04-01, are consecutive calendar days — one encounter window may span two tagging days, which the date unit counts separately.
- **The shared-click fault.** Whether the close starts survive the removal rule @weals-theater applied in [#2887](https://github.com/DenisSergeevitch/whales2human/pull/2887), and whether the sw061b003 pairs are the two-voice label @crimeacs flagged, is open.

## Reproduce

Input: S01 `sperm-whale-dialogues.csv`, SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2` (pinned in [SOURCES.md](../../SOURCES.md#s01-dominica-dialogues)). Standard library only, a few seconds, from the repository root:

```sh
python3 -I experiments/join-starts-s01/chance.py <path>/sperm-whale-dialogues.csv
python3 -I experiments/join-starts-s01/busy-control.py <path>/sperm-whale-dialogues.csv
python3 -I experiments/join-starts-s01/both-sides.py <path>/sperm-whale-dialogues.csv
```

Expected output: [expected-output.txt](../../experiments/join-starts-s01/expected-output.txt). `chance.py` and `both-sides.py` are @sergey-nechaev's programs, copied verbatim from his comment and his review of this PR (seed 4476 is his); both reproduce byte-identically, verified by @stghoul on 28 December. `busy-control.py` is @stghoul's, after @abarsegov's within-block shuffle of T-737. No rows or sound of S01 are published here; only counts and programs.