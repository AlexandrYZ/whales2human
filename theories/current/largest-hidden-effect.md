# T-2642 · How large an effect of one whale's call on another's next move can still be hiding?

**It depends on the act.** Many tests here ended with "not shown". We asked what size of effect the open recordings still allow after a coda, a short group of clicks used as a call.

| What another whale does after a coda | As often as in like moments without a call | It may still be up to | Planned verdict |
| --- | ---: | ---: | --- |
| **Goes down** from the surface, within 2 min | 0.09 times (1 dive, 6 expected) | 0.7 times | a doubling is excluded, **but see below** |
| **Turns sharply**, within 30 s | 1.2 to 2.5 times | 3.5 times | five times is excluded, a doubling is not |
| **Swims harder**, within 30 s | 1.6 to 3.6 times | 5.3 times | the recordings cannot tell |
| **Comes up** from depth, within 2 min | no estimate | no limit | the recordings cannot tell |

**What to believe now.**
1. Off Dominica a whale at the surface hardly ever begins a dive in the two minutes after another whale's coda (once in 135 minutes), so a coda is not a common signal to dive now.
2. That holds for whales that are themselves in the conversation. For a listener that had been silent, and for coming up from depth, these recordings are too few to exclude even a strong answer.
3. Whales turn and work harder around codas, but as much before a coda as after it, so this looks like a lively mood and not like an answer.

