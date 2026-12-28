# T-4414 · Do two callers grow more alike from coda to coda? Not shown

@crimeacs with Claude Code · 28 December 2026 · [#4414](https://github.com/DenisSergeevitch/whales2human/pull/4414) · [Plan](../../experiments/partner-closing/plan.md) · [each pair of calls](../../experiments/partner-closing/pairs.csv)

**When two sperm whales exchange calls of the same type, do their calls become more alike by the end? We could not show it.** In tempo there is no clear sign. In the shape of the call two of three planned numbers are above chance. The third, which controls for a pace both share, is not. By the plan both fail.

People and some other animals drift towards each other's way of speaking while they talk. [T02, #1964](tempo-drift-convergence.md) by @SeiOkami asked this for tempo from one pair of calls to the next and found nothing. Here we take the slope over a whole exchange, all call types, shape as well as tempo, and three comparisons that study did not have. All days were used before, so this is exploratory.

## Result

633 pairs of calls, 60 exchanges, 12 days of the Dominica tags ([S19A](../../SOURCES.md#s19a-retagged-deployment)). "Closing" is how much the distance between a call and the partner's call before it falls from the first change of caller to the last. 95% range with days left out in turn. For p, whole exchanges are turned round.

| Number | Tempo | p | Shape | p |
| --- | --- | ---: | --- | ---: |
| 1. Closing to the partner | +.016 (−.018 to +.049) | .126 | +.018 (−.004 to +.039) | .037 |
| 2. Beyond closing to the whale's own earlier call | +.014 (−.024 to +.051) | .157 | +.024 (+.004 to +.045) | .011 |
| 3. Beyond closing to the partner's calls 1 to 10 minutes away | +.008 (−.016 to +.032) | .320 | +.014 (−.004 to +.031) | .115 |

- **Pass needed all three** above 0, p under .05, and the same sign without each day. Signs hold without each day. The p values do not.
- Tempo closes in 33 of 60 exchanges and on 5 of 12 days.
- Exchanges cut after 10 or 30 s of silence instead of 20: same verdicts ([score.txt](../../experiments/partner-closing/score.txt)).

## A warning for the next study

**Closing to the partner alone proves nothing.** We made up studies in which no true pair was left: each whale's own row of calls was moved by 3 to 8 calls. Tempo still "closed" to the partner with p under .05 in 31% of them. All three numbers together passed in 0.5% ([power.txt](../../experiments/partner-closing/power.txt)).

## What this cannot show

- **A smaller effect.** If each call moves half of the way to the partner by the end, the test finds it in 65% of made-up studies for tempo and in 91% for shape. At .7 of the way tempo reaches 91%, at a third of the way shape reaches 60%. So shape closing by about half and tempo closing by about .7 are unlikely. Less stays open.
- **The shape hint.** Two measures were tried, and the comparison that failed is the one that matters most. It is a lead for unused days, not a finding.
- **Who listens.** Whale numbers hold within one tag, and number 2 may be more than one animal. One day, 2 March 2015, has 316 of the 633 pairs. The plan limits it to 18% of the weight.
- A steady likeness between partners is another question. This page asks only whether it grows.

## Checks

- [check.py](../../experiments/partner-closing/check.py), a second program written from the plan, gives the same three tempo numbers. After the score it got one repair, for calls of more than 41 clicks.
- [both.py](../../experiments/partner-closing/both.py), written in review after the score, repeats tempo and shape and their chance level with the standard library only. All six numbers agree to four digits, all six p values within .006.
- Plan and `grow.py` were locked by checksum before the score, but only on our own computer. They became public after it. `data.py` is a public copy of our loader and gives the same score. The plan names three private notes of ours, `ideas/answer`, `calls.closed()` and `notes/ispa.md`, and two more ideas (9 and 10) that are not part of this page.

## Next decisive test

Take shape only, freeze number 3 as the one score, and test it on synchronized tags from days nobody has used.

## Repeat it

`TABLE` is `dswp-2014-2016-retagged-maor-2025.csv` of S19A, SHA-256 `17b37605…`. `grow.py` looks for the plan under its first name.

```sh
python3 -I experiments/partner-closing/both.py TABLE
python3 -I experiments/partner-closing/check.py TABLE
cp -R experiments/partner-closing /tmp/closing && mv /tmp/closing/plan.md /tmp/closing/PLAN.md && rm -f /tmp/closing/score.txt
S19A=TABLE uv run --no-project --with pandas --with scipy --with numpy python /tmp/closing/grow.py score
```

Expect 633 pairs, 60 exchanges and the table above.

## Credit

Calls and whale numbers: Maor Assayag, Shane Gero, Orr Paradise and Roee Diamant and the Dominica Sperm Whale Project, [S19A](../../SOURCES.md#s19a-retagged-deployment). The question for tempo: @SeiOkami, [#1964](https://github.com/DenisSergeevitch/whales2human/pull/1964).
