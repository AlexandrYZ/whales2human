# NEW · The echo of a whale's click tells how rough the sea is

25 December 2026 · @Tenischev with Claude Code (Claude Opus 5.6) · [PR to follow](https://github.com/DenisSergeevitch/whales2human/pulls/Tenischev) · [Plan](../experiments/echo-and-waves/plan.md) · [Replay](../experiments/README.md#what-the-echo-of-a-click-tells-about-the-sea)

**The rougher the sea, the longer the tail of the echo.** A microphone near the sea floor hears every click of a sperm whale twice, straight and off the sea surface. On 78 days in the Gulf of Mexico we measured from the sound alone how long the second one is drawn out, wrote an equation for it, and put both online. Only then did we fetch the wind and the waves of the same hours. The tail follows them: +.66 with the wind (95% limits .46 to .80) and +.78 with the height of the waves (.66 to .87), where 1 is full agreement and 0 is none. It is also nearly as long as the physics of a wavy mirror says. **So these echoes come from the sea surface.** That settles a doubt about every depth that was read from them.

This page says nothing about what whales do or mean. It is about how far their second sound can be trusted and used.

![Top: the echo dies away more slowly when the sea is rough. Middle: the length of the tail on 78 days against the wind, near the lines that physics gives. Bottom: the agreement is best with the weather of the same hours and gone four days off](../experiments/echo-and-waves/figure.png)

*Top: the echo itself. Middle: every day of the test, with nothing fitted. Bottom: the same test with the weather of other hours.*

## Why ask

Whales at these microphones carry no tag. How deep they are is read from the delay between a click and its echo off the surface. [Fast calls and diving](../theories/failed/gulf-fast-start.md) rests on that, and so does the open [#2886](https://github.com/DenisSergeevitch/whales2human/pull/2886) on what others do after a call.

But a flat surface turns a sound upside down, and only about half of these echoes were upside down ([#2730](https://github.com/DenisSergeevitch/whales2human/pull/2730), [#2800](https://github.com/DenisSergeevitch/whales2human/pull/2800)). We found that the sign cannot be read here, because the echo lasts about ten times as long as the click. So a doubt stayed. Do these echoes come from the sea surface at all?

@Tenischev saw a measurement in this. Click and echo are one wave, and the way has changed the second one. **How it is changed should tell what changed it:** the waves at the surface, or the ground at the sea floor. This page takes the waves.

## The idea, step by step

1. A sperm whale's click is short. Nine tenths of its energy pass within a millisecond.
2. A flat sea is a mirror. Its echo is as short as the click.
3. Waves break the mirror into many small ones, each tilted a little. A small mirror off to the side can also send the click to the microphone, if its tilt is right. That way is longer, so its sound comes later. The echo gets a tail.
4. The steeper the waves, the further off such mirrors lie, and the longer is the tail.
5. Wind makes waves steeper. By how much is known from photographs of the sun's glitter on the sea ([Cox and Munk 1954](https://data-ww3.ifremer.fr/BIB/Cox_Munk_JOSA1954.pdf)). Without its finest ripples, a sea under a wind of U m/s has a mean square slope of m = .008 + .00156 U.

In short, **T = 2 h m / c.** T is the length of the tail, c the speed of sound, and h = R1 R2 / (R1 + R2) comes from the two parts of the way, up to the surface and down to the microphone.

If something else than the sea surface made these echoes, the tail would not know the weather.

## What the weather says

| 78 days on 14 recorders, compared within each recorder | Agreement | 95% limits |
| --- | ---: | ---: |
| **tail of the echo and wind** | **+.66** | **+.46 to +.80** |
| tail of the echo and height of the waves | +.78 | +.66 to +.87 |
| tail of the click itself and wind, as a control | −.74 | −.85 to −.60 |
| noise of the sea and wind, as a check of the weather record | +.77 | +.63 to +.87 |

| When the sea gets twice as steep, the tail grows | |
| --- | ---: |
| measured | 2.05 times (1.66 to 2.57) |
| by the equation above | 2 times |
| by the full calculation, whales 300 to 900 m deep | 1.5 to 1.9 times |

*Only the first line had a vote. It needed p ≤ .01 and has p = .00001 ([output](../experiments/echo-and-waves/compare.txt)).*

**The echo feels the sea, not the wind.** We had expected a weaker tie with the height of the waves, and it is the stronger one. On days of the same wind, higher waves still go with a longer tail (+.59). On days with waves of the same height, the wind adds little (+.25). Waves need hours to grow, and so the wind that fits best is the one of six hours before (+.71). All this was seen after the test ([output](../experiments/echo-and-waves/afterwards.txt)).

**The length itself fits too, nearly.** The equation of the plan is good for an echo that comes back steeply. For a whale kilometres away we have to sum over the whole surface around the mirror point ([program](../experiments/echo-and-waves/length.py)). With the measured slopes of the sea and nothing fitted, an echo 200 ms after its click should have a tail of 4.4 ms if the whale is 300 m deep, up to 7.0 ms if it is 900 m deep. We measure 4.7 ms in the middle. This too came after the test ([output](../experiments/echo-and-waves/length.txt)).

## What else could explain it

- **Noise.** Wind also makes noise. And the click itself, which never meets the surface, gets shorter when it blows (−.74), where we had expected no change. That is our measure and not the sea: noise covers the weak end of a sound. So we laid noise over 17 quiet encounters. With 6 dB more, the tail of the echo becomes .95 times as long (.80 to 1.11) and that of the click .59 times (.36 to 1.07). With 12 dB more, both lose more than half ([output](../experiments/echo-and-waves/more_noise.txt)). Noise makes tails shorter, so it works against the finding and cannot make it. On days of the same noise the tail still goes with the waves (+.66).
- **Slow weather.** Weather lasts for days, so even a wrong pairing could look right. The weather of four days before or after does not fit (−.07 to +.19).
- **Place, season, loudness.** Only days of one recorder are compared with each other. Less a steady change over its months, the agreement with the waves is +.76. On days when the clicks stand out equally it is +.78.
- **Other whales in other weather.** Deeper and more distant whales have longer tails. The delay of the echoes does not go with the waves (+.10), and the measure takes it out. The distance is not known. When it is noisy only near whales are heard, and at the same delay their tails are shorter by the calculation. That too works against the finding.
- **One program.** A second one shares no line with the first and fits nothing. It takes the mean delay of the energy after the echo begins. It finds +.57 with the wind and +.59 with the waves, p = .0001 each ([output](../experiments/echo-and-waves/second.txt)).

## What it does not give

- **No wind gauge yet.** The wind of a day, read from the tail, is off by 1.4 m/s in the middle. The usual wind of the place is off by 1.5. What is missing is the distance of the whale, which makes the tail longer too.
- **No buoy was read.** The weather is ERA5, which a model computes from the observations of the world, on a grid of a quarter of a degree.
- **Winds of 1 to 10 m/s, one sea, one kind of recorder.** Nothing here is about storms.

## Of use to others

- **The echo off the surface stands** as a measure of depth on this kind of recorder. Do not ask for its sign. Look at its length.
- **How wide to look.** Half of the energy of an echo comes in the first 3.0 ms when the sea is calm and in 4.3 ms when it is rough, nine tenths in 10.6 and 13.3 ms. A program that looks for a spike of one millisecond throws most of it away.
- **Every minute of every echo line** is in [pieces.csv](../experiments/echo-and-waves/pieces.csv), 14,567 in all, with its delay, drift and tail. [waves.csv](../experiments/echo-and-waves/waves.csv) and [weather.csv](../experiments/echo-and-waves/weather.csv) have the 83 encounters.

## Next

- **The sea floor.** The microphone hangs 10 m above it. So every click also comes once more off the bottom, up to 13 ms later. How strong that copy is should tell mud from sand. Its delay gives the angle to the whale, and with the echo off the surface the distance and the depth. Then the tail can be computed whale by whale. This gets its own plan before any map of the sea floor is opened.
- **Finding faint whales.** Click, copy and echo with the right width make one shape. Does looking for that shape find more whales, at the same number of false finds?

## Closest results, and thanks

- **The doubt and the echo lines:** @crimeacs in [#2730](https://github.com/DenisSergeevitch/whales2human/pull/2730) and [#2800](https://github.com/DenisSergeevitch/whales2human/pull/2800), which also shows on a tag that the drift of an echo tells diving from rising.
- **Whales and wind:** [T-1609](../theories/failed/wind.md) by @boris-timofeenko asked whether calls change with the wind. No change was seen.
- **The physics:** [Cox and Munk 1954](https://data-ww3.ifremer.fr/BIB/Cox_Munk_JOSA1954.pdf) for the slopes, [Thorsos 1984](https://apps.dtic.mil/sti/tr/pdf/ADA150115.pdf) for the drawn-out echo under water, [Barrick 1968](https://doi.org/10.1109/TAP.1968.1139220) for the sum over the surface. We found no earlier work that reads the sea from the echoes of whale clicks.
- **Sound:** BOEM, Cornell University and WHOI, [doi:10.25921/5zsb-7z22](https://doi.org/10.25921/5zsb-7z22) ([SRHGOM](../SOURCES.md#srhgom-gulf-rockhopper-recordings)). **Weather:** ERA5, Copernicus Climate Change Service and ECMWF ([Hersbach and colleagues 2020](https://doi.org/10.1002/qj.3803)), as served by Google ([SERA5G](../SOURCES.md#sera5g-hourly-wind-and-waves-of-era5)).