**Exploratory.** All recordings were used before. No progress check moves.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2642](https://github.com/DenisSergeevitch/whales2human/pull/2642) · 24 December 2026 · [plan, public before the score](../../experiments/largest-hidden-effect/plan.md) · [output](../../experiments/largest-hidden-effect/output.txt) · [later checks](../../experiments/largest-hidden-effect/after.txt) · follows [T-970](../../experiments/listener-power.md), [T-1816](../failed/heard-codas-next-move.md), [T-1667](listener-map.md)

## How we measured

21 sperm whales with tags off Dominica, 14 dates in 2014 to 2016, 2,319 codas that the table gives to a whale other than the wearer. For most of them we do not know which whale called, only that it was not the listener.

For each act we count how often it starts in the time after a coda, and in **like moments** of the same whale on the same day: same depth, same direction of swimming, about as long since the last dive. We do this twice: with like moments of the whole day, and only with those near other codas, because a talking group may be in a special mood. **The limit is the larger of the two upper ends.** A sharp turn or hard swimming is one of the top 5% of that whale's own moments.

**The limits were tried first** on codas moved to false times, with answers planted. The larger limit lay below the truth in at most 5% of tries, also when codas near the surface were missing or when a mood made acts rarer.

**Why 2 and 5 times.** Elephant families leave after the sound of angry bees about 3.5 times as often as after noise ([King et al. 2007](https://doi.org/10.1016/j.cub.2007.07.038)), 9 times if counted as a rate. Meerkats leave a patch 1.5 times as often after move calls ([T-2406](meerkat-control.md)). So 5 stands for an alarm that nearly all obey, 2 for an ordinary answer.

## Result

| Act | Seen after a coda / expected, *day* | Ratio, *day* (95%) | Seen / expected, *near codas* | Ratio, *near codas* (95%) | The same time **before** a coda, *day* |
| --- | ---: | ---: | ---: | ---: | ---: |
| Goes down | 1 / 6.0 | 0.09 (0 to 0.72) | 1 / 6.1 | 0.08 (0 to 0.61) | 9.1 (5.4 to 15.3) |
| Turns sharply | 150 / 88.6 | 2.48 (1.79 to 3.45) | 130 / 118.4 | 1.24 (0.86 to 1.78) | 3.7 (2.4 to 5.7) |
| Swims harder | 135 / 63.6 | 3.58 (2.42 to 5.30) | 119 / 97.9 | 1.56 (1.07 to 2.29) | 4.1 (2.7 to 6.4) |
| Comes up | 2 / 1.9 | no upper end | 0 / 0 | none | 1.6 (0.07 to 115) |

"Expected" is what the same acts would give if codas made no difference. It counts the acts after codas too, so it is not the usual rate. In plain numbers, per 100 windows after a coda and in like moments of the day:

| Act | After a coda | Without one |
| --- | ---: | ---: |
| Goes down, 120 s | 1.5 | 9.8 |
| Turns sharply, 30 s | 44 | 37 |
| Swims harder, 30 s | 38 | 15 |

## "Swims harder" passed as a rise. We withdraw it

By the letter of the plan a rise is shown: both lower ends are above 1. **It does not mean an answer.**

- **It is as strong before the coda** as after it: 4.1 against 3.6 times over the day, 1.8 against 1.6 near codas. For turns it is 3.7 against 2.5 and 2.1 against 1.2.
- **Our rule cannot tell the two apart.** Made-up whales that never answer, but work harder for 30 to 60 s on both sides of a coda, pass it in 82 to 100% of tries. We had only tried moods of 10 minutes before the score.
- **At the first coda after two silent minutes nothing rises** (chosen after the score, 57 codas, 11 dates):

| First coda of another whale, 30 s | Acts after | Acts before | After / before (95%) |
| --- | ---: | ---: | ---: |
| Swims harder | 14 | 16 | 0.88 (0.55 to 1.39) |
| Turns sharply | 16 | 25 | 0.65 (0.27 to 1.55) |

On false times this interval holds the truth in 94 to 99% of tries. It speaks against a doubling just after the first coda, but we chose it after seeing the result.

## "Goes down": why the low number is not a reaction either

- **Whales in a conversation stay up, whoever calls.** Most of these moments come while the listener itself is calling. After its own coda, with no other whale calling, it also did not go down (0 seen, 0.9 expected).
- **For a silent listener we cannot tell.** If it had not called for two minutes, 0 dives were seen and 0.9 expected in 37 minutes. The limit is then **4.7 times** the like moments of the day. If we also ask that it does not call in the next two minutes, it is 9.6.
- **The limit compares with like moments, not with the same conversation without that coda.** A coda that raised diving from almost never to rarely would not be noticed.
- **Codas often begin just after a whale leaves.** That is the 9.1 before a coda. It is partly made by the table, which lists few codas while the wearer is at the surface, and was [known](hush-then-call.md).

## We tried to break it

All chosen after the score, [output](../../experiments/largest-hidden-effect/after.txt).

| Change | Goes down, upper end | Turns, upper end | Swims harder, upper end |
| --- | ---: | ---: | ---: |
| As planned | 0.72 | 3.45 | 5.30 |
| Codas that only the companion's own tag lists are added | 0.90 | 3.19 | 4.24 |
| Dates up to three days apart count as one | 0.72 | 3.62 | 5.02 |
| No coda of the listener's own in the window before or after | **24.8** | 3.46 | 5.30 |

- **Without any one date** "goes down" stays between 0.72 and 1.03 (*day*).
- **Caller known.** Where the caller wears a tag too, 223 codas on 4 dates with an expected act: turns 1.4 (0.8 to 2.3), swims harder 2.3 (1.2 to 4.1). Of these, codas whose caller did not do the same act itself: 0.9 (0.4 to 2.0) and 1.9 (0.8 to 4.1). Too few for going down (0.7 expected).
- **Longer and shorter times.** Going down within 5 minutes 0.19 (0.05 to 0.56). Turns within 10 s 2.5, swims harder 3.5.

## Not covered

- **Stops hunting.** Codas are hardly listed while a whale hunts. Off Hawaii, pauses in clicking after a coda were seen in 71 of 451 cases against 74.9 expected ([#2256](https://github.com/DenisSergeevitch/whales2human/pull/2256), open).
- **Closes in.** No open recording gives the distance from a caller to a tagged listener second by second.
- **Whales deeper than 400 m.** No coda is listed there ([T-1653](../../experiments/listing-share/README.md)), and that is where coming up begins. More tags of this kind help slowly: about 112 dates before the limit falls below 5 in most tries. Codas have to be marked during the deep part of dives.

## What new tags must bring

- **For going down:** listeners that had been silent. 14 dates gave 0.9 expected dives. By plain arithmetic about 45 such dates would bring the limit below 5, and about 90 near 2.4.
- **For turning and effort:** first codas after a silence, with the caller known. More dates of long conversations only measure the mood better.

## Limits

- **The average listed coda.** A strong answer to a rare kind of coda, or by few whales, is diluted. Ten times as often after one coda in ten looks like twice.
- Whales of a few families on one coast. Nothing about males off other coasts.
- One date, 2 March 2015, holds 36% of the expected dives.
- 157 codas on 133b were left out because the table does not mark the wearer's own, and one tag (114a) lists no coda of another whale.
- The program's lines "usual: … in 100 windows" in the output include the acts after codas and are wrong as a usual rate. The table above replaces them.
- Nothing here shows a cause.

## Checks

A [second program](../../experiments/largest-hidden-effect/check.py) by the same agent, written from the plan with its own reader, gives the same seconds, acts, expected numbers and ratios ([output](../../experiments/largest-hidden-effect/check.txt)). It does not repeat the intervals. No person has checked this.

## Replay

Python 3.11 or later with NumPy and SciPy. `D` holds the S19A table and the 22 `prh` files of [S06](../../SOURCES.md#s06-depth-and-posture), outside the checkout. Hashes are in the [plan](../../experiments/largest-hidden-effect/plan.md#data). `score` and `check.py` take seconds, `after.py` one to two minutes, `made-up` about 20.

```sh
python3 -I experiments/largest-hidden-effect/limit.py structure "$D/S19A.csv" "$D/S06"
python3 -I experiments/largest-hidden-effect/limit.py made-up "$D/S19A.csv" "$D/S06" 200
python3 -I experiments/largest-hidden-effect/limit.py more "$D/S19A.csv" "$D/S06" 100
python3 -I experiments/largest-hidden-effect/limit.py score "$D/S19A.csv" "$D/S06"
python3 -I experiments/largest-hidden-effect/check.py "$D/S19A.csv" "$D/S06"
python3 -I experiments/largest-hidden-effect/after.py "$D/S19A.csv" "$D/S06" 100
```

Data: codas by Assayag, Gero, Paradise and Diamant ([S19A](../../SOURCES.md#s19a-retagged-deployment)), movement by Jacobs, Gero, Malinka, Tønnesen, Beedholm, DeRuiter and Madsen ([S06](../../SOURCES.md#s06-depth-and-posture), CC BY 4.0), both from the Dominica Sperm Whale Project.
