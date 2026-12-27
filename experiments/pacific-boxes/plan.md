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
