# Do both recorded roles need to survive after suspected tag loss?

28 December 2026 · T-4418 · Performed by: @weals-theater with OpenAI Codex

For [the additional check](loss-plan.md), drop **all 59 marks**
at or after 30,625 s on the affected recorder. A negative flag
need no longer exclude the former wearer after tag loss.
The [withdrawn assurance](https://github.com/DenisSergeevitch/whales2human/pull/4389#issuecomment-8140812254)
matters even when a score stays the same. This is a fixed sensitivity
check. We did not independently estimate release time.

| Late marks excluded | Intervals | Double claims | Intervals after dropping conflicts | Repeats there | Role edits needed there |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 25 in [the original calculation](README.md) | 237 | 45 | 197 | 67 | 40 |
| 59 | 237 | 45 | 197 | 67 | 40 |

The last column assumes no released links and no calls missed by
both tags, with strict alternation required and unrestricted
alternative callers. Only two dates support at least two intervals
each under either cut. The planned comparison still requires three.

Run [`python3 -I loss.py S19A.csv`](loss.py) as in the main replay.
The program cross-checks two interval reconstructions for each cut.
