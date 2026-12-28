# Raven's energy detector as one open Python file

28 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). This is a tool, not a result about whales.

Many studies find whales, birds or frogs in long recordings with the *band limited energy detector* of Raven Pro, a desktop program of the Cornell Lab of Ornithology. [`raven_detector.py`](raven_detector.py) does this without Raven: on a server, for years of sound, or inside a program of your own. You give it a WAV file and the settings from Raven's dialogs, and it writes a table of selections in Raven's format.

**In the two studies that we could test, it gives the same selections as Raven Pro.** We found no others whose sound, settings and tables are all public:

| Study | Settings | Selections of Raven | The same here |
| --- | --- | ---: | ---: |
| Clicks of sperm whales, [Oestreich and others 2024](https://doi.org/10.1186/s40462-024-00500-x), Raven Pro 1.6.3, the first 20 minutes of 16 days | Windows of 512 samples, 1.4 to 4 kHz, 8 to 32 ms | 10,950 | 10,950 |
| | Windows of 256 samples, 1.4 to 4 kHz, 8 to 32 ms | 5,604 | 5,604 |
| | Windows of 256 samples, 1.4 to 5 kHz, 8 to 64 ms | 898 | 898 |
| A calls of blue whales, [MBARI's notebook](https://docs.mbari.org/pacific-sound/notebooks/bluewhales/classify/blueA/PacificSoundClassifyBlueA/) with the [settings of Perillo 2021](https://www.mbari.org/wp-content/uploads/2021/11/Perillo_Mackenzie.pdf#page=6), who used Raven Pro 1.5.0, an excerpt of one day | Windows of 512 samples, 70 to 95 Hz, 10 to 40 s, two detectors joined | 21 | 21 |

The same means equal begin and end times, to the last digit of the tables, and for the clicks equal occupancy too.

**The clicks are the test, the blue whales a reconstruction.** The file was built on the first two sets of settings. The third was tried when it was finished, and all 898 selections were the same at once. For the blue whales the notebook gives 21 selections, but not the settings, the version of Raven, or how its two detectors were joined. With Perillo's settings 12 of the 21 came out at first. All 21 come out, with begin and end, if the highest frequency of 95 Hz goes up to the next frequency bin, which the first study could not show, and if the table holds all selections of the first detector and those of the second that touch none of them. Then their numbers fit too: the excerpt starts with number 453 of the day, and we find 452 before it.

On nine whole days of the first study 212,465 of 212,471 selections are the same. The others are one step longer or shorter, or missing, where a window lies on the line to the last digit.

To check this yourself, run `python3 check.py 1`. It takes four days from the public archives and compares them, in about two minutes. `python3 check.py` compares all days.

## Use it

You need Python 3.10 or newer, numpy, scipy, and this one file:

```sh
python3 raven_detector.py SOUND.wav --min-frequency 1400 --max-frequency 4000 \
    --min-duration 0.008125 --max-duration 0.0325 --min-separation 0.0325 \
    --window 512 --step 26 --block 2 --hop 0.496 > selections.txt
```

These settings are for clicks of sperm whales at 16,000 samples a second. If you repeat a study, take its settings. For sounds of your own, [chapter 10 of Raven's manual](https://www.ravensoundsoftware.com/wp-content/uploads/2019/02/Raven14UsersManual_ch10-Detection.pdf) says how to choose them.

| Option | What it is |
| --- | --- |
| `--min-frequency`, `--max-frequency` | The band, in Hz |
| `--min-duration`, `--max-duration` | The shortest and longest selection, in seconds |
| `--min-separation` | Sounds that lie closer together than this become one selection, in seconds |
| `--window`, `--step` | Length of the spectrogram window and the distance to the next one, in samples. Step = window × (1 − overlap), rounded: 512 with an overlap of 95% gives 26 |
| `--block`, `--hop` | How much sound the noise level is taken from, and how often, in seconds |
| `--percentile`, `--snr`, `--occupancy` | The part of the noise block that counts as noise (default 20%), how far a window must be over it (default 5 dB), and how much of a selection must be over it (default 70%) |
| `--channel` | The channel of the file, default 1 |

The program also prints one line that says what it made of your numbers, for example `selections of 0.008125 to 0.0325 s (5 to 20 steps)`. **Read this line.** With milliseconds in place of seconds you get an empty table, and that looks like a sea without whales.

A day of sound at 16,000 samples a second takes between one and two minutes on one core. In a program of your own:

```python
import raven_detector as raven

k = raven.settings(16000, 1400, 4000, 0.008125, 0.0325, 0.0325, window=512, step=26, block=2, hop=0.496)
raven.detect(sound, k)  # sound: numbers of one channel. Gives begin and end in seconds, and occupancy
```

If the sound does not fit into memory, use `raven.Detector(k)` with `push(piece)` and `end()`.

**Give it the whole file that Raven had.** The noise levels are worked out in blocks from the beginning of the file. If you cut the beginning off, the blocks fall elsewhere, and some selections change.

## What we learnt about Raven from the tables

This matters if you repeat a study or compare two. The manual does not say it, and we conclude it from the tables:

- **The noise level is one number for a whole block, and then it jumps.** The manual speaks of a rolling average over the time before. The tables fit something else: Raven cuts the file into blocks. For each block it takes the level from the last stretch of noise that starts no later than the block, so mostly from the block itself
- **Times become whole numbers of steps.** For the sperm whales the hop is 0.496 s, 305 steps of 26 samples. The paper prints 0.5 s. That would be 308 steps, and then 2,106 of the 10,950 selections are missing or different and 2,136 others appear. So publish the settings as they stand in Raven, without rounding
- **The band is widened to whole frequency bins,** at both ends
- **A selection begins in the middle of its first window**
- **The spectrogram view belongs to the settings.** The same detector finds other sounds with windows of 256 samples than with 512. Before version 1.6.5 the batch detection of Raven took 256 if nobody had set the view, says Cornell's [list of changes](https://updates.ravensoundsoftware.com/updates/raven_pro_1.6_update/whatsnew_ravenpro.html). So write down window and overlap too
- **Sound next to digital silence is lost.** In a gap filled with zeros every window counts as over the noise. If the gap is longer than the longest selection, it is dropped with everything that touches it. For shorter gaps we do not know what Raven does. This file drops a selection that is nothing but silence, and tells you how much silence there was

## What we have not tested

- Versions of Raven Pro other than 1.5.0 and 1.6.3, and windows other than Hann. The window must be a power of 2. The exclusion band and the bandwidth filter are missing
- Whether Raven opens our tables. They have the columns of its own
- Which way Raven rounds a time that lies exactly between two numbers of steps
- Sound files with floating-point numbers. They are refused

If you have a table from Raven and its sound, we would like to know whether you get the same.

A detector finds sounds in a band, not animals. The study of sperm whales counts a day only if there is a row of six equal intervals between selections.

## Where it comes from

We have never had or run Raven Pro. Everything here was learnt from public tables, public sound and the public manual, and nothing is taken from Raven's code. Raven Pro is made by the K. Lisa Yang Center for Conservation Bioacoustics at the Cornell Lab of Ornithology, which has no part in this file. Its last version, 1.6.6, is free to use. The tables are by William K. Oestreich and colleagues ([repository](https://github.com/woestreich/cachalot_seasonal), MIT) and by MBARI ([notebooks](https://github.com/mbari-org/pacific-sound-notebooks)). The settings for blue whales are by Mackenzie Perillo. The sound is by the Monterey Bay Aquarium Research Institute ([Pacific Ocean Sound Recordings](https://registry.opendata.aws/pacific-sound/), CC BY 4.0).
