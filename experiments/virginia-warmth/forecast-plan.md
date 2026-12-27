# Plan: can the temperature foretell the gap in a summer nobody has measured?

Written on 27 December 2026, before any gap of VAC2018-506 was looked at. Follows [T-3830](../../theories/current/virginia-warmth.md) · @codeproger with Claude Code (Claude Opus 5.6) · stage `SENDER` (who makes the sound)

## The question

Off Virginia something near the sea floor makes double clicks. In the springs of 2019 and 2020 the two beats lay closer together when the water was warmer, by 4.7% per degree. But we knew all those clicks before we saw the temperature. A fair test needs clicks nobody has measured.

**We foretell two things for July and August 2018, from the temperature alone:**

1. **The change:** the gap shrinks by **4.7% per degree**.
2. **The level:** at 11 °C the gap is **4.35 ms**.

Each gets its own verdict. The strongest other explanation of a change is that other animals call when the water is warm. This test cannot rule it out, see the end.

## The recordings

- **Clicks:** hydrophone 1 of VAC2018-506, the first 297 s of all 1,682 recordings from the 62 nights of 1 July to 31 August 2018, as listed in [the summer plan](../virginia-summer/plan.md), set `night`. We call this a piece. The sound ends at 4 kHz.
- **The same place, another year.** VAC2018-506 stood 15 m from the spot where VAC2018-510 stood in 2019, at the same 212 m ([positions](../whale-minutes/recorders.csv)). The same animals may live there. So this tests new clicks of a new season, not a new place.
- **Temperature:** the echosounder `en626-vac-55144` of the same months at the same station, from 20 June 2018, 13 h, to 12 November 2018, 13 h UTC. The recorder ran from 20 June to 12 November, 12:19. We found no paper that says in so many words that both sat on one frame. All 3,480 files carry the hour of their name, the first ping is at minute 47 in all but the first two. We use the hours from 20 June, 20 h, to 12 November, 8 h, when it lay at the floor ([table](results/VAC2018-506-floor.csv)).

**What we have seen.** The temperature of that summer, read before this plan to see whether the test can work: in the hours of the pieces it lies between 10.3 and 12.7 °C (5 and 95%). Of the clicks of that summer: nothing about the gap. The [summer plan](../virginia-summer/plan.md) by another session of the same contributor counts the same pieces by its own rule. Its table has a coarse gap in it. That session has agreed not to look at it, to print it or to publish it before this plan is public.

## The measure

The gap of one piece, by [`forecast.py`](forecast.py). The first steps are those of the summer plan.

1. **Filter** at 8 kHz from 1.2 to 3.7 kHz (Butterworth, order 4, forwards and backwards). Envelope by Hilbert, running mean of 12 samples.
2. **Background:** the median of the envelope in each second, at most three times the median of these medians.
3. **Loud pulse:** a peak of the envelope at least 12 dB over the background, 20 ms or more from a higher one, and not within 200 samples of the start or 400 of the end. Of more than 6,000 the loudest.
4. **Autocorrelation** of the filtered sound from 80 samples before the peak to 140 after, the first 8 and the last 16 samples smoothed by half a Hann window. In steps of 1/64 ms (spectrum of 1,024 samples, eight times finer on the way back), divided by its value at zero.
5. **Gap of the pulse:** the highest point of the envelope of the autocorrelation (Hilbert, over the first 125 samples) from 2.8 to 6.6 ms, then the highest value of the autocorrelation itself within 2 samples of it.
6. **Double pulse:** the gap is 3.0 to 6.4 ms, the autocorrelation there is above 0.3 and at least 0.85 of its highest value anywhere from 1.5 to 9 ms, and within 3 samples of twice the gap it is below 0.15. Of more than 1,500 the loudest.
7. **Row:** double pulses with steps of 1.4 to 3.1 s, each step within 12% of the one before. One pulse may be missing between two others, then half of the distance is the step, but not twice running.
8. **A piece counts** if its longest row has 12 double pulses or more. Its gap is the median over all its double pulses. Often several animals call at once, and one hydrophone cannot tell them apart.

The gap may lie from 3.0 to 6.4 ms, not only from 3.6 to 5.2 as in the summer plan, so that short gaps in warm water are not cut off.

**On recordings we know** ([output](results/forecast-known.txt), [table](results/known-pieces.csv)). 597 recordings opened for T-3654, brought to 8 kHz. 292 of the pieces of Virginia Canyons from March to July hold a row.

| With this measure | Change per degree | Gap at 11 °C |
|---|---:|---:|
| VAC2018-510, 2019, the same spot | −4.2% (−4.9 to −3.6) | 4.35 ms |
| VAC2019-510, 2020, 4 km away | −5.3% (−6.3 to −4.2) | 4.53 ms |
| Both | **−4.7%** (−5.3 to −4.0) | |

At other places, without this caller, 4 of 158 pieces hold a row.

**Why these two numbers.** For the change we take both recorders together, because the two do not differ clearly, and it is the number we already gave. −4.2% at the same spot would lead to the same verdicts. For the level we take the same spot, because there the two do differ. It is the mean over its pieces of the logarithm of the gap, less −4.7% times the degrees above 11.

