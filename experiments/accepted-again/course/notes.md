# Notes on part 1, written before the real score

2026-12-24, before any product of two real drifts of one recording was formed. The specification is [the plan](../plan.md), section "Part 1". Programs by Claude Opus 5.6.

We did not open `scan.py`, `lander.py`, `far.py`, `heading.py`, `season.py` or their helpers in `experiments/adeon`. We read `far-plan.md`, the first 40 lines of `heading-plan.md`, and the lists of files. Of `far-control.csv`, `heading-recordings.csv` and `heading-days.csv` only the checksum was taken; no row was read.

## The gate failed on one requirement

**The primary sample is too small for the test.** In made-up worlds where the whales do share a course as strongly as published, the frozen test says "stands" in 65% (70% with the five conditions of "stands" alone). The plan asks for 80%. It also says "falls" in 28% of these worlds, so "falls" would mean little. All other requirements pass, see [gate.txt](gate.txt). By the rule of the plan the result of part 1 is then "undecided", whatever the score is.

We tried to repair it. Seven settings of the trains and three forms of the test, compared on made-up worlds only (400 to 600 for each setting), gave at most about 75% while the rival worlds stayed at 5%. With the 2017-2018 season added to the sample the frozen test says "stands" in 72% (74%). Unlisted recordings do not help: of 160 drawn at random from 14,139 (January to mid July 2020), one had a train.

## The stranger test of the plan was not valid and had to be made stricter

The plan replaces whale b by strangers of the same hour and counts how often the strangers score as high. In worlds with only a preferred direction of the site, or one tied to the hour, this gives p < .05 in 36-38% instead of 5%, and the verdict "stands" in 32-33%. The reason: the draws average over many days, the real score does not, so the spread by days is missing.

- **Added, `p_day`:** S minus the score with strangers, where whole station-days are redrawn (10,000 times). Both whales of a pair are replaced in turn. It must be below 0.025, a cut set on made-up worlds. This comes on top of the plan's p < .05, so it can only make "stands" rarer.
- **Changed:** in the plan's own test all pairs of a day take their strangers from one other day where they can. The version where each pair draws alone is printed beside it.

## Changes to the constants

| What | Plan | Now | Why |
| --- | --- | --- | --- |
| Double detections | none | within a train only the loudest click in 0.2 s stays | Later pulses and echoes of a click come more than 5 ms after it. They break the interval rule. With the constants of the plan it threw out 1,131 trains and kept 857; with this step alone it throws out 658 and keeps 1,309 |
| Shortest train | 180 s, 150 clicks | 120 s, 100 clicks (the same rate) | A pair needs only 120 s in common, and 113 of the 345 files last about 298 s |

With the first constants there are 857 trains and 788 pairs on 20 station-days, with these 1,744 trains and 2,634 pairs on 26. Chosen by counts and made-up worlds. The first constants are scored as sensitivity S0.

## Rules settled while writing the programs

- **Clicks off the ellipsoid** (length of A·d more than 10% from 1) are dropped before the trains. That is 0.4% of the clicks at AMAR705.
- **Halves for the geometry:** half of the recordings by date, no date is split. **Halves of the score:** station-days with a pair in date order, the middle one goes to the first half.
- **Vertical:** least spread about the mean direction. Its sign is set so that most clicks come from above.
- **Whale b** is the train that began later. A stranger must also lie 12 degrees or more from whale a, like a true partner. The stranger's drift is measured over a stretch as long as the pair's overlap, in the middle of the stranger's train, or over the whole train if it is shorter.
- **p from strangers** compares the draws with S of the same pairs, those that have a stranger. S itself uses all pairs.
- **Twin index:** the lag to the nearest click misses a copy that is later than half an interval (85% found in the first audio gate). We also take the lag to the next click and to the one before, and use the largest share, for the control too (100% found). The first 20 clicks have no median and are not counted.
- **"Stands" and "weakened" overlap in the plan.** We take the stricter reading: "stands" needs its five conditions and none of the marks of "weakened". The five conditions alone are printed beside it.
- **Dates:** all 46 dates of AMAR705 in the list. The days of two landers side by side (30 October to 5 November 2019) are not among them.
- **S5:** the five days with most pairs, and five drawn with seed 5 from the other dates of the list, all 720 recordings ([list](s5-files.csv), checksums MD5 from the bucket). `ten_days.py` made the choice from counts.

