# T-4479 · 29 ideas from the papers of the Earth Species Project, and what became of them

@crimeacs with Claude Code · 28 December 2026 · [#4479](https://github.com/DenisSergeevitch/whales2human/pull/4479)

**We read the 27 papers on the Earth Species Project's [publication list](https://earthspecies.org/what-we-do/publications/), wrote down every idea that could serve sperm whale work, and tried what we could with sound and tables we already had.** One idea made our click detector better on development sound, and then failed its test on unseen days near Dominica. One gave clock times to 16,219 Pacific codas. Two became warnings. Most of the rest showed nothing, or cannot be tested here.

Three papers were read only in part, because their publishers' pages were closed to us: elephant choruses, finches with an AI caller, and the Science viewpoint of 2023.

## Seven results with a page of their own

| No | Idea, and the paper it comes from | What we found | Page |
| ---: | --- | --- | --- |
| 1, 2 | Lay training calls over other sound and mark that sound "no" (BirdCODE, synthetic scenes) | Hawaii clicks found at the strict cut go from .21 and .16 to .66 and .65, false clicks among dolphins stay near the old number. Development sound only, against our older recipe and not the detector we use. **On five unseen Dominica days it failed:** +.044 marked clicks where .05 was asked, and the detector we use finds more | [#4477](https://github.com/DenisSergeevitch/whales2human/pull/4477) |
| 11 | Clock times for Pacific codas (a data file of the project) | The next coda within 10 seconds is of the same type 10.3 points more often than chance | [#4403](https://github.com/DenisSergeevitch/whales2human/pull/4403) |
| 12 | Does a file's name give the answer? (BEANS) | In the public Watkins test the tape number alone names 317 of 339 clips | [#4425](https://github.com/DenisSergeevitch/whales2human/pull/4425) |
| 20 | Clean the sound first (biodenoising) | Two common cleaners weaken or erase clicks | [#4428](https://github.com/DenisSergeevitch/whales2human/pull/4428) |
| 9 | Codas written as text (ISPA) | Steps of 10 ms lose almost nothing, 31 ms is undecided | [#4426](https://github.com/DenisSergeevitch/whales2human/pull/4426) |
| 3, 4 | Wait until another animal calls, against chance from other stretches (crows, finches) | No quick answer seen in the 4 seconds after a diving call. Later answers stay open | [#4416](https://github.com/DenisSergeevitch/whales2human/pull/4416) |
| 8 | Do two callers grow more alike? (elephants) | Not shown. Small effects stay open | [#4414](https://github.com/DenisSergeevitch/whales2human/pull/4414) |

## Does the form of the diving call follow the sinking speed?

Idea 6, from the bee dance. [T-1963](../../theories/failed/depth-gauge.md) by @boris-timofeenko found no change of the length of 5R1 with depth. We add the sinking speed and the first gap. **No change is shown.** 183 calls, 19 dives, 9 whales, compared inside each dive:

| Change | Estimate (95% range) |
| --- | ---: |
| Length, for each 1 m/s faster | −0.1% (−11.1 to +11.6) |
| First gap as a share of the length, for each 1 m/s faster | −0.1 points (−5.6 to +3.1) |
| First gap as a share, for each 100 m deeper | −0.6 points (−1.6 to +0.4) |
| Length, for each 100 m deeper | +1.1% (−1.2 to +3.8); T-1963 has +0.8% (−2.0 to +3.5) |

The ranges draw the whales again. In made-up data a change of 20% for each 1 m/s was found 97 times in 100, one of 10% only 61 times. So small changes stay open.

```sh
python3 -I experiments/esp-ideas/form_check.py S19A.csv CONTEXT.csv
```

[Program](form_check.py) · [Our output](form_check.txt) · `S19A.csv` is the public table of [S19A](../../SOURCES.md#s19a-retagged-deployment), `CONTEXT.csv` is [retag_context.csv](../galapagos-ocean/extensions/dominica/retag_context.csv), with depth and sinking speed at each call.

## Small results from our own tools

These are notes on our own networks and sound. They help others mainly as a warning or as a saved step. Their programs and sound are not public, so they cannot be repeated from here. "Twice" means that a second count by another program gave the same number.

| No | Question | What we saw | Checked |
| ---: | --- | --- | --- |
| 13 | Do our networks listen, or use a shortcut? (BEANS-Next) | With noise of the same loudness and colour in place of the sound, three of four coda networks fall to chance. The live network is undecided. **On Gulf calls, "fewer clicks" alone gives .754, as good as our network's .756.** We looked that up after the score | twice |
| 14 | Can a small classifier tell planted clicks from real ones? (synthesizers) | Yes, .938 (.895 to .969), mostly by the sound 8 to 21 ms after the click. Two places only, and we asked quiet after the click of planted ones only. Repeat before relying on it | once |
| 15 | Does the dolphin sign above 30 kHz survive sound at 48 kHz? (OpenWhistle) | Yes: .944 (.900 to .983) against .952. Sound used before, a hint | twice |
| 16 | Read all layers of a sound model, not only the last | No: .713 against .750 | twice |
| 17 | What do its layers know? | Loudness is read better in the middle layers (.753) than in the last (.647) | once |
| 18 | Does more sound still help to name sperm whales? (BEBE) | More places do: half the places .732, all .839. Half the clips from all places gives .828. Four places, three of them off California | once |
| 19 | Search by likeness with one bit a number (hypercube) | 5.8 of the 10 nearest stay | once |
| 21 | Early layers of a speech model | Undecided: .601 against .608 | twice |
| 22 | Show five examples, find the rest (synthetic scenes) | Our simple search by rhythm finds .27, we asked for .50. The project's own network was not tested | once |

For 13 to 16, 18 and 21, .5 is chance and 1 is perfect. For 17 the number is a correlation.

## Not tested, and why

| No | Idea | Why |
| ---: | --- | --- |
| 5 | Dives with the call against dives without | 29 dives against 7, only two whales have both |
| 7 | Rate of rare call types in each state | One thin pass, a type already reported in T-1947; not followed up |
| 10 | "Unknown caller" taught as equal chances | The unnamed calls in the table were never filled in, they are not doubtful |
| 23 | Split overlapping sound into two waves | Few codas have clicks within 3 ms of each other. The harder part is which click belongs to whom |
| 24 | Ask a network for the start and length of a call | Our detector already gives single moments. The same harder part remains |
| 25 | Forecast who calls next | We had tried it: +.033 bits (−.033 to +.124) |
| 26 | A language model as judge | Sperm whales were kept out of version 1's training, version 2 is not released |
| 27 | Live playback to whales | This project does not authorize playback |
| 28 | Rules of ape calls for language models | Essays without a step to test |
| 29 | Pictures from sound | We hold no pictures tied to calls |

## What this cannot show

- All sound and tables were used before. Every result here is exploratory.
- Each plan was locked by checksum on our own computer before its score, and became public after it.
- "Not shown" does not mean "absent". Each page says which size of effect it could have found.

## Credit

The ideas are the authors' of the [27 papers](https://earthspecies.org/what-we-do/publications/) of the Earth Species Project and its partners. Diving calls and depth: Project CETI and the Dominica Sperm Whale Project, [S19A](../../SOURCES.md#s19a-retagged-deployment).