## The test of the change

The time of a piece is its start plus 148.5 s. A night runs from noon to noon UTC, 0 is the first night with a row. The temperature is drawn as a straight line between the readings before and after.

1. The logarithm of the gap against the temperature, by least squares over the pieces, all with the same weight. First we take out of both a level, a line for the hour since noon UTC, and a line and a square for the night. Interval: slope ± 1.96 standard errors, from what is left over, summed in blocks of 7 nights, its square times m / (m − 1) for m blocks. A block can begin on 7 different nights, we take the middle one of the 7 errors.
2. The same with one level for every 14 nights in place of the line and square for the night. The levels can begin on 14 different nights. We take the middle slope and the middle half width, each the mean of the two middle ones.
3. Step 1 with the temperature moved by whole days, 7 or more to either side, wherever its record still covers all pieces with a row. We compare correlations. There are about 70 such moves, neighbouring ones much alike.

**It follows** if the intervals of 1 and 2 lie below 0 and fewer than 5% of the wrong dates give a correlation as low.

| Verdict | When |
|---|---|
| **The forecast holds** | it follows, and the slope of step 1 is −2.3% or steeper |
| It follows, but less than foretold | it follows, and the slope is weaker than −2.3% |
| **The forecast fails** | it does not follow, and the interval of step 1 lies above −2.3% |
| Unclear | everything else |

−2.3% is half of what we foretell. On the page of T-3830 we had first written, in a version that was never published, that less than 3% is a failure. That was before we had tried the measure.

**No verdict** on change or level with fewer than 20 nights or 60 pieces with a row.

## The test of the level

For each night the mean over its pieces of the logarithm of the gap, less the forecast 4.35 ms × exp(−0.047 × (temperature − 11)). Nothing is fitted to the new data.

**The level holds** if the mean over the nights is within ±4.5% and the forecast misses the nights by less (root of the mean square) than a forecast without temperature, 4.21 ms for every night, the mean of the same spot in 2019. Otherwise **it does not hold**. The two known recorders lie 4% apart, so ±4.5% asks for no more than that.

## Can it see the effect?

We made up gaps for the real hours and the real temperatures of that summer, with the scatter of the known pieces: 2.8% inside a night, 1.5% from night to night, two thirds of it left on the next nights. 1,000 trials each ([output](results/forecast-power.txt)).

| True change per degree | A row in 5% of the pieces | in 20% | in 20%, scatter × 1.5 |
|---|---|---|---|
| none | fails 95%, holds 0% | fails 97%, holds 0% | fails 93%, holds 0% |
| −1.0% | fails 52%, less than foretold 33%, holds 3% | less than foretold 67%, fails 32%, holds 0% | fails 51%, less than foretold 39%, holds 2% |
| −2.3% | holds 50% | holds 48% | holds 51% |
| −3.5% | holds 96% | holds 100% | holds 96% |
| −4.7% | holds 100% | holds 100% | holds 100% |

With no change at all the rule says "it follows" by chance in 3 to 4%, nearly always as "less than foretold". The night to night scatter comes from two springs. If that summer was much more uneven, the numbers are worse.

## What the answers would mean

| Change | Level | Reading |
|---|---|---|
| holds | holds | The temperature foretells the gap of clicks nobody had measured. The caller of the summer behaves like that of the spring at the same spot. |
| holds | does not | The gap follows the water, but the callers of the summer have another gap at the same temperature: other animals, larger or smaller, or another kind. Then the gap alone cannot serve as a mark of the caller. |
| fails | holds | The gap of the summer lies where that of the spring does, but does not move with the water. Then the link of the spring came from something else that changed with the temperature. |
| fails | does not | The link of the spring does not carry over to this summer. |

- **"Less than foretold"** means a weaker link than in the springs. We then say so and do not call the forecast right.
- **None of this names the animal.** And if animals with a shorter gap come whenever the water is warm, both forecasts can hold without any muscle in it. For that, one animal must be followed through one night. Here it cannot be done: the directions of VAC2018-506 are lost from 26 June 2018 on.

## Order

1. This plan, the program, the two tables and their outputs are public.
2. `forecast.py hear` measures the pieces once, `forecast.py score` gives the verdicts.
3. A second program, written by another agent from this text alone, measures and counts again.
4. A change after step 1 is written below with its date and reason. A rule changed after step 2 changes no verdict.

```sh
python3 forecast.py known SOUND     # results/forecast-known.txt, known-pieces.csv
python3 forecast.py water           # VAC2018-506-floor.csv, 3 minutes
python3 forecast.py power           # results/forecast-power.txt, 5 minutes
python3 forecast.py hear PIECES     # after this plan is public
python3 forecast.py score
```

`SOUND` holds the recordings opened for T-3654, `PIECES` the pieces of the summer plan, both as `RECORDER.TIME.flac`. Needs numpy, scipy, numba and soundfile, and `summer.py` of the [summer plan](../virginia-summer/summer.py).
