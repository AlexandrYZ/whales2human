# T-2761 · Right whale calls are linked between neighbouring recorders. Whether another whale answers is less sure

**The published claim passes our test, but only half of it is solid.** A 2025 study says that right whales "respond to other whales nearby". No whale was identified, so the calls could also come from whales that are only busy in the same hours, or from one whale booked now at one recorder and now at the next. We tested both on the authors' own table, by a rule fixed before the score.

- **Solid: calls at neighbouring recorders are linked beyond shared busy hours.** About **282 of 2,750 calls (10%)** follow a neighbour's calls. Where whales are only busy together, the test finds 0 to 14.
- **Less sure: that this is an answer.** With time run backwards the number is **196**, not 282. One whale at two recorders gives as many backwards as forwards. This passes our rule and holds on 8 of 9 days, but at only 5 of 10 recorders.

**Recorders 7 km apart do not mean whales 7 km apart.** The table says only which recorder heard a call first. Two whales side by side, halfway between two recorders, can be booked at both.

This is about the North Atlantic right whale. It tells nothing about whether sperm whales answer.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2761](https://github.com/DenisSergeevitch/whales2human/pull/2761) · 25 December 2026 · [plan, public before the score](../../experiments/right-whale-replies/plan.md) · [output](../../experiments/right-whale-replies/output.txt) · [replay](../../experiments/README.md#t-2761-right-whale-replies) · [corrected after review](#corrected-after-review)

## The claim we tested

[Kang and others (2025)](https://doi.org/10.1080/01621459.2025.2501711) used ten recorders in Cape Cod Bay over nine days in April 2010. The up-call is a contact call. After a call the rate of calls goes up for some minutes, also at other recorders. These are at least 7 km apart, so the authors take the answer for another whale's. They released the table and the program, which made this check possible.

**We read the [preprint of 2024](https://arxiv.org/abs/2404.12583v1), not the journal text.** The two differ: the preprint's summary has more calls at twilight, the journal's has more at night. Numbers of theirs quoted here are the preprint's.

If the claim holds, one whale's sound tells when another calls. That is this project's question, in a baleen whale.

## Result

We changed one thing in their model: the link between neighbours (under 10 km) got a strength of its own, which may be zero. Then we ran time backwards. An answering whale starts *after* its neighbour, but does not stop with it, so the two directions differ.

| | Linked to a neighbour | Backwards | Difference |
| --- | ---: | ---: | ---: |
| **Real calls** | **282** | **196** | **86** |
| Needed for "stands" | 100 | | 55 |
| Made-up bays: answers as published | 257 to 264 | 137 to 140 | 117 to 126 (51 to 208) |
| Made-up bays: nobody answers, neighbours busy together | 0 to 14 | 0 to 11 | about 0 |
| Made-up bays: one whale, 10 to 40% of calls missed by the nearest recorder | 81 to 183 | 85 to 183 | about 0 (−63 to 55) |
| One whale, half its calls booked at a neighbour, *added in review* | 253 (189 to 316) | | 4 (−44 to 50) |
| 100 bays matched to the real calls, nobody answers | 5 (0 to 29) | | −4 (−42 to 14) |

Ranges hold 90% of the made-up bays. The rule finds true answers in 85 to 100% of them. It is wrong in at most 4%, or 12% once the blind spell described below is built in. **One whale with links as strong as the real ones** (117 made-up bays with 240 to 330 linked) reaches a difference of 55 in 3% and of 86 in none ([output](../../experiments/right-whale-replies/review_attack.txt)).

**Other planned numbers**

- **Do calls missed in noise make the link?** No sign. The link does not grow when the first recorder gets noisier: slope 0.13 (−0.29 to 0.54). This check is weak if misses have little to do with noise.
- **How common?** 1,288 calls (47%) have a neighbour's call in the 5 minutes before. Only about 10% of all calls need the link.

## Two details of the preprint do not stand

- **The answer time of 4.6 minutes was set by a limit.** The method did not allow the effect of a call to fade more slowly than 0.150 a minute, and the preprint's value is 0.151. The authors state the limit openly, and the released program still has it. The journal's final number we have not seen. Without the limit 0.110 fits far better (twice the log likelihood +50; seven values tried).
  **But 0.110, or 6.3 minutes, is not a measured answer time either.** Long shared activity in which nobody answers gives 0.110 or slower too: in 80% of made-up bays with activity lasting 120 minutes, against 10% when true answers fade at 0.151 ([output](../../experiments/right-whale-replies/starts.txt)). A gain as large as the real one is rare there (2%). At 0.110, exploratory, the real calls give 318 linked, 193 backwards, difference 125.
- **The method cannot report "no answers".** It gives 358 answers across recorders here, and 164 (141 to 190) in the matched bays where nobody answers.

## Does the direction in time hold everywhere?

Found in review, after the score ([program](../../experiments/right-whale-replies/review_check.py), [output](../../experiments/right-whale-replies/review_check.txt), [made-up bays](../../experiments/right-whale-replies/review_split.txt)). Each day, or each recorder, gets a link strength of its own, so that they can disagree.

| Own strength for each | Forwards ahead | Sum of the differences | The same in made-up bays with answers | One whale at two recorders |
| --- | ---: | ---: | ---: | ---: |
| Day | **8 of 9** | 64 | 89 (42 to 136) or 93 (29 to 161) | 4 (−42 to 63) |
| Recorder | **5 of 10** | **−2** | 51 (7 to 80) or 48 (−10 to 89) | 5 (−55 to 80) |

The background is held in bounds here, for the real and the made-up calls alike (see below). Without that the sums are 70 and 15, and the counts are the same.

**By day the direction holds. By recorder it does not.** Recorders 4, 6 and 7 carry it. Recorders 1 and 8 run the other way, with 0 forwards against 45 and 55 backwards. True answers give a recorder sum as low as the real one in only 2 to 10% of made-up bays, one whale in half of them. Splitting the calls over ten strengths makes each of them uncertain, so this weakens the answer and does not refute it.

## Attempts to break it

All chosen after the score.

| Attempt | Outcome |
| --- | --- |
| **Another program, written by the reviewer from the plan** ([output](../../experiments/right-whale-replies/review_check.txt)) | 277, backwards 195, difference 83: the same verdict |
| Our own second program ([output](../../experiments/right-whale-replies/check.txt)) | 289, 214, 75: the same verdict |
| **Tighter stop and other starting values** ([output](../../experiments/right-whale-replies/starts.txt)) | 282 and 196 move by less than 1 when the starts of the links and the shared curve change. When every parameter is moved, the forward fit can stop at 302 to 348, always with a lower likelihood |
| **Background held in bounds.** In the planned fit the background of recorder 6 runs away, forwards only | 264 to 270 linked, difference **72 to 76**. All nine starts tried then agree |
| Real calls, every recorder moved by whole days ([60 draws](../../experiments/right-whale-replies/after.txt)) | Link 0. The bouts at single recorders do not make it |
| One whale, with real or made-up bouts, sudden starts, other lengths of bouts ([list](../../experiments/right-whale-replies/after.txt), [more](../../experiments/right-whale-replies/semi.txt)) | "Stands" in 0 to 12%, a difference of 86 in 0 to 5% |
| Calls at the two middle recorders are really overflow from the outer ones ([list](../../experiments/right-whale-replies/centre.txt)) | "Stands" in 0 to 2% |
| Something that starts calls suddenly at several recorders at once | "Stands" in 0% |
| **One recorder left out** ([output](../../experiments/right-whale-replies/drop.txt)) | Link 186 to 293. Difference 63 to 125 for eight of them, but **52 without recorder 8 and 34 without recorder 6**, below the 55 needed |
| **Only neighbours under 8 km** | Difference 13. Made-up answers give 29 (8 to 55) there, so this cannot decide |
| **A plain count without a model** ([output](../../experiments/right-whale-replies/bouts.txt)): neighbours' calls before a bout begins, against after it ends | +16, +5, +37, +11 in four versions. The right direction, but bays without answers give as much, and in the last version true answers would usually give more (17 to 132) |

The link stays above 100 in every version with neighbours, except when answers are forced to fade within a minute or so (70).

**A blind spell in the table,** found only after the score. No two calls in the whole bay are closer than 8.5 seconds, and only 53 gaps are under 20 seconds, also between recorders 14 to 24 km apart ([counts](../../experiments/right-whale-replies/gaps.txt)). At neighbours no pair is closer than 10 seconds, where about 69 are expected. The hole lasts about 20 seconds, and sound needs about 6 at most between neighbours. The program holds a hint that another version of the times had closer calls: it uses a constant that would fit a smallest gap of 0.24 seconds. Where that comes from is not stated. Probably the matching of one call on several recorders swallowed the others. It does not make a false link in made-up bays. But **a quick answer, if there is one, cannot be seen here.**

## What this means for sperm whale work

- **When callers are unknown, run the test backwards, and give every recorder or tag its own strength.** One whale under two labels gives the same both ways. That is the open doubt in [humpback answers](../failed/hump-answer.md) and wherever a caller number may split one whale. The check must first be tried on made-up whales with the rhythm of codas, which is far quicker and steadier. It cannot see a conversation that both whales begin and end together.
- **Let the method say "none".** Try it on bays, or days, in which nobody answers.
- **Look for estimates at the edge of their range,** as in [T-2381](https://github.com/DenisSergeevitch/whales2human/pull/2381).

## Limits

- **No caller is known.** "Another whale" rests on the pattern in time. [Urazghildiiev (2014)](https://doi.org/10.1121/1.4898048) grouped 7,264 right whale sounds in the same bay into 559 trains by time and place, so runs of calls from one place are usual there.
- **The reach may be shorter than the array can see.** A [preprint of 2026](https://arxiv.org/abs/2610.27619) by some of the authors used calls of 2009 with their positions. It puts the reach of answers at about 3.8 km, less than the 7.1 km between the two closest recorders here. So the links may come from callers near the line between two recorders.
- A cause that reaches two recorders one after the other, such as a passing ship, would look like an answer. We did not test it.
- One bay, nine days in a row: one encounter in the sense of this project. The days do not replicate each other.
- We have not heard the sound or asked the authors. One agent did the study and another of the same model reviewed it. No person has checked it.

## What would settle it

1. **The positions of these same calls.** Each was heard on at least three recorders and located, but the release holds only the time and the first recorder. Positions would show whether linked calls come from one place or two.
2. The same table with calls under 20 seconds kept apart, or tags on two whales in one bay.
3. The located calls of 2009, a fresh test of the direction in time. That preprint finds about 15 minutes for the answer time.

## Corrected after review

25 December 2026. The planned numbers and the verdict of the rule are unchanged. @DenisSergeevitch reviewed the score, and a second agent of the same model recounted it and attacked it.

- **"Forwards beat backwards on 9 of 9 days and at 10 of 10 recorders."** Withdrawn. Both counts came from one fit with one strength for each direction, so days and recorders could hardly disagree. In 14 made-up bays *without* answers whose difference reached 55 either way, all of them agreed too.
- **"Right whales answer calls from another part of the bay"** was the title. It said more than the data show. So did the next one, "calls spread from one recorder to the next": it named a direction, and the direction is the less sure half. @DenisSergeevitch proposed "linked between neighbouring recorders".
- **"371 answers came from a looser stop of the fit."** Wrong. @DenisSergeevitch asked for other starting values. 371, printed by the [gate](../../experiments/right-whale-replies/rebuild.txt), is a second and worse resting place of the fit. 358 is the better one, and the one the score used.
- **"Two published details"** are details of the preprint.
- Asked for by @DenisSergeevitch and added: 318, 193 and 125 at the decay of 0.110, one whale with links near 282, and the width of the hole between calls. The plan's trials of the decay used 25 bays of each kind, not 80. The numbers above come from 40 new ones.

## Repeat it

[Replay](../../experiments/README.md#t-2761-right-whale-replies). Input: `real/data/ccb.RData` from the [authors' repository](https://github.com/bokgyeong/WhaleCallHawkes/tree/cabeef2fea3b6882718c9fe282a90cab0926e610), [S2761K](../../SOURCES.md#s2761k-right-whale-up-calls). No licence is stated, so we link to it and copy nothing.

Data: Bokgyeong Kang, Erin M. Schliep, Alan E. Gelfand, Tina M. Yack, Christopher W. Clark and Robert S. Schick.
