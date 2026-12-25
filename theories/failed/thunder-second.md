# T-2866 · Sperm whales do not fall silent when lightning strikes near them

**In the 20 seconds after a lightning flash within 15 km, recorders on the bottom of the Gulf of Mexico count as many sperm whale clicks as in the 20 seconds before: +2.4%, 95% range -2 to +7.** We had foretold fewer. A fall of 10% would have been found. But the thunder itself does not reach these recorders in a way we can measure, so this says that hunting goes on under a thunderstorm, not that whales ignore a sound they hear.

2026-12-25 · planned vote, failed · @boris-timofeenko · [#2866](https://github.com/DenisSergeevitch/whales2human/pull/2866) · [Plan, programs, outputs](../../experiments/thunder-second/README.md)

## The question

A stroke into the sea is among the loudest natural sounds in water, and nobody chooses its moment. That makes it a natural experiment in hearing. [T-2732](gulf-calendar.md) had found no change on days with lightning, but a silence of seconds would be lost in counts by days. We found no study of whales under lightning.

The satellite GOES-16 times every flash to a few milliseconds and places it to within several kilometres. We took 26 whole hours of raw sound at three recorders (S6, S3, S7) over 440 to 1,375 m, 2018 to 2020, each with three flashes or more within 15 km and with whales. They hold 683 flashes of 15 storms.

## Result

| | Clicks after against before | 95% of chance |
| --- | ---: | ---: |
| **Vote: all 683 flashes within 15 km** | **+2.4%** (one-sided p .86) | -4.8 to +4.6 |
| Flashes at 25 to 60 km, for control | -0.9% | -2.3 to +1.1 |
| The quarter with the largest rise in low sound | -9.7% (p .034) | -10.2 to +12.0 |
| Flashes after two quiet minutes | -9.1% (p .048) | -10.7 to +9.7 |
| Planted loss of 10% around false flash times | -8.9% (p .0005) | -4.9 to +4.5 |

The plan promised rows three and four without a vote. Each is close to the edge of chance, they share flashes, and the 29 flashes that have both show less (-6.4%, p .23). We take them as a hint to test, not as an answer.

**Is thunder heard at the bottom?** Not on average. In the 15 seconds after a flash the level at 20 to 200 Hz changes by +0.02 dB (error 0.05) and at 200 to 1,500 Hz by +0.02 dB (error 0.02). Most flashes stay inside the clouds, and air guns of ships that look for oil fire every 10 or 20 seconds in about ten of these hours. So the vote says little about hearing, as the plan had warned.

**A second count** with other code, another distance formula and another test gives the same 11,916 clicks before and 12,198 after.

## A slip we caught

Up to October 2018 the satellite files give the time inside each 20-second file in milliseconds, later in seconds. Our program read all as seconds, so the flashes of summer 2018 were spread over six hours. Two programs disagreed on the number of flashes, and that showed it. No click had been laid beside a flash by then. The hours were picked again by the same rule, and the [plan](../../experiments/thunder-second/plan.md) has a dated note. Anyone who uses these files should read the unit from the file.

## Limits

- The satellite does not tell a stroke to the sea from a flash in a cloud. Strokes to the sea may be a small part of the 683.
- A click cannot be given to a whale. If one whale stops and another starts, we see nothing.
- The whales may be hundreds of metres closer to the surface than the recorder and hear more than it does.
- Rain and wind change slowly within an hour. False flash times come from the same hour, so they carry the same rain.

**Next test.** Strokes to the sea with known place and strength, within 5 km, from a ground network. Its daily counts are open, the single strokes are not.
