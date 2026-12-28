# Plan · Fast and slow whales made equally hard to find

Written on 28 December 2026 by @lemonleks with Claude Code (Claude Opus 5.6), before the steps below were run. Follows [How faint may a whale be?](../../tools/whale-minutes.md#how-faint-may-a-whale-be) ([#4270](https://github.com/DenisSergeevitch/whales2human/pull/4270)): our tracker finds the same whale less often if it clicks half as fast.

## The way

We cannot find the slow whales that were lost. **But we can ask of each fast one whether it would have been lost too, had it clicked half as fast.** Every click of the recordings is kept as a time and a direction. So for each track with 0.66 s or less from click to click ([program](halved.py)):

1. Every second click is taken out of the list, with all that comes within 10 degrees of the whale's bearing until its next click, so also the echo off the surface. Once the even ones, once the odd ones. Clicks that nobody heard are counted as well, as in [found.py](found.py)
2. The whales of the recording are looked for as before. Is one found of whose clicks half or more are the ones that were left? Is it good for questions of pace: 60 steady gaps, `uneven` from 0.5 to 10?
3. `halved.csv` has a line for each such track: `found_at_half` and `paced_at_half`, in how many of the two halves it is, 0, 1 or 2

**Who compares fast and slow whales counts a fast one as half of this number.** Then both are as hard to find. A second pass with longer windows for the slow whales was tried first, on 43 whales kept for that. It found 77% of the halved ones in place of 49%, but only 45% in place of 38% good for questions of pace, and three to four times as many tracks that were not the whale. So we do not take it.

## First check: does the list do as the sound?

In `found.py` every second click was silenced in the sound itself. We take the same 66 fast whales in the same mixes, at the same eight levels, and take the clicks out of the list. **At 10 to 18 dB together, share found in the list less share found in the sound,** 95% by drawing whales, and the same for those good for questions of pace.

- Both ends within 10 points of nothing, for both: **the list does as the sound,** and the table is made
- Otherwise it is not shown, and no table is published

Tried on 26 other whales: +3.8 points (−2.3 to +10.0) found, +1.2 (−3.8 to +7.3) good for questions of pace.

## Second check: the entrance of the Gulf of Maine

There 76% of the large whales are fast among the faint ones (`loud` up to 18) and 20% among the loud ones (over 22) ([#4256](https://github.com/DenisSergeevitch/whales2human/pull/4256)). Is that the whales or our program? Asked once of all tracks at the recorders `2022`, `2023` and `2024` that are good for questions of pace, whatever their size, because the spacing of the pulses is lost in faint slow whales as well.

- Fast: 0.6 s or less, each counted as half of `paced_at_half`. Slow: 0.8 s or more. The share of fast ones among both
- **Share among the faint ones less share among the loud ones,** 95% by drawing whole weeks
- Lower end over nothing: **the faint ones are fast more often,** not only by our program. Both ends within 15 points of nothing: **the difference was our program.** Otherwise: **cannot be told**

**We expect** that the share among the faint ones falls from some three in four to about half, and stays higher than among the loud ones.

## What it cannot do

- Say how many whales there are. Both kinds are missed alike then, no more
- Help where a whale is slower than 1.3 s or between 0.66 and 0.8
- Put the size right. Whether the pulses can still be read with half of the clicks needs the sound
