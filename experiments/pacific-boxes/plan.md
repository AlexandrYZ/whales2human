# Plan, first half: do whales heard together swim the same way in the north-east Pacific too?

Written 27 December 2026, 07:56 UTC. **No recording, no list of files and no count of whales of these places has been seen.** Owner @abarsegov, with a Claude Code agent. The second half (dates, counts, clocks) is added once, after the counts and before any drift is looked at.

## Question

Sperm whales heard at the same time drift round our Atlantic landers as if they swam one way ([Cape Hatteras](../../discoveries/shared-course-hatteras.md), Blake Escarpment, Gulf of Maine). All those landers have no compass, stand in one ocean and mostly on one slope. The [box arrays](README.md) off Canada stand in another ocean, are tied to a cable, and their heading is written down.

## Unit, whales and score

- As in [`far.py`](../adeon/far.py), with its constants: bearings only, windows of 60 s every 30 s, whales at least 12 degrees apart and heard together for at least 120 s. No surface echo is needed.
- **Score:** sum(cos * z1 * z2) / sum(|cos * z1 * z2|), z a drift divided by its error, cut at 3. From -1 to +1.
- **Unit:** a run of dates, days in a row (UTC) with pairs at one place.
- **Judged by turning whales:** the drift of every whale is turned round or not at random, 10,000 times, who was heard with whom stays. A whale keeps its turn through all its recordings: whales of one place up to 2 hours and 30 degrees apart count as the same, nearest first (`chains` in [`runs_needed.py`](runs_needed.py)). Where nothing is shared this passes in 2 to 4%, and the interval from drawing runs again, which our earlier pages used, in 4 to 9% if there are fewer than 20 runs ([output](runs-needed.txt)). It finds a common way about as often. The interval is shown, without a vote, and so is the turning of whole runs.

## Split

- **Development:** the Barkley node up to 31 December 2022. Everything may be tuned there.
- **Test, scored once:** the Barkley node from 1 January 2023, and all of Clayoquot Slope, Cascadia Basin and Endeavour, together.

## Verdict

- **Held:** turned whales reach the score in less than 2.5%, on at least 16 runs of dates.
- **Failed:** at least 16 runs, and not reached. If the score is also below what 97.5% of as many runs from our Atlantic seasons give, a common way as strong as there is ruled out.
- **Undecided:** fewer than 16 runs. A common way as strong as in the Atlantic (+0.44) would then be missed in more than one case in six. With fewer than 8 runs nothing is scored.

## Rivals, each with its check

1. **The recorder turns.** Then whales on one side look alike and whales on opposite sides unlike, by as much. The score of pairs less than 90 degrees apart and of those more than 90 apart is given for each, and their sum. A common way makes both positive. The bearing of anything that stands still and sounds (instruments on the cable) is followed through the hours in question. If it moves as fast as half the middle drift of the whales, the test does not count.
2. **The current carries them.** If a current meter stands within 5 km: the way that the pairs have in common, by the written heading, against the current of the same hour at the depth nearest to the whales. The current is the likelier cause if the two are within 45 degrees in most runs, weighted as in the score, and the drift that this current would give is at least half of the one heard.
3. **One whale counted as two, or echoes.** Pairs whose clicks match at one steady delay are left out before the score.
4. **Wrong clocks between the hydrophones** bend all bearings. Found from the clicks as in `box.py`, hour by hour. Hours in which they cannot be told to 5 microseconds are left out.
5. **Machines.** Trains with an interval that varies by less than 1% over a minute are left out.

## What it cannot say

That whales react to each other. A common way can come from the place, the hour, the food or the group. It says nothing on a single click.

## Before the second half

Files and gaps, among them those cut out for the navy. Clocks. The written heading and how it was read. Current meters. Then the number of runs with two whales or more, by a program that prints no drift.

# Second question, first half: are surely different whales alike minutes later here too?

Written 27 December 2026, 08:20 UTC. **Still no recording, no list of files and no count of whales of these places has been seen.** The first question above is about whales heard at once and stays as it is.

## Question

