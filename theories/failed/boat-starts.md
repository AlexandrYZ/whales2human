# T-2757 · Goose-beaked whales click a fifth less once a boat is heard

**We found no sign of it.** In the four hours after a boat was first heard, a recorder at Guadalupe Island, Mexico, held 6.8% fewer minutes with clicks of goose-beaked whales than like hours without a boat (range 5.3% more to 17.8% fewer, 106 starts). By the rule fixed before the score this is a **no** to a loss of a fifth or more over four hours.

**A short silence is not excluded.** In the first full hour 24% of the minutes were missing, but the range runs from 8% more to 50% fewer. So up to half of the clicking could stop for an hour without our knowing.

**So the yardstick did not work out.** We took the shyest whale we know to learn whether hourly click tables can show a reaction to a passing boat. They showed none. That does not tell us whether these whales bear the boats or the table is too coarse, and the "no" for sperm whales ([T-2706](https://github.com/DenisSergeevitch/whales2human/pull/2706)) gains no weight from it.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2757](https://github.com/DenisSergeevitch/whales2human/pull/2757) · 24 December 2026 · [plan, public before the score](../../experiments/boat-starts/plan.md) (d5fea4f49) · [score](../../experiments/boat-starts/results/score.txt) · [checks after the score](../../experiments/boat-starts/results/after.txt) · [second count](../../experiments/boat-starts/results/check.txt)

## The question

Goose-beaked whales (also called Cuvier's beaked whales) click only on deep hunting dives. Two tagged ones [stopped clicking](https://doi.org/10.1098/rsbl.2013.0223) when navy sonar was played. From a ship that switched its echosounders on and off by the day, [only 4 of 118 detections](https://doi.org/10.1098/rsos.170940) of beaked whales fell on days with sound. If any whale shows a reaction on a recorder, it should be this one.

A start is the first hour with engine noise or an echosounder after four hours with neither. We take starts with whales in the hour before, and count whale minutes in the next four full hours. We compare them with the same time of day 2 to 30 days away, after two hours that held about as many whale minutes, with no boat within four hours.

## Result

| | Starts | Whale minutes heard | Expected | Missing | Range |
| --- | ---: | ---: | ---: | ---: | --- |
| **Four hours after the start (planned)** | 106 | 2,618 | 2,808 | **+6.8%** | −5.3 to +17.8% |
| Only hours in which the boat was no longer heard | 77 | 1,599 | 1,525 | −4.8% | −25.2 to +14.5% |
| Mirror: the four hours before a start | 94 | 3,094 | 2,866 | −7.9% | −20.0 to +4.1% |

Minus means more than expected. The ranges come from drawing the 46 weeks again.

Hour by hour, too few minutes for a verdict on any one:

| Hour | Missing | Range |
| --- | ---: | --- |
| The hour of the start | +1% | −29 to +29% |
| +1 | +24% | −8 to +50% |
| +2 | −10% | −38 to +17% |
| +3 | +11% | −18 to +35% |
| +4 | +9% | −35 to +43% |

## Beside the sperm whales

| | Sperm whales, [T-2706](https://github.com/DenisSergeevitch/whales2human/pull/2706) | Goose-beaked whales, here |
| --- | --- | --- |
| Place | Gulf of Mexico, four recorders | Guadalupe Island, one recorder |
| Event | a ship passes within 6 km, known from its radio | a boat is first heard, distance unknown |
| Counted | clicks, 45 to 105 minutes after | minutes with clicks, the four full hours after |
| Events | 757 | 106 |
| Missing | +0.8% | +6.8% |
| Range | −14.4 to +14.0% | −5.3 to +17.8% |
| Answer by the same limits | no, not by a fifth | no, not by a fifth |
| **Loss still possible** | up to 14% | up to 18% over four hours, up to 50% in the first hour |

The first hour here lies closest to the time scored for sperm whales, and there our range is much wider. For sperm whales T-2706 adds that ship noise counted as clicks could hide a loss of up to about 23%.

## Does this contradict the published result?

No. [Trickey et al. 2022](https://doi.org/10.1038/s42003-022-03959-9) made this table. They found fewer whale minutes in hours with boat sound than in hours without, and by far the fewest under hull ultrasound, which keeps ships free of growth. We looked at their comparison after our score:

| Hours without hull ultrasound | Hours | Fewer than in all hours without boat sound | Fewer than at the same time of day 2 to 30 days off |
| --- | ---: | ---: | --- |
| Any boat sound | 1,411 | 22% | 12% (4 to 18%) |
| Vessel noise only | 583 | 22% | 7% (−6 to +19%) |
| Echosounder only | 529 | 21% | 17% (7 to 27%) |
| Both | 299 | 22% | 10% (−3 to +23%) |

- **About half of the gap goes** when hours are compared with nearby days. Season and time of day can explain that half.
- **About 12% stays.** A loss of this size fits our range too. Our test was not built to see it: in made-up data a loss of 12% was called a loss in 14 to 21% of sets.
- **What stays may be hidden clicks.** The finder drops a piece of 75 seconds when too few of all clicks in it look like whale clicks, and echosounder pings may count among them. Nobody has checked this on the sound.
- **We did not test hull ultrasound,** the main point of the paper. From 20 July to 1 October there were 2.5 whale minutes an hour in 2019, with it, and 5.9 in 2020, without it. So the table can show a large and lasting change, though those are only two seasons and boats were rarer in 2020 as well.

## What could this study detect?

From the [plan](../../experiments/boat-starts/plan.md#can-the-test-see-it-can-it-be-fooled), 400 made-up sets a row, about 75 starts each:

| Planted | Called a loss (seen when the boat had gone, or perhaps hidden) | Called "no" |
| --- | ---: | ---: |
| Nothing | 1% | 70% |
| 12% gone for four hours | 21% | 17% |
| 20% gone | 63% | 3% |
| 30% gone | 97% | 0% |
| All silent for four hours after 30% of starts | 80% | 1% |
| All silent for one hour after every start | 0% | 1% |

After the score we took minutes away after the real 106 starts, with the measured loss put back first. For a loss of 20% the range lay above 0 in 94% of draws, or 75% if a fifth of the starts went fully silent. "No" came out in 2 to 3%.

## Attempts to break it

All chosen after the score.

- **A second program,** written from the plan without shared code, finds the same starts. It also found a gap in the plan: whale minutes come in round steps, so many hours lie exactly on a cut between classes, and the plan does not say where they go. The scored program puts them in the lower class. In the upper class the loss is **5.2%** (−7.4 to +16.4%), again "no".
- **Other settings.** Two, three, six or eight hours instead of four: +4.6, +5.2, +1.3 and −2.9%. Comparison days up to 14 days away: 0.0%. Up to 60 days: +10.9% (−2.2 to +21.7%), which would be "undecided", but there the season differs more.
- **After against before.** Before a start there were slightly more whales than expected, after it slightly fewer. The difference is 15 points (1 to 28). Made-up sets with nothing planted give as much in 10%. If all 194 starts are taken, with or without whales before, the difference is 1 point (−9 to +12). So this is no more than a hint.
- **Louder boats and echosounders.** With 15 minutes or more of sound in the first hour 18% are missing (−0.4 to +32.5%, 56 starts), with an echosounder 15% (−1 to +31%, 30 starts). These are the two highest of the seven groups we had listed, so they are leads and not findings. After a rest of 48 hours without boats there were 31% *more* whale minutes than expected (5 to 59%, 26 starts), which shows how far such small groups can swing.
- **Whale survey boats** go where whales are. Without their dates the loss is 1.2% (−14.0 to +14.1%).

## What it does not show

- **That these whales do not react.** Nobody knows how near a boat was. Engines can be heard from far away, and one whale near the boat may go quiet while others go on.
- **A pause of an hour or less.** See the first hour above.
- **Echosounders alone.** 30 starts are too few.
- **Starts under hull ultrasound.** 37 of 124 had whales before, and only 8 of these had enough comparison days. Their figure (70% more than expected) means nothing.
- **Boats that stay.** 358 of the 464 starts are not in the score: 146 without four quiet and recorded hours around them, 124 near hull ultrasound, 88 without whales in the hour before. A boat at anchor with its engine off counts as absent, which makes a loss look smaller.
- **Other whales.** This is one recorder, and probably one small group that lives there and knows boats. The shyest may have left the bay.
- **A fully fresh test.** The authors had compared the same hours before, and we had read their result.

## What to keep

- **Hourly counts are too coarse for a pause of one dive.** Minute by minute marks, which the authors have for their figures, would date both the boat and the last click.
- **Compare with nearby days, not with all other hours.** Here it halved the gap.
- **What would settle it:** those minute marks, with echosounder and engine starts apart, and a check of the finder with pings mixed into whale sound.

## Program and data

```sh
python3 -I experiments/boat-starts/boats.py Hourly_sums.xlsx count
python3 -I experiments/boat-starts/boats.py Hourly_sums.xlsx trials 400 7
python3 -I experiments/boat-starts/boats.py Hourly_sums.xlsx score
python3 -I experiments/boat-starts/after.py Hourly_sums.xlsx
python3 -I experiments/boat-starts/check.py Hourly_sums.xlsx
```

Python 3 with numpy (`check.py` needs none), one processor, a few minutes in all, fixed seeds. The same agent wrote both programs. Nobody listened to the sound.

Data: Jennifer S. Trickey, Gustavo Cárdenas-Hinojosa, Lorenzo Rojas-Bracho, Gregory S. Schorr, Brenda K. Rone, Eva Hidalgo-Pla, Ally Rice and Simone Baumann-Pickering 2022, [Hourly acoustic presence of Cuvier's beaked whales and anthropogenic signals near Guadalupe Island, México](https://doi.org/10.6076/D1D011), CC0, read from [Zenodo](https://zenodo.org/records/7032873). SHA-256 of `Hourly_sums.xlsx`: `e933862e580d64c93ee85c03e9345f8deb6c6476344a77d724fe7b888a0be0a8`.
