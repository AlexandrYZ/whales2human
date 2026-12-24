# T-2761 · Right whales answer calls from another part of the bay

**The published claim stands in our test, with limits.** A 2025 study says that right whales "respond to other whales nearby". No whale was identified, so the calls could also come from whales that are only busy in the same hours, or from one whale heard now at one recorder and now at the next. We tested both on the authors' own table, by a rule fixed before the score. About **282 of 2,750 calls (10%)** follow calls at a neighbouring recorder. Played backwards in time the number is **196**. Of the two rival explanations, the first gives about 0 both ways, the second gives as many backwards as forwards.

**Two published details do not stand.** The answer time of 4.6 minutes was set by a limit in the method. And the method cannot report "no answers": in made-up bays where nobody answers it still finds about 164.

**What is shown is loose.** Calls spread to a neighbouring part of the bay within some minutes. Who called is unknown, and calls less than about 20 seconds apart are missing from the table. This is about the North Atlantic right whale, not the sperm whale.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2761](https://github.com/DenisSergeevitch/whales2human/pull/2761) · 25 December 2026 · [plan, public before the score](../../experiments/right-whale-replies/plan.md) · [output](../../experiments/right-whale-replies/output.txt)

## The claim we tested

[Kang and others (2025)](https://doi.org/10.1080/01621459.2025.2501711) ([preprint](https://arxiv.org/abs/2404.12583v1), the version we read) used ten recorders in Cape Cod Bay over nine days in April 2010. The up-call is a contact call. Each call belongs to the recorder that heard it first. After a call the rate goes up for some minutes, also at other recorders. These are at least 7 km apart, so the authors take the answer for another whale's. They released the table and the program, which made this check possible.

If it holds, one whale's sound tells when another calls. That is this project's question, in a baleen whale.

## Result

We changed one thing in their model: the link between neighbours (under 10 km) got a strength of its own, which may be zero. Then we ran time backwards. An answering whale starts *after* its neighbour, but does not stop with it. That makes the two directions differ.

| | Linked to a neighbour | Backwards | Difference |
| --- | ---: | ---: | ---: |
| **Real calls** | **282** | **196** | **86** |
| Needed for "stands" | 100 | | 55 |
| Made-up bays: answers as published | 257 to 264 | 137 to 140 | 117 to 126 (51 to 208) |
| Made-up bays: nobody answers, neighbours busy together | 0 to 14 | 0 to 11 | about 0 |
| Made-up bays: one whale, 10 to 40% of calls missed by the nearest recorder | 81 to 183 | 85 to 183 | about 0 (−63 to 55) |
| 100 bays matched to the real calls, nobody answers | 5 (0 to 29) | | −4 (−42 to 14) |

Ranges hold 90% of the made-up bays. The rule finds true answers in 85 to 100% of them and is wrong in at most 4%, or 12% once the blind spell described below is built in. Forwards beat backwards on 9 of 9 days and at 10 of 10 recorders. The nine days are one stretch in one bay, so they do not replicate each other.

**Other planned numbers**

- **Do calls missed in noise make the link?** No sign. The link does not grow when the first recorder gets noisier: slope 0.13 (−0.29 to 0.54). This check is weak if misses have little to do with noise.
- **The answer time.** The method did not allow a decay slower than 0.150 a minute, and the published value is 0.151. Without the limit 0.110 fits far better (twice the log likelihood +50), a median of 6.3 minutes. Only seven values were tried. The authors state their limit openly.
- **The published count.** Their model gives 358 answers across recorders here, and 164 (141 to 190) in the matched bays without answers. Close to half of the count would be there anyway.
- **How common?** 1,288 calls (47%) have a neighbour's call in the 5 minutes before. Only about 10% of all calls need the link.

## Attempts to break it

All chosen after the score.

| Attempt | Outcome |
| --- | --- |
| Real calls, every recorder moved by whole days ([60 draws](../../experiments/right-whale-replies/after.txt)) | Link 0. The bouts at single recorders do not make it |
| One whale, with real or made-up bouts, sudden starts, other lengths of bouts ([list](../../experiments/right-whale-replies/after.txt), [more](../../experiments/right-whale-replies/semi.txt)) | "Stands" in 0 to 12%, a difference of 86 in 0 to 5% |
| Calls at the two middle recorders are really overflow from the outer ones ([list](../../experiments/right-whale-replies/centre.txt)) | "Stands" in 0 to 2% |
| Something that starts calls suddenly at several recorders at once | "Stands" in 0% |
| Another program with its own fit ([output](../../experiments/right-whale-replies/check.txt)) | 289, backwards 214, difference 75: the same verdict |
| **One recorder left out** ([output](../../experiments/right-whale-replies/drop.txt)) | Link 186 to 293. Difference 63 to 125 for eight of them, but **52 without recorder 8 and 34 without recorder 6**, below the 55 needed |
| **Only neighbours under 8 km** | Difference 13. Made-up answers give 29 (8 to 55) there, so this cannot decide |
| **A plain count without a model** ([output](../../experiments/right-whale-replies/bouts.txt)): neighbours' calls before a bout begins, against after it ends | +16, +5, +37, +11 in four versions. The right direction, but bays without answers give as much, and in the last version true answers would usually give more (17 to 132) |

**The direction in time is the weaker part.** The link itself stays above 100 in every version with neighbours, except when answers are forced to fade within a minute or so (70). That it runs the way of answers leans on recorder 6, and a simple count does not confirm it.

**A blind spell in the table.** We found it only after the score. No two calls in the whole bay are closer than 8.5 seconds, and only 53 gaps are under 20 seconds. It is the same for recorders 14 to 24 km apart ([counts](../../experiments/right-whale-replies/gaps.txt)). Sound needs up to 16 seconds across the array, so the matching of one call on several recorders probably swallowed the others. It does not make a false link in made-up bays. But **a quick answer, if there is one, cannot be seen here.**

## What this means for sperm whale work

- **When callers are unknown, run the test backwards.** One whale under two labels gives the same both ways. That is the open doubt in [humpback answers](../failed/hump-answer.md) and wherever a caller number may split one whale. The check must first be tried on made-up whales with the rhythm of codas, which is far quicker and steadier. It cannot see a conversation that both whales begin and end together.
- **Let the method say "none".** Try it on bays, or days, in which nobody answers.
- **Look for estimates at the edge of their range,** as in [T-2381](https://github.com/DenisSergeevitch/whales2human/pull/2381).

It tells nothing about whether sperm whales answer.

## Limits

- No caller is known. "Another whale" rests on the pattern in time.
- A cause that reaches two recorders one after the other, such as a passing ship, would look like an answer. We did not test it.
- One bay, nine days in a row, one encounter in the sense of this project.
- We read the preprint. The journal text was not accessible to us and its numbers may differ. The released program has the same limits.
- The gate printed 371 answers for the published model, from a looser stop of the fit. The exact number is 358.
- We have not heard the sound or asked the authors.

**What would settle it:** the same table with calls under 20 seconds kept apart, or tags on two whales in one bay. A related [preprint of 2026](https://arxiv.org/abs/2610.27619) by some of the authors located calls of 2009 in the same bay and found 15 to 20 minutes. That year would be a fresh test of the direction in time.

## Repeat it

[Programs and all outputs](../../experiments/right-whale-replies/). Input: `real/data/ccb.RData` from the [authors' repository](https://github.com/bokgyeong/WhaleCallHawkes/tree/cabeef2fea3b6882718c9fe282a90cab0926e610), SHA-256 `2f2b9232…4ba63` (in full in the plan). No licence is stated, so we link to it and copy nothing.

```sh
python3 -I replies.py score ccb.RData
python3 -I check.py ccb.RData
```

Data: Bokgyeong Kang, Erin M. Schliep, Alan E. Gelfand, Tina M. Yack, Christopher W. Clark and Robert S. Schick.
