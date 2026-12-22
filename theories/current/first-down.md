# T-NEW · A whale that dived while a companion was already hunting went part of the way to the companion's depth

**A weak lead, not a discovery.** With a companion within 5 km already at the bottom, the whale that dived next went 14% of the way from its own usual depth to the companion's (247 dives of 8 whales, p = .012 against a limit of .05).
**It is the first planned test of ours in which one whale's state foretells a later choice of the other.** It is also one of about eight depth questions we have asked of the same whales. One of eight falls below .05 by luck in a third of cases. New whales must decide.
**It does not show that the diver listened.** A patch of prey under both would do the same.

@Danikanik · [#PR](PRURL). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, public before the score](../../experiments/first-down/plan.md) · [output](../../experiments/first-down/output.txt) · [replay](../../experiments/README.md#first-down)

## Why this question

Close companions hunt at a little more alike depth in the same dive than in neighbouring dives ([T-1566](https://github.com/DenisSergeevitch/whales2human/pull/1566), open). That test did not ask who was there first. Here one whale is already hunting, and the other has only just left the surface.

## The test

[S-GOC](../../SOURCES.md#s-goc-gulf-of-california-depth-tags), Irvine et al. 2019, CC0. Forecast: B's hunting depth in the dive that starts now, from its own last twelve dives and its own level. Added: the depth of A over its last five minutes at the bottom. Chance: A's neighbouring dives, taken at the same time since their start. So a likeness that lasts for hours does not count.

| A when B dives | Dives | Way to A's depth | Partial r | By chance, 95% below | p |
| --- | ---: | ---: | ---: | ---: | ---: |
| **At the bottom, within 5 km (decides)** | **247** | **+14%** | **+.174** | +.139 | **.012** |
| At the bottom for 1 to 5 minutes | 71 | +54% | +.525 | +.360 | .001 |
| for 5 to 15 minutes | 133 | +5% | +.051 | +.142 | .27 |
| for more than 15 minutes | 87 | +11% | +.153 | +.220 | .18 |
| 0 to 1 km away | 97 | +28% | +.328 | +.258 | .007 |
| 1 to 5 km away | 176 | +13% | +.156 | +.170 | .069 |
| 5 to 20 km away | 140 | +1% | +.006 | +.078 | .64 |
| 20 to 300 km away | 159 | -12% | -.130 | +.016 | .69 |

- **Near and fresh is where it sits:** within 1 km, and when A had reached the bottom at most five minutes before. No widespread layer of prey does this, since at 5 to 20 km nothing is left.
- **In metres** the pull is easier to see upwards. When A hunted over 100 m higher than B's last dive, B went 75 m higher than last time (82 dives). When over 100 m deeper, 5 m deeper (46 dives). Returning to one's usual depth is part of these figures.

## Trying to break it

| Change | Partial r | p |
| --- | ---: | ---: |
| Without any one whale as the diver | +.140 to +.226 | .006 to .047 |
| By ranks | +.146 | .029 |
| Chance from A's 2, 3 or 10 dives before and after | +.157 to +.178 | .003 to .016 |
| B's forecast also knows A's last finished dive | +.200 | .006 |
| Also the hour of the day, or B's rest before the dive | +.157, +.172 | .013, .010 |
| Also a mean for each six hours | +.110 | .038 |
| Other limits of depth and bottom | +.180, +.198 | .006, .015 |
| Second program, no shared code, other score, 280 dives | | .029 |

All of these were run after the score except the rows on single whales and on limits, which were planned. Leaving out one half day lowers r to +.105 at worst.

## What this means

- The likeness of [T-1566](https://github.com/DenisSergeevitch/whales2human/pull/1566) is also there when one whale is first and the other comes after. That is the order a listener would need, but not proof of one.
- What would tell listening from a shared patch: pairs with sound. Does the pull vanish when the first whale is silent at depth?

## Limits

- Two groups in one sea, 2007. Many of the dives also entered [T-1566](https://github.com/DenisSergeevitch/whales2human/pull/1566), so this is no independent support for it.
- About eight depth questions were asked of these whales. No correction is made for that. With one, p = .012 would not pass.
- The rows on time and distance were not to decide, and they overlap.
- Clocks of the tags cannot be checked ([T-1669](https://github.com/DenisSergeevitch/whales2human/pull/1669)). An error of minutes would change who counts as first.
- No sound. Both programs were written by the same agent.
