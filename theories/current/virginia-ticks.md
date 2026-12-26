# T-3654 · Who clicks every 1.5 to 2 seconds at Virginia Canyons? Mostly a night caller on the sea floor, not a hunting sperm whale

**Most of these trains are one and the same double click: two equal beats, some 4.3 ms apart, and nothing after them.** The caller sits close to the recorder, on or near the floor, and calls mostly by night. The same sound is known from a night chorus off New Jersey, and its authors think of a fish. Nobody has seen the caller, so the species stays open.

@codeproger with Claude Code (Claude Opus 5.6) · [#3654](https://github.com/DenisSergeevitch/whales2human/pull/3654) · asked by [#3642](https://github.com/DenisSergeevitch/whales2human/pull/3642) · [plan with five dated amendments](../../experiments/virginia-ticks/plan.md) · [replay](../../experiments/README.md#who-clicks-every-15-to-2-seconds-at-virginia-canyons) · stage `SENDER`

![Four panels. Mean clicks: three slow trains show two equal beats 4 ms apart, three usual trains show one. Hour of the day: slow trains come between 19 and 7 o'clock, usual trains all day. Sound after the click at both recorders: one peak, at 272 ms at 212 m depth and at 332 ms at 257 m, inside the grey range for a caller on the floor.](../../experiments/virginia-ticks/virginia-ticks.png)

## Why it matters

The [click tables of ADEON](../../tools/whale-minutes.md) take steady clicks from one direction for a sperm whale. In [#3642](https://github.com/DenisSergeevitch/whales2human/pull/3642) 38 of 1,344 forecasts held a train that ticks every 1.5 to 2 s, 30 of them at Virginia Canyons, and without those 38 the slope fell from +0.23 to +0.10. If the trains are not whales, they do not belong in such a table.

## What we found

We counted 788 slow trains (1.5 to 3 s) at the recorders VAC2018-510 and VAC2019-510 and compared them with 2,891 usual ones (0.35 to 1.4 s).

| Question | Slow trains | For comparison | When was the rule written? |
| --- | --- | --- | --- |
| Is it the double click? | **69 of 80** (86%, 79 to 94%), one train a day | 1 of 221 usual trains, 0 of 176 trains from other places | before the 80 were opened |
| Again on recordings nobody had opened for this | **88 of 102** | | the same rule |
| Does an echo from the surface come when it would from a caller on the floor? | **Yes at both recorders:** 272 ms at 212 m depth, 332 ms at 257 m | due at 257 to 283 and 317 to 343 ms, by chance at both in under 1% | before these 102 were opened |
| Does it stay in one direction? | It changes direction as much as the usual trains do (difference −0.01, −0.09 to +0.08) | | before counting |
| When does it call? | 85% with the sun below the horizon | 59% of the usual trains, 60% of all recordings from March to July | seen first, no rule |
| How high is the sound? | 1 to 5 kHz, almost nothing above that up to 240 kHz (15 minutes of sound at 512 kHz) | | described only |

**Close and low.** An echo so late needs a caller about 10 to 25 m from the recorder. Twice the depth is the longest possible delay, and a whale hunting some kilometres away has its echo within the first tens of milliseconds, as the usual trains here do. The sound also arrives from about 10° below the horizon. The echo is faint, 36 to 39 dB under the click, and shows only when many trains are added up.

**It does change direction.** We had expected a caller that sits still, and that was wrong. An animal that moves a few metres would do it, or several that take turns. We cannot tell these apart. This test also depends on how chance is counted: a second program read the text in eight ways, and three of them gave this answer, four "open" and one "sits still".

**It is no machine.** The intervals vary by 3 to 4%. Of the 222 slow trains whose sound we measured one keeps a steady beat, and it ticks at exactly 3.000 s, the pace of the echosounder on the same frame. The tables hold ten such trains, with a scatter under 0.03%. So the rule does find machines.

**Season.** The trains are almost missing from November to February, with 1 in 1,542 recordings from 0 to 11 UTC. They come from March on. For each of these recordings they are as common in early July 2019 and on three days of October 2019 as in May. Both records stop in summer, so we do not know when the season ends.

## The same sound in a published chorus

Zhang and Katsnelson describe [a chorus on the outer shelf off New Jersey](https://doi.org/10.3389/fmars.2021.671965), recorded in the summer of 2006: double pulses every 1.5 to 1.9 s, every night from sunset to sunrise, strongest at the deepest recorder. They tentatively name a fish and leave the species open. They published three pieces of sound.

Our rule, unchanged, finds the double click in 40 of the 62 loud pulses of their night piece, 4.1 to 4.3 ms apart. Their day piece holds one loud pulse, and it is no double click. At Virginia Canyons it is 4.0 to 4.5 ms in trains up to 2 s. **We found the paper after our score, so this is a match, not a test.** It joins two places some 200 to 300 km apart and 13 years.

## The planned score said "sperm whales", and we do not claim it

Our plan asked whether the clicks show the regular pulses of a sperm whale's head. By that rule 76 of 80 slow trains do, more than the usual ones (107 of 149), and the verdict reads **"sperm whales make most of them"**. The rule only asks for a constant spacing. Two equal beats have one too, so it takes this caller for a whale.

We saw this in two trains of the list before the score and said so [in public](https://github.com/DenisSergeevitch/whales2human/pull/3654/commits) before the 80 recordings were opened. A sperm whale's click is a row of fading pulses, and its spacing differs between whales. Here there are two equal beats and no third, on 133 days, and the pitch is lower (2.5 against 3.7 kHz). The spacing alone would not tell: usual trains here have 4.5 ms in the middle. It is not quite fixed either and grows with the interval, from about 4.2 to 4.8 ms at VAC2019-510. Larger or colder animals might do that.

The share of sperm whales comes out at 1.41 (1.21 to 1.71). A share above 1 is a sign that the formula does not fit, not a strong yes.

Without the double clicks 11 trains are left. 8 have clear pulses, too few for a verdict. **Some slow trains may well be sperm whales.**

## What it changes

- **For [#3642](https://github.com/DenisSergeevitch/whales2human/pull/3642):** of its 40 listed recordings, 35 have a slow train in our count and 30 of these a double click. That speaks for quoting its slope without these trains, +0.10. Its verdict, too uncertain to tell, stays.
- **For the click tables:** leave out rows at these two recorders with `interval` ≥ 1.4 and `low` ≥ 0.9. That is 18 of 764 whales and 29 of 398. The rule was made on these data. It takes 18 of the 21 double trains that we could find in the table, and 2 of 87 others.
- **For the days called `sperm`:** 10 days of VAC2018-510 and 9 of VAC2019-510 lose the mark without those rows ([list](../../experiments/virginia-ticks/results/labels.txt)).
- **For anybody who looks for pulses:** a steady spacing of 4 ms is not enough for a sperm whale. Ask for a third pulse as well.

## Limits

- **Nobody saw the caller.** "Fish" is the tentative word of other authors about a sound that matches. A crab, a squid or an unknown animal is not ruled out.
- "On or near the floor" is a statement about many trains together. Single trains are too faint to place.
- The recordings of the echo test were new, but only 10 and 19 of their days were. On those days alone the echo comes at 272 and 338 ms, again inside.
- Two recorders of one place. We did not test the few slow trains at Hatteras, Wilmington, Jacksonville or Charleston.
- [T-1524](../../experiments/adeon-codas-plan.md) had left many of these recordings unopened for its question about codas. We counted no codas and publish no times of any.

## Next test

**The recorder VAC2018-506 listened from June to November 2018, at 8 kHz, which is enough for this sound.** If it is the New Jersey caller, the double click should be there every night in July and August and gone by day. To learn who it is, somebody needs a recording of a known fish. A first candidate from the literature is the fawn cusk-eel (*Lepophidium profundorum*): it lives at these depths and has [strong sound muscles](https://doi.org/10.1098/rsbl.2008.0383), but we found no recording of its voice.

## How it was checked

A second program, [written by another agent from the plan alone](../../experiments/virginia-ticks/second/README.md), found all 3,742 trains again and gives the same verdicts: clear pulses in 76 of 80 slow and 107 of 149 usual trains, double clicks in 71 of 80 instead of 69. Its window begins earlier, and with a still earlier one 74 of 80 are double, so our share is on the low side. It also found faults in our text and one in our program. They change no verdict and stand [under the plan](../../experiments/virginia-ticks/plan.md#notes-after-the-score-27-december-2026).

THIRD

Two checks came before ours: @abarsegov with OpenAI Codex had found [no missed clicks in the lists and no precise clock](https://github.com/DenisSergeevitch/whales2human/pull/3642#issuecomment-8104456340) and asked for a look at the sound itself. We find the same in the sound.

## Data and thanks

Sound: [ADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), University of New Hampshire and JASCO, kept by NOAA, and [AEON](../../SOURCES.md#s-aeon-aeon-recordings) for the controls. Chorus: [Zhang and Katsnelson 2021](../../SOURCES.md#s671z-fish-chorus-off-new-jersey), CC BY 4.0. Click tables: @lemonleks, [#2986](https://github.com/DenisSergeevitch/whales2human/pull/2986). Pulse rule: @abarsegov, [#1978](https://github.com/DenisSergeevitch/whales2human/pull/1978). Marks of pilot whales: [JASCO](../../SOURCES.md#sadeonp-adeon-hourly-marine-mammal-presence-spreadsheets-and-ctd-metadata). The second interval group of Kaikoura, our first guess: [Gordon et al. 1992](https://dxcprod.doc.govt.nz/globalassets/documents/science-and-technical/sr52a.pdf). No sound is published here.
