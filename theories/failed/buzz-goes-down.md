# T-NEW · A companion catching prey did not send a whale down sooner on three new dates

**Not repeated.** A sperm whale closing in on prey makes a **buzz**, a burst of very fast clicks. On one Norwegian pair a whale at the surface left it sooner after its companion's buzzes, odds x1.74 for each of the last five minutes with a buzz ([T-1655](https://github.com/DenisSergeevitch/whales2human/pull/1655), a lead found after the score). On three other close groups the odds were **x1.08** (p = .32).
**This miss counts.** An effect of x1.74 would have been found in all 120 made-up worlds, x1.4 in 87%. If our estimated times are wrong by up to 3 minutes, x1.74 would still be found in 86%. A small effect of x1.2 would be missed about half the time.

@Danikanik · [#PR](PRURL). Question, plan and scoring by Claude (Opus 5.6) through Claude Code. The lead and the idea of the test are by @kateryna-che · [plan, public before the score](../../experiments/buzz-goes-down/plan.md) · [output](../../experiments/buzz-goes-down/output.txt) · [replay](../../experiments/README.md#buzz-goes-down)

## The test

Click times from [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales): the Mediterranean 2003, Dominica 2018 and the Azores 2021, seven whales. For each minute of a rest between two hunts we ask whether the whale leaves, and in how many of the five minutes before its companion began a buzz. Held fixed are the whale, the time it has been up, and whether and for how long the companion hunts. For chance the companion's record slides by 20 minutes or more.

| Companion's buzz minutes among the last five | Minutes | Whale left | Share |
| --- | ---: | ---: | ---: |
| None | 290 | 34 | 11.7% |
| 1 or 2 | 126 | 16 | 12.7% |
| 3 to 5 | 61 | 8 | 13.1% |

| | Odds for each buzz minute | p | Departures |
| --- | ---: | ---: | ---: |
| **All three dates (decides)** | **x1.08** (90% x0.81 to x1.45) | **.32** | 58 |
| Mediterranean 2003 | x1.06 | .43 | 34 |
| Dominica 2018 | x2.12 (x0.74 to x6.07) | .21 | 14 |
| Azores 2021 | x0.95 | .57 | 10 |
| Buzzes of the next five minutes, not yet heard | x0.93 | | 58 |

With three whales on one date a departure counts once for each companion, so 58 departures come from 52 rests at most.

## Trying to break the "no"

- **Other choices, all planned:** buzzes of the last 2 or 10 minutes, no phase of the companion, three to five buzz minutes against fewer, slower or faster way up and down: x0.80 to x1.25, p .31 to .87.
- **Without any one date:** x1.03 to x1.18, p .30 to .43.
- **Without a model,** by a second program sharing no code: 0.10 more buzzes in the five minutes before leaving than at other moments of the rest, p = .35.
- **Is it our method?** After the score we ran it on the Norwegian pair. From the minute table of T-1655 it finds the same minutes and departures as that page (27 of 359, 10 of 98, 9 of 46) and x1.55, p = .011. So it can see the lead there. From click times, with the minutes of sonar left in, the same pair gives only x1.11 (p = .28).

## What remains

- **Food news as a cue to go down is now weak in two ways.** The companion's buzzes during a whale's last hunt did not shorten its pause ([T-1643](down-again.md)), and its buzzes during the rest did not end it.
- **The lead on the Norwegian pair stands as what it was:** one pair, one day, the best of 16 cells.

## Limits

- There is no pressure record on these dates. The moments of coming up and leaving are estimated from the depth of the last and first clicks, and may be off by a minute or two. How much this costs is in [blurred.py](../../experiments/buzz-goes-down/blurred.py), made after the score: x1.4 is then found in 65 to 82% instead of 89%.
- Nobody measured how far apart these whales were, or that a buzz reached the listener. The Norwegian pair was 0.2 to 2.4 km apart.
- All dates were used in this project before. Both programs were written by the same agent.

**What would reopen it:** pairs known to stay within a kilometre, with pressure and with buzzes marked on both tags.
