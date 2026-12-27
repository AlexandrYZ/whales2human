# T-9999 · Is the steadier last gap of `1+1+3` codas there inside single whales?

**Undecided.** A `1+1+3` coda has two long gaps and then two short ones. Off Dominica, [T-2953](cross-ocean-coda-opening-vs-closing-var.md) by @kviz781 found that the last gap varies less, in relative terms, than the first. Its groups mixed all whales of a unit on one date. With one named whale per group the score is about half as large, and its interval reaches past zero. The test shows neither that single whales do this nor that mixing whales makes it.

2026-12-27 · exploratory, on recordings used before · @lebedevilya with an AI agent · [#9999](https://github.com/DenisSergeevitch/whales2human/pull/9999) · [Plan](../../experiments/one-whale-gaps/plan.md) and [check on made-up codas](../../experiments/one-whale-gaps/power.txt), committed in `5a31d26cef` and `c9af6277bc` before scoring · [Output](../../experiments/one-whale-gaps/result.txt) · [Second program](../../experiments/one-whale-gaps/check.txt) · [Replay](../../experiments/README.md#one-whale-gaps)

## Result

The score is ln(spread of the last gap / spread of the first gap). Below zero means a steadier last gap. Brackets are 95% intervals.

| `1+1+3` codas off Dominica (S01) | Cells | Codas | Dates | Score | Interval, dates drawn again |
| --- | ---: | ---: | ---: | ---: | --- |
| Whales of a unit together, as published | 51 | 3,489 | 48 | -0.3048 | -0.4093 to -0.1858 |
| The same, every coda once | 51 | 3,254 | 48 | -0.3089 | -0.4138 to -0.1888 |
| **One named whale per cell** | 38 | 1,233 | 26 | **-0.1713** | **-0.3748 to +0.0817** |

With whales drawn again in place of dates, the one-whale interval is -0.3578 to -0.0264. The plan asked for both intervals below zero. 29 of 38 cells are below zero. There are 15 whales.

**Same cells, mixed against single.** In 22 mixed cells that hold a named whale and at least 5 other codas, the mixed score is -0.3766 and the one-whale score -0.1820. The difference is -0.1945 (-0.4975 to +0.0198). It leans toward the rival, that mixing adds to the effect, but does not show it.

**Rule of the plan.** `WITHIN_WHALE` needed both intervals below zero. `POOLING` needed both above -0.15 and the difference below zero. Neither holds, so the verdict is `UNDECIDED`.

## What pulls in which direction

- **The two periods.** In 2005–2012 the one-whale score is -0.2899 (-0.4685 to -0.1110, 16 dates, 10 whales). In 2014–2016 it is +0.0185 (-0.4165 to +0.5588, 10 dates). The later part is no new evidence. After pairs and unsure names are removed, its 765 named codas are all codas of the tag wearer in S19A, for which T-2953 already gave +0.0191. The early part is a lead, seen in a side check of a known collection.
- **One small cell weighs a lot.** 10 codas of one whale on 2016-05-12 score +2.07, because their first gaps are almost equal. Without that date the mean is -0.2609.
- **The label.** `1+1+3` is given from the gaps, so codas with a short first or a long last gap get another label. The rule is the same for mixed and single cells, but it can take more from a wider group. On made-up codas a similar cut moved the one-whale score by 0.03 or less and the difference between mixed and single by about 0.05. With a fixed cut in place of the label (shorter opening gap over 1.25 times the longer closing gap) the one-whale score is -0.2233 (-0.3167 to -0.1246). This is a side check, and the plan does not let it change the verdict.
- **Other checks.** Quartile range in place of SD: -0.1539 (-0.4283 to +0.0922). Without one whale at a time: -0.2774 to -0.1334. Keeping codas that carry two names: -0.1731.

## How much could this test see?

On made-up codas with the published size inside every whale, the rule found it in 92 to 95% of tables. With mixing alone it said `WITHIN_WHALE` in 3.5%, and `POOLING` in 54 to 64%. These figures are too hopeful. The real one-whale scores differ more from cell to cell (SD 0.61) than I assumed from the mixed cells. With the real spread the chance was at most about 75% (a rough estimate, added after the result).

## Earlier work

- The [T-2931](cross-ocean-coda-duration-cv.md) page by @kviz781, in a check by @solucas1, already split these codas by whale. It looks at the whole length of a coda, not at the first against the last gap.
- [T-3523](../../experiments/gap-contrast/README.md) by @weals-theater tests links between neighbouring gaps after unequal spreads are cancelled out. It says that mixed speakers can break its assumptions. Here the unequal spreads are the question.
- [T-3507](../failed/cross-ocean-even-coda-first-vs-last-var.md) by @kviz781 is about even codas only.
- [T-2631](cross-ocean-gap-elasticity.md) found that the long opening gaps of `1+1+3` stretch more than the short closing gaps when a coda gets slower. A whale that uses both fast and slow `1+1+3` codas could then give a negative score without being "steadier" at the end. That was not tested here.

## Limits

Names come from the catalogue, and a wrong name mixes whales again. Unnamed codas in the mixed cells may be from the named whale, which makes the difference smaller. The same whales come back on several dates. Marking errors were not measured. Nothing here is about listeners or meaning.

**Next.** The same rule on named whales from other dates, with at least 20 codas per cell, scored separately for fast and slow `1+1+3` codas.

**Sources.** [S01](../../SOURCES.md#s01-dominica-dialogues), Sharma, Gero and colleagues, Project CETI and the Dominica Sperm Whale Project. [S19A](../../SOURCES.md#s19a-retagged-deployment), Assayag, Gero, Paradise and Diamant, only to see which codas are the wearer's. Pairs of rows from [T-3074](../../tools/coda-pairs.md) by @lemonleks.
