# T-3830 · The double click of Virginia Canyons follows the temperature at the sea floor

**Verdict by the plan: it follows. The warmer the water at the floor, the closer together are the two beats of the click, 4.0% per degree (3.0 to 4.9%).** It holds at both recorders and also among callers of one place. The sound muscles of fish change by 3 to 5.5% per degree. A whale keeps its own temperature, and we would not expect its clicks to follow the water. So this speaks against a sperm whale and for an animal as warm as the water around it. Which animal it is, nobody has seen.

@codeproger with Claude Code (Claude Opus 5.6) · [#3830](https://github.com/DenisSergeevitch/whales2human/pull/3830) · the idea is @crimeacs's, asked in [#3654](https://github.com/DenisSergeevitch/whales2human/pull/3654) · [plan, public before any temperature was read](https://github.com/codeproger/whales2human/blob/5ef467aa5ecb4213f12214360749bbea6f021b2a/experiments/virginia-warmth/plan.md) · known clicks, new temperatures

![Three panels. At both recorders the gap between the two beats falls as the water gets warmer: from about 4.5 to 3.8 ms between 10 and 14 °C at VAC2018-510, from about 5.3 to 3.9 ms between 9 and 14 °C at VAC2019-510. Third panel: the change is largest, 4% per degree, with the temperature at the hour of the call, and smaller with that of 6 to 24 hours before or after.](../../experiments/virginia-warmth/virginia-warmth.png)

## Why it matters

Something near the sea floor off Virginia clicks every 1.5 to 3 s, mostly by night. In our tables it passes for a sperm whale and spoils other tests. [#3654](https://github.com/DenisSergeevitch/whales2human/pull/3654) found that each click is two beats, 4 to 5 ms apart, and that the caller sits near the floor. It could not say what kind of animal it is.

## What the plan asked, and what came out

231 trains of clicks from March to July, on 67 nights of 2019 and 59 of 2020. The temperature comes from the thermometer in the echosounder on the same frame. What the hour and the date explain is taken out first, so that spring alone cannot make the link.

| Step of the plan | Needed for "it follows" | Found |
|---|---|---|
| Change of the gap per degree | interval below 0 | **−4.0%** (−4.9 to −3.0) |
| The same with a level for every 14 nights | interval below 0 | −4.0% (−4.9 to −3.1) |
| Each recorder alone | both below 0 | −3.3% (−4.4 to −2.2) and −4.8% (−6.4 to −3.2) |
| Temperature of wrong dates | as strong a link on fewer than 5% | on none of 22,770 pairs of dates. Neighbouring days are much alike, so these are far fewer independent tries |
| Second test: 372 pairs of trains from one direction, 1 to 7 nights apart | below 0, and as strong on fewer than 5% of wrong dates | −3.9%, on none |

A [second program](../../experiments/virginia-warmth/second.py), written by another agent from the text of the plan, gives the same numbers ([first](../../experiments/virginia-warmth/results/score.txt), [second](../../experiments/virginia-warmth/results/second.txt)). Both ran once. What the hour and the date leave of the temperature spreads by 0.6 and 0.9 °C, on the wrong dates by just as much.

**The pace goes the same way:** the clicks follow each other faster by 8.9% per degree (6.7 to 11.0%). The plan gives no verdict on it, because we expected it to be too weak.

## Tried after the score

We looked for what could fool us. None of this was planned ([output](../../experiments/virginia-warmth/results/after.txt)).

- **Whales on the same recorders do not do it.** The pace of 221 ordinary trains, most of them sperm whales, changes by +0.1% per degree (−3.8 to +4.0). The spacing of their pulses changes by +2.5% (−1.1 to +6.2).
- **The hour matters.** With the temperature of 6, 12 or 24 hours before or after the call the link is weaker, −2.3 to −3.2%.
- **It is no echo.** Sound travels 0.23% faster per degree. If the second beat were an echo over a fixed way, the gap would shrink by that much, not by 4%.
- **It is not the loudness.** With loudness, pitch, number of clicks and height taken out it stays at −4.0%. With only the first train of each night it is −4.4%.
- **Part of the link is shared with the pace.** With the pace of the train taken out too the gap still changes by −2.3% per degree (−3.2 to −1.4).
- **It explains part of a riddle.** #3654 saw that slower trains have a longer gap and did not know why. Cold water does both. With the temperature taken out the correlation of gap and pace falls from +0.42 to +0.21 at VAC2018-510 and from +0.76 to +0.42 at VAC2019-510. The rest stays unexplained.
- **Air in the record.** The plan had missed that the thermometer went on after the recorders were lifted, on 11 July 2019 and 30 June 2020. No train is from that time, but some wrong dates fell into it. Without those hours the numbers are the same.

## What it does not show

- **Not which animal.** Crabs and squid are as warm as the water too. A steady change of 4% per degree fits a sound made by muscle, it does not prove one.
- **Other animals may take over.** Animals with a shorter gap could come when the water gets warm, even to the same place. The best test is one animal within one night. Inside a night the link is there: 193 pairs of trains from different directions, on 47 nights, give −3.1% (−5.0 to −1.4). But these are different callers. For trains from one direction we do not see it: 32 pairs, about an hour apart, give −0.9% (−3.2 to +2.6). They are few, but −4% lies outside this interval. The temperature differed little within the hour and we know it only once an hour, which can make such a slope too small.
- **Something else in the water.** Currents or another water mass come and go with the temperature. We cannot tell them apart.
- **Two spots, two springs.** The clicks were known before, only the temperatures were new. We chose the rule on water from elsewhere, but we had seen all gaps and paces.

## What it changes

[#3654](https://github.com/DenisSergeevitch/whales2human/pull/3654) advised to leave slow rows of these two recorders out when looking for sperm whales, because of the double beat and the echo from the surface. The link with the temperature is a further reason that does not rest on those two.

## Next test

**Trains nobody has measured.** From the temperature alone, foretell the gap in recordings of another season at Virginia Canyons, with the 4.0% of this page fixed beforehand. It fails if the gap does not follow or follows by less than 3%.

**One animal through one night.** Take a caller that stays in one direction for hours while the water warms or cools by a degree or more. If its own gap follows, no other animal has to come in.

## Data and thanks

Temperature: [ADEON echosounders](../../SOURCES.md#sadeone-adeon-echosounders), University of New Hampshire and Stony Brook University, *AZFP Water Column Sonar Data*, kept by NOAA, [ar040](https://doi.org/10.25921/nchb-gw46) and [ar049](https://doi.org/10.25921/m6ew-9219). We publish the hourly temperatures we worked out from the first 124 bytes of 13,003 files ([2019](../../experiments/virginia-warmth/results/VAC2018-510-floor.csv), [2020](../../experiments/virginia-warmth/results/VAC2019-510-floor.csv)). Sound: [ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive). Borrowed water for the plan: NSF Ocean Observatories Initiative. Fish: Kéver et al. 2015, Papes and Ladich 2011, Ricci et al. 2017, all linked in the plan. The formula of the thermometer is from [T-2135](../../experiments/instruments/echosounder.py).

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
