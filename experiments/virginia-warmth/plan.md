# Plan: does the double click of Virginia Canyons follow the temperature at the sea floor?

Written on 27 December 2026, before any temperature of these two recorders was looked at. The idea is @crimeacs's, under [T-3654](https://github.com/DenisSergeevitch/whales2human/pull/3654).

## Why

Off Virginia something on or near the sea floor clicks every 1.5 to 3 s, mostly by night. Each click is two beats, 4 to 5 ms apart. Nobody has seen the caller. In our tables of clicks it passes for a sperm whale and spoils other tests.

The body of a fish, a crab or a squid is as warm as the water. Its muscles work faster when the water gets warmer. A whale keeps its own temperature. So we ask: **do the two beats move closer together when the water at the floor is warmer?**

## What is known about fish

| Sound | Change of the period per degree | From |
|---|---:|---|
| Cusk-eel *Ophidion rochei*, females, one beat to the next | −4.6% | slope −0.020 in log10, 13.5 to 25 °C, 81 sounds in the sea ([Kéver et al. 2015](https://doi.org/10.1111/jfb.12730)) |
| The same, males, short and long period | −3.7% and −3.0% | slopes −0.016 and −0.013, 44 sounds |
| Catfish *Platydoras armatulus*, drumming | −4.1% | 14.4 ms at 22 °C, 10.4 ms at 30 °C, in a tank ([Papes and Ladich 2011](https://doi.org/10.1371/journal.pone.0026479)) |
| Toadfish *Opsanus tau*, tone of the call | about −5.5% | 11 Hz per degree at about 200 Hz, in the sea ([Ricci et al. 2017](https://doi.org/10.1371/journal.pone.0182757)) |

So we expect −3.0 to −5.5% per degree. The females of the cusk-eel come closest to our sound: their line gives 5.5 ms from beat to beat at 13.5 °C.

**This need not hold for our caller.** It holds for beats that are each one pull of a muscle. The length of a single beat did not change with temperature in the cusk-eel, and the number of calls did not in the toadfish. If our two beats come from one pull, or from something that swings by itself, the gap may stay the same in a fish too.

## Data

- **Clicks:** the double trains of T-3654 as published at [`5ebd77f29b`](https://github.com/codeproger/whales2human/tree/5ebd77f29bbbdd277fecef6c0a768eace6be0dd4/experiments/virginia-ticks/results), columns `twin_ms` (gap) and `interval` (pace). From March to July these are 112 trains on 67 nights at VAC2018-510 (2019) and 119 on 59 nights at VAC2019-510 (2020). 7 trains stay out, 6 from October 2019 and 1 from February 2020.
- **Temperature:** the thermometer in the echosounder on the same frame ([SADEONE](../../SOURCES.md#sadeone-adeon-echosounders)), one file an hour, 13,003 files. Whole they are 44.5 GB. We read only the first 124 bytes of each, 1.6 MB in all, with the formula of [T-2135](../instruments/echosounder.py). All hours with a double train have a file. The temperature at a train is drawn as a straight line between the two hours around it.

**What we have seen.** The gaps, the paces and their dates, and that gap and pace go together. No temperature. `warmth.py check` read 20 files and printed only that they can be read, carry the right hour and give 0 to 30 °C. T-2135 made a table with temperatures of other hours, we read its first line with the names of the columns.

## The test

1. Per recorder, the logarithm of the gap against the temperature. First we take out what the hour of the night and the date explain: a straight line for the hour, a curve (line and square) for the date. The recorders are never compared with each other.
2. One slope for both, each weighted by its scatter. Interval: blocks of 7 nights drawn again 2,000 times, slope ± 1.96 standard errors.
3. The same with a level of its own for every 14 nights in place of the curve.
4. The same with wrong dates: the temperature moved by 7 days or more, wherever the record still covers the trains.

| Verdict | When |
|---|---|
| **It follows, as strongly as the sounds of fish** | both intervals, of 2 and of 3, lie below 0, fewer than 5% of the wrong dates give a slope as low, and the interval of 2 reaches into −3.0 to −5.5% |
| It follows, but weaker or stronger | the same, but the interval misses −3.0 to −5.5% |
| **It does not follow as the sounds of fish do** | the interval of 2 includes 0 or lies above it, and all of it lies above −3.0% |
| Unclear | everything else |

**Second test, only for a yes: the same place.** Different animals may call in warmer water, and then the gap changes without any muscle. T-3654 found that callers come back to the same directions. So we take all pairs of trains from one direction (within 5°), 1 to 7 nights apart, 372 pairs, and set the difference of the gap against the difference of the temperature. "Also at the same place" needs an interval below 0 and a slope below −1.2% per degree. By chance the slope stays within 1.1% in 95 of 100 trials. Without it a yes reads "the gap follows the water, perhaps because other animals call".

## Can it see the effect?

We tried the whole rule on the real gaps with water from elsewhere: two moorings on the same slope off North Carolina, 130 to 150 km south, at 212 and 257 m, April to November of 2024 and 2025 ([OOI Pioneer Array](https://erddap.dataexplorer.oceanobservatories.org/erddap/tabledap/ooi-cp14nepm-wfp01-03-ctdpfk000.html)). Their temperature mostly spreads by 0.5 to 1.2 °C inside a month (standard deviation). In case the water off Virginia is calmer, also with 0.6 of that spread. 2,000 trials each ([output](power.txt)). The blocks, the 14 nights and the wrong dates were settled on this borrowed water: a first rule with blocks of 5 nights and water from an ocean model said yes too often.

| Planted change per degree | Follows, as strongly as fish | with 0.6 of the spread |
|---|---:|---:|
| none | 0%, and 1% "weaker" | 2% |
| −3.0%, the weakest in the table | 94% | 74% |
| −4.0% | 100% | 94% |
| −5.5% | 96%, the rest "stronger" | 97% |

With nothing planted it says "does not follow" in 96% and 84%.

**The pace is too weak for a verdict.** It scatters more, and a change of −3% would be seen in 43% of trials. We also know of no fish whose slow rhythm of 1.5 to 3 s was measured against temperature. We tell the pace beside the test.

## Told beside it

Each recorder alone, the pace by the same steps, the pairs of one place for the pace, and the spread of the temperature that was left. If less than 0.4 °C is left at both recorders, the water was calmer than in our trials, and "does not follow" becomes "unclear".

## What an answer would mean

- **It follows, also at the same place:** the caller is as warm as the water. This speaks against a whale. It does not say fish: crabs and squid are as warm as the water too.
- **It does not follow:** the gap is not timed by a muscle at the temperature of the water. This is no proof of a whale, see above.
- What moves with the temperature within days, such as currents or another water mass, cannot be told from the temperature itself.

## Replay

```sh
python3 warmth.py water WATER            # 21 s
python3 warmth.py power TRAINS WATER     # power.txt, a minute and a half
python3 warmth.py check                  # yes or no, no value
python3 warmth.py read OUT               # after this plan is public
python3 warmth.py score TRAINS OUT
```

Python 3 with numpy. `TRAINS` is a folder with `virginia-measured.csv`, `listed-measured.csv` and `fresh-measured.csv` of T-3654, the other two are empty folders outside the repository.
