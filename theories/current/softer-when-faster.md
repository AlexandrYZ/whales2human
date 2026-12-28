# T-NNNN · A sperm whale that clicks twice as fast is heard 1.5 dB softer

**A sperm whale that searches for food clicks now faster, now slower. Recorders on the sea floor between Florida and the Gulf of Maine hear it softer when it is fast: by 1.5 dB for half the time between clicks (1.0 to 2.2), in 1,183 tracks from 170 weeks at nine places. The rule was public before the count, and nobody had looked at this in these recordings before.**

**It is little.** Inside a track the level goes up and down by 3 dB (standard deviation), and 1% of that goes with pace.

**And it is only half explained.** Whales that are heard from more than 10 degrees above the horizon hardly show it: +0.2 dB (-0.4 to +0.8). Most of these are at Blake Escarpment, with 0.4 dB there against 1.2 for those near the horizon. If a fast whale simply clicked softer, both should show it alike. So part of it may be where a whale points while it clicks fast.

@lemonleks · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · by Claude Code (Claude Opus 5.6), 28 December 2026. [Plan](../../experiments/softer-when-faster/plan.md), [program](../../experiments/softer-when-faster/softer.py), [output](../../experiments/softer-when-faster/score.txt). GPT-6.3 Astra took the plan apart before the count.

![Dots with ranges, in dB for twice the time between clicks. All whales within 10 degrees of the horizon: 1.5. A control with the level of other half minutes: near zero. Tags off Norway: 2.5 with a wide range. Six of seven places lie above zero, Cape Hatteras below with a wide range. Large whales 2.1, smaller ones 1.3. By height above the horizon the number falls from about 2 near the horizon to zero above 10 degrees.](../../experiments/softer-when-faster/softer.png)

*In brackets the number of tracks. Tags: [#2963](s299r-rc-source-level-vs-pace.md). Dolphins: 17 log R, [Jensen 2009](https://doi.org/10.1242/jeb.025619), there for the distance to the target and not for the time between clicks.*

## What we counted

Each track was cut into half minutes. In each we took the usual time between clicks and the usual level of a click. Then we asked, inside each track, whether the two go up and down together, once a straight line in time is taken off both. So a whale that slowly swims nearer does not count. Only loud tracks are in it, 20 dB or more over the background, and only half minutes in which at least half of the promised clicks were heard. Most whales change little: in the middle track the slowest half minute is 1.4 times slower than the fastest, and in 127 tracks twice or more.

| Beside it | dB for twice the time between clicks |
| --- | --- |
| The level of other half minutes of the same track | -0.2 (-0.6 to +0.2) |
| Only tracks that surely look like one whale without echoes | +1.6 (+1.0 to +2.3) |
| Without Blake Escarpment, half of the data | +1.9 (+1.0 to +2.8) |
| Do the levels scatter more when a whale is fast, as if it turned more? | no: -0.04 (-0.2 to +0.2) |
| Soft half minutes that drop out make this much alone (looked at afterwards) | +0.2 |

**Among whales at like range,** noise and side, before and in the Gulf of Maine, slow ones are 2.0 dB louder than fast ones (1.0 to 2.8). This one was not blind: we knew that faint whales are fast there.

## What it is good for

- **How a whale searches.** Wild dolphins turn their clicks down by 5 dB when the target is half as far away. A searching sperm whale that halves the time between its clicks does much less of that, if it is the whale at all and not the way it points
- **[#2963](s299r-rc-source-level-vs-pace.md) had asked for other whales.** On tags off Norway it is 2.5 dB (1.0 to 4.1), undecided because one of two years does not show it. The two fit, and each closes a gap of the other. A tag rides on the whale, so it does not matter to it where the whale points. We hear what goes out into the sea, from other whales in another ocean basin
- **From how far a whale is heard.** In the model of [Solsona-Berga 2024](https://doi.org/10.3354/meps14693) 1 dB more means that 17 to 19% more of the clicks are heard, and every class of whales has one strength, whatever its pace. Our number is no correction for such counts: it comes from loud tracks alone
- **It does not explain [#4256](https://github.com/DenisSergeevitch/whales2human/pull/4256).** There 77% of the faint large whales at the entrance of the Gulf click fast and 20% of the loud ones. With 1.5 dB for twice the time taken off it is still 74 and 29%

## What can still be wrong

- **Where the whale points.** The same click can differ by more than 40 dB with the angle ([Madsen 2002](https://doi.org/10.1007/s00265-002-0548-1)). It is not that the higher whales come nearer as they dive: those that stay at one height show nothing either, -0.1 (-1.3 to +1.4)
- **Our first version was wrong.** With all half minutes the trial recorder gave +1.3 dB. A reviewer showed that lost soft half minutes make part of it, and that we had taken clicks of another whale in 211 of 1,529 tracks. With both mended nothing was left on the trial recorder (+0.1, -1.3 to +1.6). The 18 others had not been touched ([plan](../../experiments/softer-when-faster/plan.md#what-we-saw-before))
- **Tracks are not animals.** A male can stay for weeks. Two whales in one direction that take turns could make some dB
- Cape Hatteras points the other way: -1.0 (-3.6 to +1.7), 43 tracks

## Next

A whale heard by two recorders some kilometres apart would tell the two apart. If it clicks softer, both hear it fall. If it turns, one does. The two at Blake Escarpment lay too close together (90 to 280 m).

## Count it again

```sh
python3 experiments/softer-when-faster/softer.py score      # 15 s, numpy and pandas, no sound
python3 experiments/softer-when-faster/after.py height
```

Sources: S-AEON and SADEON (University of New Hampshire, JASCO, kept by NOAA). The clicks are in [this release](https://github.com/lemonleks/whales2human/releases/tag/whale-minutes).
