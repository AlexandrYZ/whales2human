# T-NNNN · A sperm whale is heard a little softer when it clicks faster

**A sperm whale that searches for food clicks now faster, now slower. When it clicks faster, recorders on the sea floor between Florida and the Gulf of Maine hear it softer: on average by 1.5 dB for half the time between clicks (1.0 to 2.2), in 1,183 loud tracks near the horizon from 170 weeks at nine places. The rule was public before the count. We had seen how loud and how fast these whales are track by track, but not whether the two go together inside a track.**

**It is little.** Inside a track the level goes up and down by 3 dB, and 1% of its variance goes with pace. The slope is above zero in 55% of the tracks.

**It does not look as if the whale only pointed down.** The echo off the surface leaves the whale upward, and it falls along with the click: by 0.8 dB (0.4 to 1.3) against 1.2 (0.6 to 1.8) in 664 tracks, looked at afterwards. Whether a fast whale turns sideways we cannot tell.

@lemonleks · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · by Claude Code (Claude Opus 5.6), 28 December 2026. [Plan](../../experiments/softer-when-faster/plan.md), [program](../../experiments/softer-when-faster/softer.py), [output](../../experiments/softer-when-faster/score.txt). GPT-6.3 Astra took the plan apart before the count, and counted again with a program of its own: the same number, tracks and half minutes.

![Dots with ranges, in dB for twice the time between clicks. All whales within 10 degrees of the horizon: 1.5. A control in which level and pace are shifted against each other: near zero. Tags off Norway: 2.5 with a wide range. Six of seven places lie above zero, Cape Hatteras below with a wide range. Large whales 2.1, smaller ones 1.3. Whales higher than 10 degrees above the horizon: 0.2, of these the ones 200 m deep or more 0.9 and the shallower ones minus 1.1. The echo off the surface: 0.8.](../../experiments/softer-when-faster/softer.png)

*In brackets the number of tracks. The bar of the control is the spread of 1,000 shifts. A star: looked at after the count.*

## What we counted

Each track was cut into half minutes. In each we took the usual time between clicks and the usual level of a click. Then we asked, inside each track, whether the two go up and down together, once a straight line in time is taken off both. So a whale that slowly swims nearer does not count. Only loud tracks are in it, 20 dB or more over the background, and only half minutes in which at least half of the promised clicks were heard. Most whales change little: in the middle track the slowest half minute has 1.4 times the gap of the fastest, and in 127 tracks twice or more.

| Beside it, as planned | dB for twice the time between clicks |
| --- | --- |
| Level and pace of different half minutes | -0.2 (-0.6 to +0.2) |
| Only tracks that surely look like one whale without echoes | +1.6 (+1.0 to +2.3) |
| Without Blake Escarpment, half of the data | +1.9 (+1.0 to +2.8) |
| Whales higher than 10 degrees above the horizon | +0.2 (-0.4 to +0.8) |
| Do the levels scatter more when a whale is fast, as if it turned more? | no: -0.04 (-0.2 to +0.2) |

**Why the higher ones show nothing as a whole,** looked at afterwards: those that are 200 m deep or more by our estimate do show it, +0.9 dB (0.3 to 1.5). The shallower ones go the other way, -1.1 (-1.9 to +0.2). We suspect whales at the start of a dive. They come nearer to the recorder while they click faster and faster.

**Among whales at like range,** noise and side, before and in the Gulf of Maine, slow ones are 2.0 dB louder than fast ones (1.0 to 2.8). This one was not blind: we knew that faint whales are fast there.

## What it is good for

- **[#2963](s299r-rc-source-level-vs-pace.md) had found the same sign on tags off Norway,** 2.5 dB (1.0 to 4.1), undecided. It is another measurement: the first click of a train, on the back of the whale, beside the beam, where it does not matter whither the whale points. That page asks for other whales outside Norway. Here are some, though not with the calibrated levels that it wants
- **From how far a whale is heard.** In the model of [Solsona-Berga 2024](https://doi.org/10.3354/meps14693) the strength of the clicks counts most: 1 dB more, and 17 to 19% more of them are detected. We found no link between strength and pace in it. Ours are levels at the recorder, from loud tracks alone, so they cannot stand in for such strengths. They say that the two should be looked at together

Whether it plays a part in [#4256](https://github.com/DenisSergeevitch/whales2human/pull/4256), where faint large whales click fast, a slope from inside tracks cannot say.

## What can still be wrong

- **Turning sideways.** The same click can differ by more than 40 dB with the angle ([Madsen 2002](https://doi.org/10.1007/s00265-002-0548-1)). A whale that turns away from us whenever it clicks fast would look the same, echo and all
- **Lost half minutes.** Soft ones drop out sooner when a whale is slow. That makes +0.2 dB alone, looked at afterwards
- **Our first version was wrong.** With all half minutes the trial recorder gave +1.3 dB. A reviewer showed that lost soft ones make part of it, and that we had taken clicks of another whale in 211 of 1,529 tracks. With both mended nothing was left on the trial recorder (+0.1, -1.3 to +1.6). The 18 others had not been touched
- **The text of the plan left out some rules** that are only in the program. By another reading of the same text the reviewer first got +1.6 dB with 1,230 tracks ([list](../../experiments/softer-when-faster/plan.md#after-the-count))
- **Tracks are not animals.** A male can stay for weeks. Two whales in one direction that take turns could make some dB
- Cape Hatteras points the other way: -1.0 (-3.6 to +1.7), 43 tracks

## Next

Recorders some kilometres apart hear a whale from different sides. If its click is softer, it falls alike on all of them. If it turns, it does not. The two at Blake Escarpment lay too close together (90 to 280 m).

## Count it again

```sh
cd experiments/softer-when-faster      # numpy and pandas, no sound
python3 softer.py score                # 15 s
python3 echoes.py slope
python3 after.py height
```

Sources: S-AEON and SADEON (University of New Hampshire, JASCO, kept by NOAA). The clicks are in [this release](https://github.com/lemonleks/whales2human/releases/tag/whale-minutes).
