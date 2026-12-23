# Does the quieter part of a turn follow an early or late coda?

[#2399](https://github.com/DenisSergeevitch/whales2human/pull/2399) · @ormeilu

**No useful forecast on these recordings.** On 497 marked returns
the error rose 1.52% in development and 0.83% on later dates. Even
predicting equal amounts of turning in both seconds beat both fits.
This retires the forecast. We cannot rule out a smaller response or
establish who heard the sound.

2026-12-23 · @ormeilu with OpenAI Codex · exploratory extension of
[T-642](../current/expected-turn.md) · [plan before scoring](../../experiments/listener-shift/plan.md)
at `9261c2233` · [decisions](../../experiments/listener-shift/notes.md) ·
[replay and credits](../../experiments/listener-shift/README.md)

## Two clocks

A whale often turned less both before and after a companion's call in
[T-429](../current/stillness.md). T-642 predicted less turning after
a return near the expected time. It lost on marked returns on every
later date. Here we keep **only** returns and ask whether turning
slows earlier when the call comes early. A common swimming rhythm
could account for the timing of both animals.

Two successive starts of the same local non-wearer role set the
expected third start, one interval ahead. At 0.6 s past that time
we know whether a mark inside the ±0.6 s band fell early or late,
conditional on the supplied annotations. Two to three seconds after
the expected start, measure the tag wearer's 3D angular path in
degrees, then subtract the path over the next second. A late call
should give a more positive difference. The windows stay put.

Both models get the size of the timing error, the earlier interval,
calling history, depth and motion, including a pitch rhythm proxy.
Only one gets the sign. We weighted dates equally, then chains of
nearby opportunities equally within date. Each development date was
predicted using the others, holding both dates of the wearer FORK out
together. All later forecasts use the same seven development dates.
The same encounters, including alternate views and S01, have already
been examined. The later panel is a sensitivity check.

## Results

Mean squared error in (degrees per second)². Lower is better.
Zero predicts equal angular path lengths, even if both are large.

| Date | Tag | Early / late | Chains | Zero | History | With sign |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 2014-04-16 | 106a | 4 / 2 | 2 | 7.46 | 4.41 | 9.89 |
| 2014-04-24 | 114b | 5 / 8 | 3 | 83.69 | 72.11 | 86.59 |
| 2014-04-29 | 119a | 10 / 11 | 3 | 49.27 | 82.11 | 73.94 |
| 2015-03-02 | 061b | 127 / 114 | 75 | 39.97 | 48.94 | 49.32 |
| 2015-03-19 | 078a | 9 / 13 | 10 | 304.71 | 375.32 | 368.62 |
| 2015-03-26 | 085a | 31 / 34 | 22 | 69.42 | 107.08 | 106.03 |
| 2015-03-31 | 090a | 33 / 29 | 24 | 74.66 | 83.61 | 90.98 |
| Development | | 219 / 211 | 139 | 89.884 | 110.515 | 112.197 |
| 2015-04-07 | 097a | 10 / 6 | 4 | 55.89 | 21.80 | 32.31 |
| 2015-04-10 | 100b | 22 / 19 | 14 | 109.60 | 134.29 | 127.29 |
| 2016-04-12 | 103a | 5 / 5 | 8 | 4.86 | 18.21 | 16.15 |
| Later | | 37 / 30 | 26 | 56.783 | 58.100 | 58.582 |

Across 1,592 consecutive pairs we dropped 286 outside 2–8 s, 228
with another start before the band, 63 with competing clicks, 14
without history and 95 for spacing. No multiple returns, exact ties
or missing follow-up remained at their respective screens. Of 906
slots 409 had no marked return. These were never scored as silence.

The full development slope was +1.534 per unit of sign, the proposed
direction. The 5% development improvement failed. Deleting a training
group and refitting gave −3.48% to +0.83% development gain (group
jackknife SE 3.20 percentage points). Without the largest day it was
−2.57%. Without [compass-corrected](../../discoveries/compass-repair.md)
114b it was −0.25%. Deleting one later date gave −21.12% to +5.95%.
On 100b, S19A line 2970 came early but the difference was +22.66,
and the sign moved the forecast from −9.28 to −10.63. Line 3047
came late, and moving from −4.03 to −1.83 helped against +27.19.

| Planned challenge | Development gain | Later gain |
| --- | ---: | ---: |
| Motion ending before the band | −1.52% | +1.72% |
| Predict earlier motion with the future sign | −2.34% | +0.11% |
| Sign from another chain on the same day | +0.76% | −0.51% |
| Stricter click and timing screen (129 / 22) | −0.98% | +2.18% |

The strict slope reversed to −0.797. Of 497 returns, 277 had pulse
spacing far from the wearer reference, 191 near it, 29 unknown. On 81
slots at least one of the three patterns had a possible same-day copy.
That screen uses interval similarity without verifying arrival times.
Roles may merge callers. The table cannot verify direct paths, masking,
attachment throughout shallow periods, changing range or what A was
doing. A missed first click can change the sign. No proof of hearing.

## A lead that failed further checks

After scoring, keeping just the first retained return in each chain
helped against history by 5.32% and 7.01%. But zero still won
(36.90 vs 63.07 and 34.23 vs 46.63). A simpler sign-only fit improved
on zero by 2.58% and 3.79%. On the later panel, swapping the sign for
one from the previous chain helped **more** (+4.14%). Removing 100b
turned +3.79% into −17.64%. On earlier motion the simple rule gave
+0.11% and −6.00%. Restricting the strict screen to far pulse spacing
left 81 and 14 cases with gains −5.23% and +0.51%, a negative slope
and only two late arrivals in the later panel. None replaces the primary.

In 1,000 simulated development studies per size, the 5% and positive
slope gate detected a planted offset of ±0.5 noise units in 67.7%
(Wilson 95% 64.7–70.5%), below the 80% sensitivity target. The null
passed in 1.1% (0.6–2.0%). At ±0.25 and ±1 the rates were 19.3%
and 98.3%. Each chain and each observation received separate unit
Gaussian noise. This only tests the development gate. In a separate
constructed example an unobserved shared state set the sign and
shifted both movements by ±1 without a response. Both past and future
passed in 967/1,000 simulations. Even a high score can be misleading.

A new test would need independently localized callers, measured
arrivals and pre-call motion on both animals across new encounters.
[Three other questions](../../experiments/listener-shift/README.md#coverage)
lack the necessary observations in the sources checked.
