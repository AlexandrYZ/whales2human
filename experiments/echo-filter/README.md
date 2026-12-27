# A short filter missed four in ten planted echoes even with exact times

The filter recognized **210 of 348 distorted copies** and called **18 of 348 distinct trains** echoes. Both rates missed the [planned](plan.md) targets of at least 80% recall and at most 5% false echoes. No tested condition met both targets. Keep both paths as candidates when this is the only evidence for removing one as an echo.

@eugeneasib with OpenAI Codex · exploratory instrument check · [code](check.py) · [full counts](result.txt)

## What the test grants

The [interval-loss study](https://github.com/DenisSergeevitch/whales2human/pull/3872) traced 280 of 281 failures of its primary triples to a missing nearby peak. We bypassed peak selection and supplied the true centres of eight pulse pairs in filtered [S06](../../SOURCES.md#s06-depth-and-posture) backgrounds. The late train follows the first by 80 ms. Both labels have the same rising carrier frequencies, times, gain and distortion. Echoes reuse the direct phases and distinct trains have independent random phases. This tests a possible failure of waveform screening when carrier drift is shared, as in [#3554](https://github.com/DenisSergeevitch/whales2human/pull/3554).

We fit a 17-tap finite impulse response filter to the first four pairs in each train and measured how well it predicted the final four. The comparator used maximum absolute correlation within 16 samples on either side for each of the final four. Both methods decided every train. Files 001 and 005 supplied 232 distinct primary trains for setting separate thresholds. The thresholds remained fixed for files 009, 013 and 017, including all stress tests. Each test condition uses 58 trains per label per minute on each of two channels.

## How the methods compared

The primary partner combines an inverted pulse with a delayed component of relative amplitude 0.8 at eight samples (83 microseconds at 96 kHz), normalized together before applying a gain of 0.68. Direct mean square power over the clean pulse window equals ten times a background reference based on half-second medians. Local background varies.

| Method | Echo recall | False echoes | Balanced accuracy |
|---|---:|---:|---:|
| Fitted filter | 210/348 (60.3%) | 18/348 (5.2%) | 77.6% |
| Correlation | 60/348 (17.2%) | 50/348 (14.4%) | 51.4% |

Omitting each test minute in turn gave filter recall of 56.9–65.5% and false echoes of 4.3–6.5%. Balanced accuracy stayed higher for the filter (76.1–79.5% versus 51.3–51.7%). The planned advantage required meeting the two targets as well. Even the best overall filter recall reached only 66.4% with a 16-sample delay. With plain inversion it was 63.5%, and with a change from four to twelve samples halfway through it was 61.2%. Reducing the power factor from ten to one brought filter recall down to 1.7–4.0%.

The 5 of 154 distorted copies flagged in [#3726](https://github.com/DenisSergeevitch/whales2human/pull/3726) passed through different selection and geometry checks. [#3568](https://github.com/DenisSergeevitch/whales2human/pull/3568) used a different inverted-copy scene. Those totals cannot serve as matched baselines. Our phases and waveforms are synthetic. The channels share one deployment and the same simulated draws. The result cannot identify a second whale or measure natural echo prevalence.

## Reproduce

Use Python 3.12, NumPy 2.3.5 and SciPy 1.16.3. Follow [T-3600](../audible-listeners/README.md#repeat) to fetch the five vertical-array minutes, keeping the original filenames in `WAV_DIR`. From the repository root run

```sh
python -I -B experiments/echo-filter/check.py "$WAV_DIR"
```

Compare stdout with [result.txt](result.txt). The script verifies the [manifest](../vertical.sha256) and WAV hashes, then checks every score by augmented least squares, direct convolution and full cross-correlation. All 13,920 held decisions matched. A separate primary replay from the WAVs regenerated the pulses and used convolution matrices. It reproduced both methods' counts in each minute.

**Credit and changes.** Ellen Jacobs, Shane Gero, Chloe Malinka, Pernille Tønnesen, Kristian Beedholm, Stacy DeRuiter and Peter Teglberg Madsen (2024), [Mendeley Data v2](https://doi.org/10.17632/msvscjgtfp.2), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We resampled and filtered channels 4 and 5 of vertical deployment 1 on 13 April 2018, added pulses to short windows in memory and shared aggregate results only.
