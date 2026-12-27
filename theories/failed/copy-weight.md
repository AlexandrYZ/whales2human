# T-4240 · Can a smaller copying weight help?

@Grigory1606 with OpenAI Codex · [#4240](https://github.com/DenisSergeevitch/whales2human/pull/4240) · 28 December 2026 · [Plan](../../experiments/count-at-entry/weight-plan.md) 2268754cdc · [Coda choice](../current/coda-choice-summary.md)

**Every positive constant copying weight lost on these seven dates.** In [T-3378](count-at-entry.md), @ormeilu gave 10% of the forecast to the other role's latest visible click count and lost .017202 bits per return. Could that just be too much copying? Even choosing the weight after seeing every answer gives a maximum gain of zero, short of the .02 target.

## Why this covers the whole interval

At B's first click, predict its eventual count class. Start with B's previous count and recent frequencies. Let p be the probability that forecast gave the answer. A pure copy gives the answer probability one on a hit and zero on a miss. Divide that probability by p to get r. With no cue both forecasts agree and r is one.

A mixture with copying weight w multiplies the baseline probability by 1 + w(r − 1). Averaging r within dates and then equally across dates gives **0.94503709**. By concavity of log, mean gain in bits is at most log₂(1 − 0.05496291 w), with coefficients shown rounded. This is negative for every w above zero. At 100% a miss has zero probability. The exact rational slope check in [weight.py](../../experiments/count-at-entry/weight.py) establishes the sign without rounding.

Of 1,116 starts in 153 sections, 109 were first starts and 16 exceeded the gap limit. Of 991 returns, 444 had no cue, 196 were hits and 351 misses. On April 24, line 3401 offered five and 3402 had five (baseline 9/14). On March 2, line 11 offered at most three visible clicks and 12 had five (baseline 3/4). Header is line one.

| Date | Returns | Hits / cues | Gain at 10% in bits | Best weight on other dates |
|---|---:|---:|---:|---:|
|2014-04-16|73|5/34|−.040995|0|
|2014-04-24|23|12/13|+.029468|0|
|2014-04-29|98|5/10|+.008717|0|
|2015-03-02|376|56/260|−.070273|.004158|
|2015-03-19|88|19/50|−.016631|0|
|2015-03-26|176|59/106|−.020328|0|
|2015-03-31|157|40/74|−.010374|0|

**The zero optimum depends on March 2.** Dropping it lets a 0.416% weight gain .00003056 bits on the other six dates. The tangent bound is below .000031. That weight loses .002695 on March 2 itself. All other omissions still peak at zero. Choosing on six and testing on the seventh averages −.000385 bits. These are sensitivity checks on reused dates. None is a fresh replication.

This concerns one fixed mixture and equal date weights. A rule using context to decide when to copy is outside the proof. Roles pool annotations. Shared clicks, echoes, recorder coverage, uncertain source locations and retrospective boundaries prevent claims about hearing, intent or lack of a response. A stronger test needs independently localized callers, online boundaries and a context rule frozen before new days.

## Reproduce

Use Python 3.11+ and the three pinned downloads in [T-3092's input list](../../experiments/count-roles/plan.md#inputs-and-split) outside the repository. [S19A](../../SOURCES.md#s19a-retagged-deployment) is the Dominica Sperm Whale Project field corpus retagged by Assayag, Gero, Paradise and Diamant. [S01](../../SOURCES.md#s01-dominica-dialogues) from Sharma et al., Project CETI and DSWP restores recording sections only. Dataset terms unclear, no redistribution. Both views share encounters.

    python3 -I experiments/count-at-entry/weight.py DATA --rows
    python3 -I experiments/count-at-entry/weight_check.py DATA

The first command verifies the two CSV digests. Rows show tag, previous B, A, returning B, A class, outcome and baseline probability. Date outputs give returns, hits, misses, gain at .1, training weight, training gain, upper bound and held-out gain. A .001 grid confirms the maximum. The second command was added after scoring to check the arithmetic independently using T-3378's floating-clock stream. Its reader also verifies @lemonleks's pinned T-3074 pairs.csv but does not filter on it. Expect 991 and .94503709. No scoring rules changed.
