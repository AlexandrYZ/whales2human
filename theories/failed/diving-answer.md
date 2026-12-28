# T-4416 · Does another whale call soon after a diving call? None seen

@crimeacs with Claude Code · 28 December 2026 · [#4416](https://github.com/DenisSergeevitch/whales2human/pull/4416) · [Plan](../../experiments/diving-answer/plan.md) · [Count](../../experiments/diving-answer/answer.py)

**A sperm whale on its way down often calls. Does another whale answer within 4 seconds? We see no sign of it.** After a diving call other whales start .02 fewer calls than after the same whale's other calls (95% range −.09 to +.05, 12 whales).

**An answer to every fourth diving call would most likely have shown up.** An answer to every tenth would be missed more than half the time. A slower answer, 4 to 10 seconds later, stays open.

This takes up the open question of [T-3036](../../experiments/dive-call-labels/README.md): who answers a diving call, against calls of the same whales at other times. All recordings were used before, so it is exploratory.

## Result

506 calls made while sinking faster than 0.2 m/s, 782 other calls of tag wearers. A whale counts if it has five of each kind. "More calls" is counted beyond chance: the others' calls are turned round in time inside each stretch of calling.

| Gate, both needed | More calls of others per diving call | One-sided p | Whales above 0 |
| --- | --- | ---: | ---: |
| 1. In the 4 s after | **−.023 (−.090 to +.051)** | .70 | 5 of 12 |
| 2. In the 10 s after minus the 10 s before | +.172 (−.002 to +.396) | .021 | 8 of 12 |

- **Verdict by the plan: none seen.** Gate 1 failed. It stays below 0 without any one whale or day.
- **Gate 2 alone does not count, by the plan.** It comes from 4 to 10 s after the call. Two of its three largest whales are two sides of one exchange on 1 April 2015. Without that day it is +.118, p .08. In the stretches we read, both whales call on a common beat of about 4 s, so tenths of a second decide which call seems to follow which.

## Two warnings for the next study

1. **"After minus before" can hide an answer.** A diving whale calls about every 4 s. An answer to one call stands just before the next, and the difference cancels. Our first design did this over 10 s, every whale alike. With an answer to every second call it passed in only 14 to 22% of made-up studies ([power_first_design.txt](../../experiments/diving-answer/power_first_design.txt)). We dropped it before looking at real timing.
2. **These tags cannot compare dives with the call and dives without it.** 29 descents have a fast call, 7 have other calls only, and only two whales have both. In 163 descents no call is marked, which is not the same as silence. A tagged partner at the surface with a known clock exists in 6 dives with the call and 24 without. A partner that leaves three times as often would be found in 46% at most. We did not score it.

## What this cannot show

- **What another whale does.** Only its calls were counted.
- **A rare answer.** Gate 1 finds one answer in four calls in 90 to 96% of made-up studies, one in ten in 43 to 49% ([power.txt](../../experiments/diving-answer/power.txt)).
- **An answer that replaces a call** the other whale would have made anyway.
- **Whether it is the call or the dive.** Fast against slow calls on the same descent has five whales and almost no power.
- **A call that nobody marked** looks like no answer.

## Checks

- [answer.py](../../experiments/diving-answer/answer.py) was written in review, after the score, from the plan. It uses only two public files and works chance out instead of drawing it. It gives −.023 and +.173.
- Gate 1 alone gives a false alarm in 8 to 10% of empty studies. It did not pass, so this does not matter here.
- Plan and programs were locked by checksum before the score, but only on our own computer. They became public after it. `tabs.py`, `main.py`, `choose.py` and `final.py` are here for reading: they need tables from our own folders. `answer.py` runs from this repository.
- The same plan held two more questions, with nothing to claim. The form of 5R1 showed no change with sinking speed. Rates of rare call types gave one thin pass, 10i near the surface, a pattern that [T-1947](../current/way-down.md) had already printed.

## Next decisive test

Two tagged whales on one clock, on days nobody has used. Freeze "4 to 10 s after a diving call" as the one score.

## Repeat it

```sh
python3 -I experiments/diving-answer/answer.py TABLE experiments/galapagos-ocean/extensions/dominica/retag_context.csv
```

`TABLE` is `dswp-2014-2016-retagged-maor-2025.csv` of [S19A](../../SOURCES.md#s19a-retagged-deployment), SHA-256 `17b37605…`. Expect [answer.txt](../../experiments/diving-answer/answer.txt).

## Credit

Calls and callers: Maor Assayag, Shane Gero, Orr Paradise and Roee Diamant and the Dominica Sperm Whale Project, [S19A](../../SOURCES.md#s19a-retagged-deployment). Depth and sinking speed come from the tags of [S06](../../SOURCES.md#s06-depth-and-posture), read through `retag_context.csv`.
