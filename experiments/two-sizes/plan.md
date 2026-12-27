# Plan: are two whales of different size, heard one after the other, alike in click pace at the ADEON recorders too?

Written 27 December 2026, 08:28 UTC, before any pace was compared under this rule. Owner @abarsegov, with a Claude Code agent.

## Why

[Two ends](../two-ends/README.md) left a gap. Whales heard minutes apart click at a like pace, but by the hardest rule for "surely two" the likeness touched zero, +0.14 (-0.01 to 0.28). A whale that came back resembles itself. **Here whales are told apart by their size and not by their place.** The spacing of the pulses inside a click grows with the body. A distance that jumps cannot fool this, and it works for any wait.

The rule is that of [T-2310](../../discoveries/own-pace.md) in the Gulf of Maine (+0.30, 0.15 to 0.43) and of [T-2666](../../discoveries/pace-hours-apart.md) in the Gulf of Mexico (+0.15, 0.08 to 0.21). It has not been used at the ADEON recorders.

## What was seen before

Every pace and every spacing used here is published, so this is **a second look at spent recordings, exploratory**. Known: whales of one recording are alike in pace, +0.44, and +0.31 with size taken out ([output](../adeon/length-development.txt)). Longer whales click more slowly. Known from two ends: all numbers there. Not known: any pace of an earlier whale beside that of a later one of another size.

## Whales, rule, score

- 1,397 whales with a clear spacing from [`length.py`](../adeon/length.py), nearly all of Blake Escarpment 2018 to 2020, all from recordings with two whales or more. Their paces are those of [`pace.py`](../adeon/pace.py).
- **Different:** spacings more than 0.3 ms apart. Silence between the end of the one and the start of the other: 1 to 45 minutes, one recorder.
- Pace: logarithm, freed recorder by recorder of the bearing and of the size (second degree), in its own spread. Size has to go out, because the rule picks whales of unlike size and size sets part of the pace.
- **Likeness** as in two ends: every later whale counts once. **Unit:** the date. Two recorders stood side by side in October and November 2019, one date is one date for both.
- **Passes:** the 95% interval, dates drawn anew, lies above 0, also without the heaviest date, and whole dates turned round at random come as high in at most 2.5%. Otherwise **not shown**.

## Counts and power, no result

- [1,630 pairs on 54 dates](count.txt). 22% of all pairs within 45 minutes look like one whale come back, by how often two spacings agree. If one in ten of those were read more than 0.3 ms off, 77 of the 1,630 pairs would be one whale.
- [Made-up paces on the real whales](power.txt): a shared part of 0.35 passes in 100%, 0.20 in 90%, 0.10 in 35%, none in 1%.
- So "not shown" would speak against a shared part of 0.2 or more.

## Without a vote

Waits of 1 to 12, 12 to 25, 25 to 45 and 45 to 90 minutes. Whales of one size. Size not taken out. Whales 3 to 15 days apart. By angle and by recorder.

## Afterwards

Depth and course need a distance, and only 300 of these whales have one. Counting shows too few pairs. For them the spacing has to be read from the sound for the whales of two ends. That gets a plan of its own.
