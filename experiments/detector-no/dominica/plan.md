# Plan: does the new click detector hear more real Dominica clicks?
28 December 2026. Written after the old networks were scored here and before any new one was. The user said yes to this test today.

**Question.** Real Hawaii minutes with "yes" and "no" marks (`../detector`, arm "mixed") found .45 to .50 more Hawaii clicks at the strict cut. Does any of that gain hold in another sea, on clicks people marked?

**Done before?** The older splitter was scored on these five days on 23 December, the newer one on 27 December. No click detector of this line was found scored on them. Not blind: the days and their calls are known to us.

## Sound
27 recordings, 28.6 minutes, 2,277 clicks marked by people, five days: tag 23 May 2018 (9 files), boats 9 July 2022 (1), 10 March (4), 13 March (11) and 15 March 2023 (2). Several boat dates are inferred from file numbers (`overlap-split/PLAN.md`).
- **Never learned from:** no name of these files is in `click_bank`, `click_bank3`, its held part or the marked Dominica windows (`dates.json`). They are the "test" part of `one-detector-high`. The first ancestor learned from 20 May 2018 and single clips (`one-detector-high/DATA.md`).
- **Not excluded:** the same whales on training days. 20 and 23 May 2018 are three days apart.

## What is compared
"mixed" less "control", seeds 1 and 2, same sound. Cuts were fixed on development sound (`../detector/networks.csv`): strict = 1 false click a minute in the worst kind.
Found = a report within 5 ms of a marked click, luck taken off (times shifted by .2 to .5 s). Every click counts the same.

**Pass, all three:**
1. Strict cut: mean gain of the two seeds .05 or more, and above 0 in each.
2. The mean gain stays above 0 without each day.
3. With as many reports as the control makes at its strict cut, "mixed" finds no fewer: mean -.02 or better. This stops a pass by reporting more of everything.

A pass means: hears more **coda clicks** off Dominica at its own cut. Beside it, deciding nothing: loose cut, "real", and round two, the detector in use.

## Five questions (`power.txt`, old networks only)
1. **Could a perfect answer pass?** Yes, 100% of 2,000 made-up studies.
2. **Would it fail if nothing were there?** Passes .7%.
3. **Would a real effect pass?** +.10: 82%. +.15: 88%. +.07: 62%. **+.04: 24%.** Planted coda clicks on development sound rose by only about .04 at the strict cut, so a small true gain will probably fail. A failure does not rule out less than about .10.
4. **Does the baseline beat a constant?** The control finds .782 and .729; times shifted at random find .01. So at most about .25 can be gained.
5. **Groups.** Five days. 23 May 2018 and 13 March 2023 hold 42% each. Every click counts the same; the mean over days stands beside it. Five days are too few for a range that speaks for new days.

Training luck: control 2 finds .053 less than control 1 with the same recipe. That is why both seeds are averaged.

## What it cannot show
- **False clicks off Dominica.** Only clicks inside codas are marked, so an unmarked report may be a hunting click, an echo or a mistake.
- **Hunting clicks**, where the Hawaii gain was: none are marked here.
- Mark 3 can be unfair to "mixed" if it hears more real hunting clicks. It is kept, as the strict side.

## Order
Lock, score "mixed" and "real", read once with `verdict.py`, then a second count that shares no reading code.
