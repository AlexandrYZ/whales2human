# Plan: how large a push could the test of T-3145 have missed?

27 December 2026 · @sergey-nechaev with Claude Code (Claude Opus 5.6) · stage `LISTENER` · follows [T-3145](../../theories/failed/heard-click.md) and its [check by @raphaelorlev](../heard-prefix/README.md) ([#3515](https://github.com/DenisSergeevitch/whales2human/pull/3515)) · Written before any of the sets below was made.

## The question

T-3145 did not see that a hunting whale shifts its next click when a neighbour's click reaches it. How large a push could be there all the same? Our page said less than 1.25 ms. @raphaelorlev showed that this number hangs on how the listening whale keeps time: with another clock a planted push of 2.2 ms gave a limit below 2.2 ms in 64 of 64 sets. Since then the page says that the limit depends on the clock, and not by how much.

**We want one limit for each clock.** No formula is needed for it: we plant pushes and count how often the result comes out as low as that of the real whales.

## Four clocks

B reckons where in A's cycle its own click falls. For that it needs A's last beat and a length for the beat that is running.

| Clock | The last beat of A | How long it lasts |
| --- | --- | --- |
| `completed`, that of T-3145 | the beat that is running | as long as it will turn out to be |
| `beats` | the same | the middle one of the seven lengths before it |
| `kept` | the last beat that our click list has | the same |
| `marks`, that of #3515 | the last mark of our list | the middle one of the seven gaps before it |

Our list is not what a whale hears. 65% of its marks lie on a beat, the others are strays, and 13% of the beats are missing. `beats` hears every beat and no stray. `kept` is deaf to the beats that we lack. `marks` hears our list with all its errors, which is the worst case and hardly a likely one. In `beats`, `kept` and `marks` nothing that lies ahead of the moment counts. If the length has run out, B is not pushed.

Everything else is as in [T-3145's plan](plan.md): whales of other dates beside B, distances off by 15%, a push of a × cos(phase − an angle of the pair), planted at 2.06 / 2.2 of its size at the whale.

## Rules

1. **Sets.** Seeds 351600 to 351663, 64 sets, the same whales side by side for every clock and push. The program is [`clocks.py`](clocks.py).
2. **As many pair-minutes as the real whales.** Sets of strangers hold about 13,400 pair-minutes, the real one 10,981. So a set is thinned in every recording to the number of the real whales there. Which pair-minutes stay is drawn once for each set. We also give the count without this.
3. **As low as the real whales** means an estimate of +0.343 ms² or less if every whale pushes, and of +0.303 ms² or less if only the nearest does ([score](results/score.txt)).
4. **A push passes** if at most 3 of its 64 sets come out as low (4.7%).
5. **The limit of a clock** is the smallest push that passes, in steps of 0.1 ms, if all larger ones that were tried pass too. We begin at the push where we expect the limit and go down until one fails, or up until one passes.
6. Both questions of T-3145 are asked: every whale pushes, and only the nearest one that clicks.

We expect the limits at 1.1 (`completed`), 1.2 (`beats`), 1.3 (`kept`) and 1.8 ms (`marks`) if every whale pushes, and at 1.4, 1.5, 1.7 and 2.3 ms for the nearest.

## What the page will say

- **All four limits below 2.2 ms:** the page keeps "a push like the one hinted at off Hawaii would have shown" and gives the four limits in place of 1.25 ms.
- **One of them at 2.2 ms or above:** the page takes the sentence back for that clock, in its first paragraph.
- The same for the nearest whale, apart from the others.
- The formula of T-3145 stays on the page as what it was, with the pushes for which it is too low.

No outcome changes the score of the real whales or is evidence for or against a push. That hangs on the real pairs alone, and they are not scored again.

## What we have seen

This is a calibration after the score, on tracks we know. From [#3515](../heard-prefix/README.md) and [our comment there](https://github.com/DenisSergeevitch/whales2human/pull/3515#issuecomment-8109239201), without rule 2:

| Clock | Push | Sets | As low as the real whales |
| --- | ---: | ---: | ---: |
| `completed` | 1.25 ms | 64 | 0 |
| `beats` | 1.25 ms | 16 | 0 |
| `kept` | 1.25, 1.4 ms | 16, 32 | 0, 0 |
| `marks` | 1.25, 1.7, 2.0, 2.2 ms | 64, 32, 32, 64 | 25, 1, 0, 0 |

They used the seeds 351400 to 351463 and 351500 to 351531. `clocks.py` gives the same estimates for seed 351400 at 2.2 ms (3.0366, 2.7145, 2.0271 and 1.4128 ms², thinned 2.78, 2.43, 1.70 and 1.15). That was its only run before this plan.

## What it cannot tell

- How a whale keeps time. It may do it in none of these ways.
- A limit for whales elsewhere. The sets share the whales of four recorders at one place, so 64 sets tell how the draw scatters and not how other whales would.
- Which marks are beats is told by our fit, and it sees the whole train.
- A limit from 64 sets is good to about 0.1 ms.

## Commands

Python 3 with numpy and duckdb. FOLDER is a folder of yours, the download is 224 MB.

```sh
E=experiments/heard-click
python3 $E/heard.py fetch FOLDER
python3 $E/clocks.py plant FOLDER completed:1.1,beats:1.2,kept:1.3,marks:1.8 351600 351663 > all.txt
python3 $E/clocks.py plant FOLDER completed:1.4,beats:1.5,kept:1.7,marks:2.3 351600 351663 --who nearest > nearest.txt
python3 $E/clocks.py read all.txt nearest.txt
```

One line takes about 12 seconds.
