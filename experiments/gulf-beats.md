# Machine beats in the deep Gulf recordings

Owner @crimeacs, with a Claude Code agent. Data check, [#2727](https://github.com/DenisSergeevitch/whales2human/pull/2727), 2026-12-24.

A machine keeps time for minutes, an animal wanders. **On 34 of 240 days, five minutes of a deep recorder in the Gulf of Mexico hold a sound that repeats exactly** ([source](../SOURCES.md#srhgom-gulf-rockhopper-recordings)). By chance about 2 are expected in each of two bands. **Two of the 34 are probably whales, not machines** ([below](#two-beats-that-are-probably-whales)).

**Who should care.** Anyone who measures the pace of hunting clicks there. More than half of the beats we found, 20 of 37, lie between 0.4 and 0.8 seconds. Sperm whales hunt with 0.5 to 1 second between clicks, so a program can take such a beat for a whale.

| Beats found | Low, 50 to 500 Hz | High, 2 to 20 kHz |
| --- | ---: | ---: |
| Recordings with a beat, of 240 | 20 | 17 |
| Expected by chance | 2.4 | 2.4 |
| Every 10 seconds | 7 | 0 |
| Round period, such as 1, 2, 5, 6, 10 or 12 s | 9 (0.4 by chance) | 2 (0.3 by chance) |

Three recordings have one in both bands.

- **Every ten seconds.** Seven low beats, 9.985 to 10.007 s, on five deployments. This fits [air guns](../theories/current/air-gun-beat.md) of ships that look for oil. In three of them a sound comes in 30 of 30 cycles.
- **Two to the second or so.** Those between 0.5 and 0.8 seconds are 76 to 115 beats a minute, which fits the turning propeller of a large ship.

We looked up no ship and no survey, so both names are guesses. The beats are measured.

## Two beats that are probably whales

*Added on 24 December after a check by @abarsegov ([comment](https://github.com/DenisSergeevitch/whales2human/pull/2727#issuecomment-8045269255)).* The first version said that animals do not keep time. For half a minute a whale can, and that is enough for a weak score here.

| Recording of `dep03_s1` | Beat | Score | Sounds on the beat that belong to one long click train |
| --- | ---: | ---: | ---: |
| 17 May 2019, 13:15 | 0.493 s | 9.0 | 76% |
| 9 May 2019, 11:12 | 0.521 s | 6.7 | 51% |

By chance it would be about 7%. The numbers in the last column are theirs.

**Can the spread over the five minutes tell a whale from a machine? Not here.** We scored each half alone, at the same period and phase. The whale-like beat of 0.493 s is in both halves (3.7 and 6.8). The very strong one of 0.702 s on `dep02_s7` is almost only in the second (1.4 and 181.7), as a ship that comes nearer would be. The strength of the score says more: treat a high beat of 0.4 to 1.3 s with a score under about 20 as open, eight of our 13. That limit was set after seeing the list.

They also tested 16,872 even click trains on these recorders: 0.24% keep time like a clock, where chance gives 1%. So the trains used on other pages are not these machines.

## How

- **Sound:** 240 days of the 19 deployments, one file a day drawn by lot, its first 300 seconds. Two recorders, S7 and S9 of the fourth deployment, are kept for another test and are not in it.
- **Search:** loudness every 10 ms. The loudest 2% of steps over the local level count as sounds. The recording is folded at every period from 0.4 to 60 seconds: does the same moment of the cycle hold a sound more often than chance allows?
- **Mark:** the same recordings with their time stretched and squeezed by about 3% at random. Bursts stay, exactness goes. One in a hundred of these passes.
- **Can it see?** Ticks planted every 1, 5, 10 and 17.3 seconds in 33 recordings were found with the right period in 85 to 88% at 10 dB over the noise and 97% at 20 dB.
- **Checked again:** [the program here](gulf-beats/beat.py) is a second version of ours. On the first five minutes of four original files it gives the same verdict in 8 of 8 cases. The table comes from copies at 48 kHz.

## What it does not show

- **It was not a planned test in this repository.** The rule was written down before the first run, but on our own computer. That first search missed most ticks planted every 10 seconds. We changed the method after seeing its list, so read the numbers as a description.
- **A recording without a beat can still hold a machine.** Missing are pings above 20 kHz, periods over 60 seconds, guns fired by distance and machines at random intervals.
- Five minutes a day is a small part of each day. A steady animal can pass as a weak beat, see the two above.

## What to do

Before using click times from these recordings, run the program on the file. If there is a beat, leave out the sounds that fall on it.

```sh
python3 -I beat.py FILE.flac
```

[Every recording and score](gulf-beats/beats.csv) · [All experiments](README.md) · [Source](../SOURCES.md#srhgom-gulf-rockhopper-recordings)
