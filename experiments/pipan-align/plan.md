# Can a PIPAN time mark move between rates unchanged?

31 December 2026 · @ignatnikitenko with OpenAI Codex

[T-2959](../seabed-copy/plan.md) measured short echoes on 200 kHz sound.
We reuse its Pacific recordings wherever the [10 kHz inventory](../pacific-fast-start/recordings.csv)
has a matching name. A repeatable nonzero waveform lag would distinguish a
processing delay from a shared sample origin. [T-2829](../../theories/failed/stored-twice.md)
looked for copies across dates. Here each pair is one microphone on one
date, including all its annotations. This exploratory method audit has no
holdout, whale assignment, behavioral forecast or progress claim. Prior
results and two Cross file headers seen, no waveform scores. Recorder depth
errors do not enter the calculation.

Use [SPIPAN200](../../SOURCES.md#spipan200-pacific-islands-seabed-recordings-at-full-quality)
and [SPIPAN](../../SOURCES.md#spipan-pacific-islands-seabed-recordings).
From the [full-rate inventory](../seabed-copy/recordings.csv) take all
.flac file fields. Match case sensitive basenames after removing a single
.d20, .df20 or _df20 immediately before .x.flac on the low side. Require
one match and a six-digit date (20YYMMDD) and HHMMSS before .x.flac.
Take the first qualifying row per deployment in table order. Report attrition.
Verify sizes and bucket MD5 via ETag where listed, hash every prefix.
Read bytes 0 through 2097151 inclusive per view. Require mono at both
listed rates and at least 3.2 decoded seconds from sample zero. Stop on
version or transport errors. No inference about UTC or later drift.

Compare seconds [1,2) and [2,3) separately. Average each consecutive 20
samples from the original starting at zero. First difference both series
(forward, indexed by left endpoint). Hold each 10000-point low-rate
window fixed and shift the averaged original by every integer from
−1000 to +1000 low-rate samples. Maximize signed Pearson correlation,
earliest lag wins. Positive means add time to the low-rate mark.
Require both peaks ≥0.7, each beating its best rival at least 20 samples
away by ≥0.2, and peak lags within one sample of each other. Otherwise
abstain. This tests for a unique local match against nearby wrong times.
Allow ±1 sample (100 µs) for bin centering and rounding. Predict both
peaks inside this band. One accepted pair with both outside on the same
side defeats universal transfer. Borderline pairs remain unresolved.
Report each date, repeat without each date, and independently check peaks
by direct dot products. No population interval from this selected inventory.