Off the southeastern United States whales that are surely two, heard 1 to 45 minutes apart, are alike in course (+0.49), depth (+0.32) and click pace (+0.21) ([two ends](https://github.com/abarsegov/whales2human/blob/2045a62d48f/experiments/two-ends/README.md)). That was a second look at recordings scored before, nearly all from one place. **Here nobody has looked, so this can confirm it or not.**

## Rule and score, all as there

- Tracks as in [`scan.py`](../adeon/scan.py) with the build of `box.py`. Whales, places at both ends of a track, depth, pace and sideways speed as in `ends.py` and `more.py` of commit 2045a62d48f, silence 60 s to 45 minutes. Each deployment is freed of distance and bearing for itself.
- **Surely two:** the rule by the ends of the tracks. Its spare way is set anew for these arrays in the same way and before any two whales are compared: single tracks with a silence cut out, 99 of 100 must stay one whale, by steps of 500 m, rounded up to 50 m, never below 300 m. A step with fewer than 100 tracks takes the value of the next farther one that has them, the farthest is closed if it has too few.
- **Likeness** as there. **Unit:** a run of days in a row at one place. **Judged** by turning whole runs round at random, 20,000 times.
- **Passes:** at most 2.5% come as high, for all runs and also without the heaviest one. Where nothing is shared this happens in about 1 to 2% ([output](https://github.com/abarsegov/whales2human/blob/2045a62d48f/experiments/two-ends/needed.txt)).
- **Three measures, one order, fixed now:** course, then depth, then pace. The next one has a vote only if the one before has passed. So the chance of any false pass stays that of one test.

## Split and verdict

- Split as above: Barkley node to the end of 2022 for development, everything else for the test, scored once.
- A place takes part if at least 100 hunting whales there have a distance. This is counted before any likeness.
- **Held** for a measure: it passes.
- **Failed:** it does not, with at least 12 runs for course, 16 for depth, 24 for pace. As strong as in the Atlantic it would then have been found in 85%, 73% and 89%.
- **Undecided:** it does not, with fewer.

## Rivals

1. **The same whale.** The rule above. Beside it, without a vote: only whales nearer than 2 km, and what is left if as many whales came back as the 1% allows ([`leak.py`](https://github.com/abarsegov/whales2human/blob/2045a62d48f/experiments/two-ends/leak.py)).
2. **The hour of the day and the place.** Whales of other days at the same hour and spot. Their likeness is given beside it. If it is more than half as large, the text says that the hour is not needed to explain the result.
3. **A turning recorder** makes a false common course. The check of the first question decides for the course here too.
4. **Wrong distances shared by an hour,** for example by a wrong clock. Then depths of one hour err together. Hours without clocks good to 5 microseconds are left out.

Both questions use the same test whales. If both hold for the course, that is one finding seen twice and not two.

**Added at 08:25 UTC, still blind.** At Blake a harder rule, by the bearing alone, left only the depth sure ([output](https://github.com/abarsegov/whales2human/blob/5fdb7e600db/experiments/two-ends/broken.txt)). So here the same rule of [`broken.py`](https://github.com/abarsegov/whales2human/blob/5fdb7e600db/experiments/two-ends/broken.py) stands beside each vote. "Surely two whales" is written only for a measure that passes by both. If it passes by the first alone, the text says that a whale that came back is not ruled out.

## Added 08:48 UTC, still blind: whales told apart by body size

Nothing of these recordings has been seen yet, not even their sampling rate. In the Atlantic a rule without distances turned out the better one ([two sizes](https://github.com/abarsegov/whales2human/blob/claude/two-ends/experiments/two-sizes/README.md), after this plan was begun): two whales are different if the gap between the pulses in their clicks differs by more than 0.3 ms.

- If the sound reaches 7.5 kHz or more, the second question is **also** asked by that rule, waits 1 to 45 minutes, measures in the order course, depth, pace. Same program, `sizes.py`, same sizes of clear peaks, nothing refitted.
- First on single tracks: how often the two halves differ by more than 0.3 ms. The room for whales that came back is the share of returning pairs times that rate, over the share of pairs of different size. The whole interval has to lie above it, and turned runs of dates come as high in at most 2.5%, with and without the heaviest run.
- Expected from the Atlantic: course and depth pass, the pace does not. **A pass here is a repeat in another ocean, a miss with 16 runs or more counts against us.**
- "Surely two" is written for a measure if it passes by the size rule, or by both distance rules above.
