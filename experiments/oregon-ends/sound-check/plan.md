# Plan: are the ends of our tracks real ends in the sound?

Written on 25 December 2026, after the score of [T-2782](../../../theories/failed/oregon-ends.md) and before any sound was read again. The maintainer asked for this check: no end of a track had been compared with the sound, and a tracker that loses whales also gives a null. Claude designed it and carries it out.

**Status:** the sample and the rules are fixed. The sound has not been fetched again. The archive's `robots.txt` turns away automated access while its help page describes a program download, so this waits for a decision.

**Which ends** ([sample.py](sample.py), seed 2782, [sample.csv](sample.csv)). The unit is the end of a pair, counted once for every pair it enters, as in the score: 2,534.

| Stratum | All | Drawn |
| --- | ---: | ---: |
| Near pairs, no end at which clicks go on (by [ends.csv](../ends.csv), half the rate or more) | 171 pairs | 6 pairs |
| Near pairs, one such end | 98 pairs | 5 pairs |
| Near pairs, two such ends | 32 pairs | 3 pairs |
| Ends of other pairs, clicks go on | 542 | 10, with replacement |
| Ends of other pairs, not | 1,390 | 15, with replacement |

12 and 17 of the last two were drawn first. The last ones went, in turn, until 114 slots of five minutes were enough. The 16 ends in the four stretches the maintainer named are judged as well and reported by themselves, since they were not drawn at random. In all 132 slots ([slots.txt](slots.txt)), from 180 s before an end to 330 s after it, in whole files.

**Measurement.** New code. Of `pair.py` only the reading of files is used. Both channels are cut into frames of 8 ms and evened out by their middle spectrum. Of the loudest tenth of the frames in every 10 s, the cross-correlation at 3 to 8 kHz gives the delay. No click finder, no trains. The clock is drawn again, one straight line for the whole window, from frames that are loud at 26.5 to 30.5 kHz (the station's ping). A delay is followed from the beginning of the window. In a bin of 30 s the whale is there if 6 arrivals or more lie within 0.025 ms of its line, three times as many as beside it, and half of their intervals are 0.28 to 1.7 s long and even to 20%.

**Blind.** The program that follows a delay does not know where our track ended. It gets the window and a delay at its beginning. Tracks that run through the window are in the list too. A second reader, a separate Claude, marks the same from pictures without our end.

**Classes.** b: share of the bins from 180 to 30 s before our end with the whale. a: the same from 150 to 330 s after it, at the same pace (20%) and level (6 dB).

| Class | Rule |
| --- | --- |
| Real | b at least 3/5, a at most 1/6. An end within 150 s of ours counts, as for the planted hunts |
| Lost | b at least 3/5, a at least 3/6: the whale went on |
| Late | b at most 1/5, but there earlier in the window: our track ran on |
| Neighbor | clicks go on at the delay with another pace or level |
| Cannot tell | everything else |

**First on known ends.** 60 or more copies of whales in eight slots of the spent day 2024-08-02, a third stops, a third runs through, a third stops while a copy 0.03 to 0.05 ms away goes on. Asked for: 90% of the stops within 150 s, at most 5% of the others called stopped. The limits above may be mended on this day only, at most twice. If it still fails, we say that the check could not be made.

**What follows from it.** Share of false ends: everything but "real", weighted by stratum, with its upper 95% limit. [worlds.py](worlds.py) says how the +8 of the Gulf would look if that share of ends were false and such whales showed no habit at all. f* is the largest share at which an upper end of 3.2 or less comes out in at most 5% of 1,000 worlds and the middle lies above 3.2. In steps of 5% that is **30%** ([worlds.txt](worlds.txt), run before any sound was read again: at 35% the middle is 3.2). If the upper limit of the measured share is below f*, "not as the Gulf suggested" stands. If not, the page changes to **undecided**. Pairs in which both ends are false within 150 s of each other are counted by themselves: common noise can make those, and they would add near ends, not hide them.

**What it cannot show.** Whether the program fails more often just when two whales stop together. A pause of more than 330 s after which the whale goes on.
