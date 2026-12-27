# T-3830 · The double click of Virginia Canyons follows the temperature at the sea floor

**Verdict by the plan: it follows. The warmer the water at the floor, the closer together are the two beats of the click, 4.7% per degree (3.9 to 5.5%).** It holds at both recorders and also among callers of one place. The sound muscles of fish change by 3 to 5.5% per degree. A whale keeps its own temperature, and we would not expect its clicks to follow the water. So this speaks against a sperm whale and for an animal as warm as the water around it, unless other animals take over the same places when the water gets warmer. Which animal it is, nobody has seen.

@codeproger with Claude Code (Claude Opus 5.6) · [#3830](https://github.com/DenisSergeevitch/whales2human/pull/3830) · the idea is @crimeacs's, asked in [#3654](https://github.com/DenisSergeevitch/whales2human/pull/3654) · [plan, public before any temperature was read](https://github.com/codeproger/whales2human/blob/5ef467aa5ecb4213f12214360749bbea6f021b2a/experiments/virginia-warmth/plan.md) · known clicks, new temperatures

![Three panels. At both recorders the gap between the two beats falls as the water gets warmer: from about 4.7 to 3.8 ms between 10 and 14 °C at VAC2018-510, from about 5.3 to 3.9 ms between 9 and 14 °C at VAC2019-510. Third panel: the change is largest, 4.7% per degree, with the temperature at the time of the call, and about 3% with that of 6 to 24 hours before or after.](../../experiments/virginia-warmth/virginia-warmth.png)

## Why it matters

Something near the sea floor off Virginia clicks every 1.5 to 3 s, mostly by night. In our tables it passes for a sperm whale and spoils other tests. [#3654](https://github.com/DenisSergeevitch/whales2human/pull/3654) found that each click is two beats, 4 to 5 ms apart, and that the caller sits near the floor. It could not say what kind of animal it is.

## What the plan asked, and what came out

231 trains of clicks from March to July, on 67 nights of 2019 and 59 of 2020. The temperature comes from the thermometer in the echosounder on the same frame. What the hour and the date explain is taken out first, so that spring alone cannot make the link.

| Step of the plan | Needed for "it follows" | Found |
|---|---|---|
| Change of the gap per degree | interval below 0 | **−4.7%** (−5.5 to −3.9) |
| The same with a level for every 14 nights | interval below 0 | −4.8% (−5.6 to −4.0) |
| Each recorder alone | both below 0 | −4.1% (−5.0 to −3.2) and −5.3% (−6.7 to −4.0) |
| Temperature of wrong dates | as strong a link on fewer than 5% | on none of 22,770 pairs of dates. Neighbouring days are much alike, so these are far fewer independent tries |
| Second test: 372 pairs of trains from one direction, 1 to 7 nights apart | below 0, and as strong on fewer than 5% of wrong dates | −4.4%, on none |

**These numbers are corrected.** The thermometer reads at minute 47 of each hour, and our programs had put it at the full hour. An independent agent, asked to break this page, found it. The first count gave −4.0% (−4.9 to −3.0) and the same verdict ([first outputs](../../experiments/virginia-warmth/results/score-full-hour.txt), [what was changed](../../experiments/virginia-warmth/plan.md#correction-27-december-2026-after-the-score)). The rule stayed as it was.

A [second program](../../experiments/virginia-warmth/second.py), written by another agent from the text of the plan, gives the same numbers ([first](../../experiments/virginia-warmth/results/score.txt), [second](../../experiments/virginia-warmth/results/second.txt)). It could not catch the wrong minute, because it reads the same table of temperatures. What the hour and the date leave of the temperature spreads by 0.6 and 0.9 °C, on the wrong dates by just as much.

**The pace goes the same way:** the clicks follow each other faster by 9.8% per degree (7.8 to 11.7%). The plan gives no verdict on it, because we expected it to be too weak.

## Tried after the score

We looked for what could fool us. None of this was planned ([output](../../experiments/virginia-warmth/results/after.txt)).

- **Slow trains outside the test do it too.** All 231 trains of the test were picked for their double beat. The tables hold 532 more slow trains of the same months, which the test did not use. Their pace changes by −10.9% per degree (−12.3 to −9.5). They share nights with the test, and perhaps callers.
- **Whales on the same recorders do not.** The pace of 221 ordinary trains, most of them sperm whales, changes by +0.8% per degree (−3.4 to +4.9). The spacing of their pulses goes the other way, if at all: +3.3% (+0.1 to +6.5).
- **The time matters.** The link is strongest with the temperature at the time of the call. An hour before or after it is −4.2 and −3.7%, 6 to 24 hours away about −3%.
- **It is no echo.** Sound travels 0.23% faster per degree. If the second beat were an echo over a fixed way, the gap would shrink by that much, not by 4.7%.
- **It is not the loudness.** With loudness, pitch, number of clicks and height taken out it stays at −4.7%. With only the first train of each night it is −4.9%.
- **From one night to the next it is weaker:** −3.7% (−5.1 to −2.2), 89 pairs of neighbouring nights.
- **Part of the link is shared with the pace.** With the pace of the train taken out too the gap still changes by −3.6% per degree (−4.8 to −2.4).
- **It explains most of a riddle.** #3654 saw that slower trains have a longer gap and did not know why. Both go with cold water. With the temperature taken out the correlation of gap and pace falls from +0.42 to +0.10 at VAC2018-510 and from +0.76 to +0.23 at VAC2019-510.
- **Air in the record.** The plan had missed that the thermometer went on after the recorders were lifted, on 11 July 2019 and 30 June 2020. No train is from that time, but some wrong dates fell into it. Without those hours the numbers are the same.

## What it does not show

- **Not which animal.** Crabs and squid are as warm as the water too. A change of 4.7% per degree fits a sound made by muscle, it does not prove one.
- **Other animals may take over.** Animals with a shorter gap could come when the water gets warm, even to the same place. The best test is one animal within one night, and we have too few cases for it: 32 pairs of trains from one direction, about an hour apart, give −2.6% (−5.1 to +0.7). This fits the whole link and also no link. Trains from different directions in one night give −4.4% (−6.9 to −2.6, 193 pairs on 47 nights), but those are different callers.
- **Something else in the water.** Currents or another water mass come and go with the temperature. We cannot tell them apart.
- **Two spots, two springs.** The clicks were known before, only the temperatures were new. We chose the rule on water from elsewhere, but we had seen all gaps and paces.

## What it changes

[#3654](https://github.com/DenisSergeevitch/whales2human/pull/3654) advised to leave slow rows of these two recorders out when looking for sperm whales, because of the double beat and the echo from the surface. The pace of the 532 slow trains outside the test, which were not picked for a double beat, is a further reason.

## Next test

**Clicks nobody has measured.** Foretell the gap from the temperature alone in the summer of 2018, at the recorder VAC2018-506 of the same site, with the change per degree and the gap at 11 °C fixed beforehand. It is being planned under this number. No gap of that summer has been looked at.

**One animal through one night.** Take a caller that stays in one direction for hours while the water warms or cools by a degree or more. If its own gap follows, no other animal has to come in.

## Data and thanks

Temperature: [ADEON echosounders](../../SOURCES.md#sadeone-adeon-echosounders), University of New Hampshire and Stony Brook University, *AZFP Water Column Sonar Data*, kept by NOAA, [ar040](https://doi.org/10.25921/nchb-gw46) and [ar049](https://doi.org/10.25921/m6ew-9219). We publish the hourly temperatures we worked out from the first 124 bytes of 13,003 files ([2019](../../experiments/virginia-warmth/results/VAC2018-510-floor.csv), [2020](../../experiments/virginia-warmth/results/VAC2019-510-floor.csv)). `hour` is the hour of the file in UTC, `minute` the minute of its first ping, 47 in all but three files. Sound: [ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive). Borrowed water for the plan: NSF Ocean Observatories Initiative. Fish: Kéver et al. 2015, Papes and Ladich 2011, Ricci et al. 2017, all linked in the plan. The formula of the thermometer is from [T-2135](../../experiments/instruments/echosounder.py).

## Replay

```sh
cd experiments/virginia-warmth
python3 warmth.py read OUT                 # 8 minutes, or use results/
python3 warmth.py score TRAINS results     # results/score.txt
python3 second.py TRAINS results           # results/second.txt
python3 after.py TRAINS results            # results/after.txt
python3 after.py TRAINS results virginia-warmth.png
```

`TRAINS` is the folder [`results` of T-3654](https://github.com/codeproger/whales2human/tree/5ebd77f29bbbdd277fecef6c0a768eace6be0dd4/experiments/virginia-ticks/results). Python 3 with numpy, the figure needs matplotlib.
