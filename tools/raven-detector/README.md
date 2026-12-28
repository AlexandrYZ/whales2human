# Raven's energy detector as one open Python file

28 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). A tool, no finding about whales.

Many studies find whales, birds or frogs in long recordings with the *band limited energy detector* of Raven Pro, a program of the Cornell Lab of Ornithology. Raven Pro needs a licence and a desktop. [`raven_detector.py`](raven_detector.py) does the same without both. A WAV file and the numbers from Raven's dialogs go in, and a selection table comes out that Raven can open.

**It gives the same selections as Raven Pro in both studies that we could find with sound and tables in the open:**

| Study | Settings | Selections of Raven | The same here |
| --- | --- | ---: | ---: |
| Clicks of sperm whales, [Oestreich and others 2024](https://doi.org/10.1186/s40462-024-00500-x), Raven Pro 1.6.3, the first 20 minutes of 16 days | Windows of 512 samples, 1.4 to 4 kHz, 8 to 32 ms | 10,950 | 10,950 |
| | Windows of 256 samples, 1.4 to 4 kHz, 8 to 32 ms | 5,604 | 5,604 |
| | Windows of 256 samples, 1.4 to 5 kHz, 8 to 64 ms | 898 | 898 |
| A calls of blue whales, [MBARI's notebook](https://docs.mbari.org/pacific-sound/notebooks/bluewhales/classify/blueA/PacificSoundClassifyBlueA/) with the [settings of Perillo 2021](https://www.mbari.org/wp-content/uploads/2021/11/Perillo_Mackenzie.pdf#page=6), Raven Pro 1.5.0, one day | Windows of 512 samples, 70 to 95 Hz, 10 to 40 s, two detectors joined | 21 | 21 |

"The same" means begin and end, and for the clicks also the occupancy.

**The blue whales were the real exam.** We had built the file on the clicks alone, and at first only 12 of the 21 came out. That showed that Raven rounds the highest frequency up to the next bin, which the round numbers of the first study had hidden. Now all 21 come out, and their numbers too: the published table begins with number 453, and we find 452 before it.

`python3 check.py 1` fetches four days from the open archives and compares them in about a minute, `python3 check.py` all of them.

## Use it

Python 3.10 or newer with numpy and scipy, and this one file:

```sh
python3 raven_detector.py SOUND.wav --min-frequency 1400 --max-frequency 4000 \
    --min-duration 0.008125 --max-duration 0.0325 --min-separation 0.0325 \
    --window 512 --step 26 --block 2 --hop 0.496 > selections.txt
```

These numbers are for clicks of sperm whales. Durations, noise block and noise hop are in seconds, window and step in samples: a step of 26 in 512 is an overlap of 95%. Percentile 20, occupancy 70 and signal to noise ratio 5 dB are taken if you do not name them. A day of sound at 16 kHz takes about a minute on one core.

In a program of your own:

```python
import raven_detector as raven

k = raven.settings(16000, 1400, 4000, 0.008125, 0.0325, 0.0325, window=512, step=26, block=2, hop=0.496)
raven.detect(sound, k)  # begin and end in seconds, occupancy
```

For sound that does not fit into memory there is `raven.Detector(k)` with `push(piece)` and `end()`.

**Give it the whole file that Raven had.** The noise is worked out in blocks from the beginning of the file, so a cut that begins 13 seconds later has other selections.

## What the tables show and the manual does not say

It matters if you repeat a study or compare two:

- **The noise is one number for a whole block and then jumps.** The [manual](https://www.ravensoundsoftware.com/wp-content/uploads/2019/02/Raven14UsersManual_ch10-Detection.pdf) speaks of a rolling average over the time before. In the tables the file is cut into stretches as long as the noise block. The noise of each comes from the last window that begins no later than the stretch, and so mostly from the stretch itself
- **Times become whole numbers of steps.** In the study of sperm whales a hop of 0.496 s is 305 steps. The paper prints 0.5 s, which would be 308, and then only 8,844 of the 10,950 selections come out. So publish the numbers unrounded
- **The band goes out to the next bins,** the lowest frequency down and the highest up
- **A selection begins in the middle of its first window**
- **A gap filled with zeros counts as one long selection** and is dropped, with everything that touches it
- **Raven works in single precision.** In double precision one selection of 16,554 comes out one window longer

## What we have not tested

- Other versions of Raven Pro than 1.5.0 and 1.6.3, and other windows than Hann. A window must be a power of 2. The exclusion band and the bandwidth filter are not built in
- If a time falls just between two numbers of steps, we do not know which way Raven goes
- WAV files with decimal numbers (32-bit float) are refused

If you have a table from Raven and its sound, we would like to know whether it comes out.

A detector finds sounds in a band, not animals. The study of sperm whales counts a day only if six distances in a row between finds are alike.

## Where it comes from

We have never had or run Raven Pro. Everything here was read off public tables, public sound and the public manual, and nothing is taken from its code. Raven Pro is made by the K. Lisa Yang Center for Conservation Bioacoustics at the Cornell Lab of Ornithology, which has no part in this file. The tables are by William K. Oestreich and colleagues ([repository](https://github.com/woestreich/cachalot_seasonal), MIT) and by MBARI ([notebooks](https://github.com/mbari-org/pacific-sound-notebooks)), the settings for blue whales by Mackenzie Perillo. The sound is by the Monterey Bay Aquarium Research Institute ([Pacific Ocean Sound Recordings](https://registry.opendata.aws/pacific-sound/), CC BY 4.0).
