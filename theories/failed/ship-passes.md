# T-2706 · Sperm whales click less in the hour after a ship has passed

**No sign of it.** Between 45 and 105 minutes after 757 ship passages, sea floor recorders in the Gulf of Mexico counted as many sperm whale clicks as on nearby days without a ship: 0.8% fewer (range 14% more to 14% fewer). By the rule fixed before the score this is a **no** to a fall of a fifth or more.

**A smaller fall is not excluded.** In made-up data a loss of 12% was missed more often than found.

**The table counts some ships as clicks.** After the score we found that at three of the four places the click finder reports clicks when a ship is near and no whale was heard before. We see none of this left in the hour we scored, but it makes the "no" less firm than the range says.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2706](https://github.com/DenisSergeevitch/whales2human/pull/2706) · 24 December 2026 · [plan, public before the score](../../experiments/ship-passes/plan.md) · [score](../../experiments/ship-passes/results/score.txt) · [checks after the score](../../experiments/ship-passes/results/after.txt)

## The question

Ships report their position by radio, so a loud sound is dated to a few minutes. If whales go quiet after it, we would know how much a known sound changes what one recorder hears. In 2001 one recorder in the Gulf heard [23% fewer clicks](https://doi.org/10.1121/1.4828819) in the 35 minutes after 27 ships than in the 35 minutes before (Azzara and others 2013).

A passage is a ship that comes within 6 km at 5 knots or more, with no other within 2 hours. We compare the clicks after it with times 2 to 30 days away, at the same hour, that began with about as many clicks and had no ship.

## Planned result

| | Passages | Clicks missing | Range (95%) |
| --- | ---: | ---: | --- |
| **After the ship** | 757 | **+0.8%** | −14.4 to +14.0% |
| Mirror: the hour before the ship | 775 | +2.7% | |

A minus sign means more clicks than expected. The program reached every planned line except three, which it printed only after a fix (see below).

| Recording | Passages | Clicks missing |
| --- | ---: | ---: |
| Mississippi Canyon (MC) 2015 | 123 | +8.4% |
| MC 2016 | 35 | −20.5% |
| N 2015 | 116 | +1.7% |
| S 2015 | 135 | −20.3% |
| W 2015 | 210 | +7.1% |
| S 2016 | 138 | −5.3% |

Reported without a verdict, as planned:

- **How long?** None of the seven steps of 15 minutes from 15 to 120 minutes shows a loss. They lie between −1.0 and +2.7%.
- **Silence.** The share of 5-minute pieces with any click is the same (−0.2%, range −3.7 to +3.3%).
- **No whale before the ship.** After 265 such passages 37% fewer clicks came than expected (+4 to +63%). The mirror shows even more, 53%, so we do not take this for an effect of the ship.
- **Ships of 100 m or longer:** 173 passages, +4.4% (−18.9 to +24.5%). Undecided.
- **Within 3 km:** 376 passages, +3.8% (−15.9 to +20.8%). Undecided.
- **Fishing vessels:** none among the lone passages, so nothing can be said about them.

## Are the times right?

Asked by [@crimeacs](https://github.com/DenisSergeevitch/whales2human/pull/2706#issuecomment-8043588660) and [@DenisSergeevitch](https://github.com/DenisSergeevitch/whales2human/pull/2706#pullrequestreview-6499244842). All of this was chosen after the score.

**Holes in the radio reception.** Nearly half of the passages lie in a hole, where we drew a straight line. Those times are as good as the others. At MC in 2015 the authors of the table cut out minutes with ship noise, which gives a second clock:

| Ships within 2 km, MC 2015 | Ships | Cut-out within 20 min | Middle half of the matches |
| --- | ---: | ---: | --- |
| Full track | 79 | 77% | −2 to +2 min |
| Over a hole | 68 | 81% | −2 to +2 min |
| Two or three days off | | 4 to 6% | |

None of the 68 had its nearest cut-out 20 to 90 minutes away. In 2016 hardly any ship was cut out (5 of 27 and 3 of 21), so that year shows nothing.

| Planned score for | Passages | Clicks missing | Range |
| --- | ---: | ---: | --- |
| All, as planned | 757 | +0.8% | −14.4 to +14.0% |
| Full tracks alone | 407 | +0.4% | −18.9 to +18.6% |
| Over a hole alone | 350 | +1.3% | −17.8 to +18.3% |

**The clock of the second table** (N, S and W). Its readme and its [data page](https://data.griidc.org/data/R4.x261.000:0022) both say "UTC (GMT)", the same as the ship tracks. The false clicks below confirm it. After an hour without clicks, 41% of the 5-minute pieces within 15 minutes of a ship hold a click. With the clock wrong by up to 12 hours, in 48 steps, the highest is 23% and the usual one 14%. This holds for the three places together. N alone has only 5 such passages and shows nothing.

## Ships counted as clicks

@crimeacs warned that a program may take ship noise for clicks. It does at N, S and W. These passages had no click from 105 to 45 minutes before the ship:

| Time from the closest approach | N, S, W: pieces with a click | without a ship | MC: pieces with a click | without a ship |
| --- | ---: | ---: | ---: | ---: |
| −45 to −15 min | 9% | 8% | 2% | 2% |
| **−15 to +15 min** | **40%** | **12%** | 7% | 4% |
| +15 to +45 min | 25% | 15% | 7% | 7% |
| +45 to +105 min, the hour scored | 23% | 20% | 9% | 10% |

39 passages at N, S and W, 122 to 226 at MC. Whales that start to click just as a ship comes would look the same. We think noise is far more likely, but nobody has listened.

**Could false clicks hide a real loss?** Near the ship they come to 5.6 per 5 minutes. In the hour we scored we find 0.4 fewer than without a ship, range about −3 to +3. We took 23% of the clicks away after the real passages and added false ones at N, S and W:

| Taken away | False clicks added per 5 min | Loss measured | Answer in 100 tries |
| --- | ---: | ---: | --- |
| 23% | 0 | 24% | yes 100 |
| 23% | 2 | 19% | yes 40, undecided 60 |
| 23% | 4 | 15% | undecided 100 |

None of these tries said "no". To bring a loss of 23% down to the 0.8% we saw, ships would have to add about 10 false clicks per 5 minutes an hour after they have gone, nearly twice what they add when closest. That is unlikely. But if both ranges are taken at their worst end, 14% and about 7%, the loss could just reach a fifth.

These tries start from the real passages, so they show how the rule reacts. They do not include the luck of which weeks were recorded. The [trials in the plan](../../experiments/ship-passes/plan.md#can-the-test-see-it-can-it-be-fooled) do: 23% is found in 96% of made-up sets, 12% in 43%.

## Other attempts to break it

Chosen after the score, all in [after.txt](../../experiments/ship-passes/results/after.txt).

- **Near the ship clicks do fall.** Within 3 km at N, S and W the table holds 25% fewer in the first 15 minutes after the closest approach (10 to 39%). From 15 minutes on nothing is missing. Noise that hides clicks explains this as well as silence does.
- **The comparison of 2001 does not repeat.** 35 minutes after against 35 minutes before: 1.04 at N, S and W (0.96 to 1.11), and 1.08 (0.95 to 1.22) at W, which stood about 1.5 km from their recorder. They found 0.77. False clicks may fill part of the gap, because this span is close to the ship.
- **Each part alone.** N, S and W: −1.7% (−13.6 to +9.9%). MC, where we see no sign of false clicks: +3.4% (−24.5 to +26.2%), too wide to decide.
- **Other settings.** Comparison days up to 14 days off, the same hour within 20 minutes, 10 knots or more, square roots of the counts: all "no", −2.9 to +4.4%. Ships of 50 m or longer: +6.2% (−10.5 to +20.5%), undecided by a hair.
- **By how much was heard before.** Where most was heard at N, S and W, false clicks matter least: −9.0% (−20.3 to +2.2%), 188 passages. At MC the same third gives +21.8% (−7.7 to +46.8%), 53 passages. One of nine slices each, so neither is a finding.

## What it does not show

- **That whales do not react.** The recorders at N, S and W can hear whales up to about 25 km away. Many are far from the ship and dilute any reaction of the near ones.
- **What one whale did.** No sound was listened to and no caller is known. If some fell silent and others came, the count stays the same.
- **Big ships.** 584 of the 757 ships were shorter than 100 m or gave no length. For the longer ones the range reaches 25%.
- **The first 45 minutes.** There noise can hide clicks and add false ones.
- **Unknown ships.** Some send no report. They may be in the comparison times and make a loss look smaller.
- **A fully blind test.** By mistake one count from after cut-out noise at MC had been seen before the plan, as [the plan says](../../experiments/ship-passes/plan.md#what-was-already-seen).

**For whales that react to each other.** This says nothing about codas or about one whale answering another. It does say how blunt this tool is: with 757 dated loud sounds, a count of clicks on one recorder finds a change of a fifth and often misses one of an eighth. A single whale answering a call would not show in such a table. Tags or recorders that place each whale are needed.

## What to keep

- **Check a click table near ships, in hours without whales.** It takes one count and shows both false clicks and a wrong clock.
- **Straight lines over holes of up to 3 hours are good to a few minutes** for ships near MC.
- **What would settle the rest:** the sound of N, S and W around the passages, or a click table with ship noise removed.

## Program and data

The first run stopped at the empty line for fishing vessels, so the lines for long ships and for 3 km were missing. @DenisSergeevitch saw this fault in the program. The score had been run right after the plan was pushed, before his review. We added one line to [ships.py](../../experiments/ship-passes/ships.py) that skips an empty table. A new run gives the same planned result, digit for digit, and the two missing lines. [score.txt](../../experiments/ship-passes/results/score.txt) is the first run as it was. The plan is unchanged.

@DenisSergeevitch recomputed the counts and cut-out matches for MC, and @crimeacs got nearly the same ship counts for all six recordings. Both did so without looking at a result. Nobody else has repeated the score. The ship tracks of 2016 were read in part, so [inputs.sha256](../../experiments/ship-passes/inputs.sha256) gives a checksum of the parts used instead of the whole file.

```sh
python3 -I ships.py HARP_ZIP LADC_ZIP passes_2015.csv passes_2016.csv score
python3 -I after.py HARP_ZIP LADC_ZIP passes_2015.csv passes_2016.csv        # about 5 minutes
```

Data: John A. Hildebrand 2019, [S397G](../../SOURCES.md#s397g-gulf-click-classes), CC0. Kun Li and Natalia Sidorovskaia 2020, [Sperm whale activity at four locations in the northern Gulf of Mexico](https://doi.org/10.7266/N7TM78RW), LADC-GEMM, CC0. Ship tracks: NOAA and BOEM, [MarineCadastre](https://hub.marinecadastre.gov/pages/vesseltraffic), US public domain.
