# Echo lines in Gulf recordings: rules

**Exploratory for this repository.** The rules were written down locally before the 805 stretches were opened, but not published beforehand. The click count was looked at after the lines were known.

**Closest result:** [T-2349](../../theories/current/coherent-surface-alias.md) asks whether one tag's echoes fit another click. Here no tag or depth is used. The observation that separates the explanations: an echo keeps its delay while the gaps between clicks wander, and that is lost when click times are shaken.

**Sound:** Rockhopper recorders of [S1812G](../../SOURCES.md#s1812g-gulf-receivers), 5-minute stretches at 48 kHz, 20 May 2018 to 11 June 2020. 879 loud stretches were searched for lines: every one with at least 40 possible clicks of 20 dB or more among 3,569 that our project had already opened. Every 12th (74) served for tuning. Reserved stretches of our project were left out.

1. **Peaks.** Band 3 to 20 kHz, envelope, peaks at least 14 dB over the median and the highest within 3 ms either side.
2. **Reference clicks.** Peaks of 20 dB or more that stand 14 dB over the median level 25 to 45 ms after them. At least 10 in a window, at most the 1,500 loudest.
3. **Line search.** Windows of 30 s, every 15 s. Pair each reference click with every peak at least 2 dB weaker that follows it (or, in a second search, precedes it) by 16 ms to 2 s. Fit delay = a + b × time, b from −2.5 to 2.5 ms per second in steps of .1. Count pairs in cells of 2 ms, against the mean of the cells within 30 ms. Score = −log10 of the Poisson chance.
4. **Line kept:** score at least 12, at least 8 pairs, and at most 25% of its pairs followed or preceded by a further peak at the same delay (that would be steady clicking).
5. **Control.** The same search with every reference click moved by its own random −20 to 20 ms. Pass: at most 5% as many lines.
6. **Tracks.** From each line with a delay over 25 ms, follow it click by click both ways: straight fit to the last 12 s, gate 1.3 ms, stop after 10 s without a pair. Kept: 30 clicks or more, 20 s or more, .3 to 2.5 clicks a second, median wobble under .6 ms, 60% of 5 s cells filled. A track is cut where its delay falls under 8 ms. Of two tracks sharing 30% of their clicks the longer stays.
7. **Echoes in a click list** (corrected 24 December). For each reported click in a track's time, is there a reported click at the track's own delay (within 1.5 ms)? Control: the same search at 12 delays 5 to 40 ms beside it. The first version moved pairs already picked and was too kind.
8. **List.** Clicks reported by our own detector at score .9612; *counted* = no report 4 to 90 ms before, no recorder jump, in a minute with 20 or more such clicks. Days kept for another test of ours are left out.
9. **Range:** 95%, days drawn again, 2,000 times.
10. **Directions** (written locally before download): lines from hydrophone 1; for each click the arrival differences to hydrophones 2, 3 and 4, 2 to 7.4 kHz. A click shares the direction if all three lie within .125 ms of the median of the line's 11 nearest other clicks. Mean over lines, then days. Pass: at least 90% and above other clicks of 18 dB or more in the same seconds. Not tested under 10 lines or 5 days. Results per line: [directions.csv](directions.csv).
11. **Slices** (written before the numbers). Days in date order, every second one for choosing, the others scored once. Real share = 1 − matches beside the line / matches on it, gate 1.3 ms, 8 delays 5 to 20 ms beside. Verified would need a real share of 90%, 80% upside down and under 5% short gaps. Tables: [counts.csv](counts.csv), [slices.csv](slices.csv).