## How the made-up worlds of the track gate are built

- Kept: times, azimuths, elevations, error of each drift, the tables of strangers. Range from elevation with a whale 400 m above the lander, 300 to 5,000 m. The speeds are scaled so that the median drift is that of the real trains.
- One whale keeps its own velocity through a day (trains within 15 degrees and 45 minutes are linked). W1 is also run with a new velocity for each train.
- W2 and W3: one common velocity, constant or turning once in 24.0 h. W4: a common velocity that fades with a time constant of 4 h. The common share of the variance is set so that S is +0.30, +0.30 and +0.33 on average.
- Real wrong partners: every real train beside a real train of one other day, 3 to 15 days away, within 1.5 h of the same time. Whole trains, all pairs of a day from the same other day.

## Known before the score

- Three recorders pass the entry rule: 99.8% and 99.8% of the loud clicks lie on the ellipsoid in the first and second half (AMAR705), 98.8% and 98.7% (AMAR501), 99.1% and 98.8% (AMAR508).
- No pair is flagged as twin. The index does see real echoes: of 968 pairs of trains less than 4 degrees apart, often a whale and its surface echo, it flags 47%; of 2,722 at 12 degrees or more, none ([gate-twins.txt](gate-twins.txt)). **An echo that comes from a clearly different direction and is not steady to 3 ms would not be seen.**
- Only 1,294 of 2,634 pairs, on 17 of 26 station-days, have a stranger of the same hour for whale b. The other nine days have no stranger within 20 degrees and 1.5 h, though only 24 October 2020 has no recorded whale 3 to 15 days away.
- The 2017-2018 season has a band of only 2.0-3.8 kHz and no dolphin screen. We expect it to be noisier.
- The listed files of AMAR705 do not all last 539 s; 113 last about 298 s and 232 about 538 s.
- Seen before the score: counts, elevations, click times, the size of the drifts without their sign, and the scores of real trains with trains of other days (part "real wrong partners" of the gate). Not seen: any product of two drifts of one recording.

## Commands

AUDIO, CLICKS and ALL.csv lie outside the repository. Run from this folder.

```
python fetch.py ../../adeon/test-files.csv AUDIO/705 --match ble/adeon_ble_amar705
python clicks.py ../../adeon/test-files.csv AUDIO/705 CLICKS/705 --match ble/adeon_ble_amar705
python fetch.py ../../adeon/season-files.csv AUDIO/season --match ble/
python clicks.py ../../adeon/season-files.csv AUDIO/season CLICKS/season --match ble/
python geometry.py CLICKS/705 geometry-amar705.json --recorder AMAR705
python geometry.py CLICKS/season geometry-amar501.json --recorder AMAR501
python geometry.py CLICKS/season geometry-amar508.json --recorder AMAR508
python gate_audio.py AUDIO/705 CLICKS/705 geometry-amar705.json
python gate_tracks.py CLICKS/705 geometry-amar705.json --recorder AMAR705
python gate_twins.py CLICKS/705 geometry-amar705.json --recorder AMAR705
python listing.py ALL.csv
python ten_days.py CLICKS/705 geometry-amar705.json ALL.csv s5-files.csv
python fetch.py s5-files.csv AUDIO/s5
python clicks.py s5-files.csv AUDIO/s5 CLICKS/s5
```

The score, not run yet:

```
python score.py CLICKS/705 geometry-amar705.json --recorder AMAR705 --sensitivities --out pairs-amar705.csv
python score.py CLICKS/season geometry-amar501.json,geometry-amar508.json --recorder AMAR501,AMAR508 --out pairs-season.csv
python score.py CLICKS/s5 geometry-amar705.json --recorder AMAR705 --days 20200706,20200626,20200609,20200608,20200704
python score.py CLICKS/705 geometry-amar705.json --recorder AMAR705 --days 20200706,20200626,20200609,20200608,20200704
python score.py CLICKS/s5 geometry-amar705.json --recorder AMAR705 --days 20191126,20200504,20200529,20200615,20200620
python score.py CLICKS/705 geometry-amar705.json --recorder AMAR705 --days 20191126,20200504,20200529,20200615,20200620
```
