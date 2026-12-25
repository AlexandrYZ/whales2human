# Does a whale's own coda at depth say it will climb? (caller-own-climb)

**Status: failed, not held.** Stage 3 (Caller), check "held" not passed. Owner @aklto with Claude Code.
Track `[NEW]` until a PR number exists.

When a tagged sperm whale at least 20 m deep has just started a coda of its own, its vertical velocity
over the next 30 s is **not** forecast better than by its own prior vertical speeds, depth, pitch,
roll, maximum depth, time since the surface and calling. Neither cue gained on the seven development
dates (any own coda −0.000089 (m/s)², 2 of 7 dates; fast-opening own coda −0.000067, 3 of 7). The
plan's default, any own coda, was frozen and scored once on the seven later dates: **+0.000047
(m/s)², positive on 3 of 7 dates, rotation p = .344** (null mean +0.000005). That is 0.2% of the
rival's error. Plan verdict: **NOT HELD**.

[Plan](../../experiments/caller-own-climb/plan.md) (committed before any score) ·
[development choice](../../experiments/caller-own-climb/dev-note.md) (committed before the later
dates were loaded) · [scorer](../../experiments/caller-own-climb/score.py) ·
[development output](../../experiments/caller-own-climb/dev-output.txt) ·
[held output](../../experiments/caller-own-climb/held-output.txt) ·
[independent recount](../../experiments/caller-own-climb/check.py)
([output](../../experiments/caller-own-climb/check-output.txt)) ·
[commands](../../experiments/README.md#caller-own-climb)

Data: Assayag et al. [S19A](../../SOURCES.md#s19a-retagged-deployment) coda times and `Focal`
credits (Dominica Sperm Whale Project), and Jacobs et al. [S06](../../SOURCES.md#s06-depth-and-posture)
depth, pitch and roll for the same tags, opened with [`tools/s06.py`](../../tools/s06.md) (pressure
faults bridged, records cut where the tag came off, sign error of 106b, 114b, 119b turned).

## The question

Outcome y = v₊ − v₀, ascent positive: v₀ is the vertical velocity over the past 10 s, v₊ that over
t + 2 to t + 32 s. Grid times every 5 s inside annotated coda bouts (an annotated coda in the past
60 s), wearer at ≥ 20 m. Cue: an own coda (`Focal` = 1) starting in the past 5 s. Rival: depth, v₀,
the vertical velocity 30 to 10 s before, pitch, 10 s change of pitch, |roll|, maximum depth and log
time since the wearer was last at ≤ 10 m, own codas in the past minute (before the cue window), heard
codas in the past minute, and log elapsed bout time. Ridge-regularised least squares fitted on
development dates only; score = mean squared error per date.

## Result

| Step | Dates | Points (cue +) | Result |
| --- | --- | --- | --- |
| Development, leave one date out | 7 | 1,506 (414) | C1 −0.000089, 2/7; C2 −0.000067, 3/7. Neither positive, C1 frozen by default. |
| Later dates, frozen models | 7 scored | 818 (228) | **+0.000047 (m/s)², 3/7 dates** |
| Rotation null, 999 draws | same | | null mean +0.000005, 95th pct +0.000175, **p = .344** |
| Future placebo (own coda at t + 10 to t + 15 s) | same | | −0.000223 |
| Level-free contrast (cue − non-cue rival residual) | same | | +0.0063 m/s; one-sided p = .604 in the frozen (negative) direction |

Rival mean squared error per later date was 0.010 to 0.051 (m/s)²; the standard deviation of y is
0.17 m/s. Per later date: 2015-04-01 −0.000004 (82 cue points), 2015-04-07 +0.000097 (13), 2015-04-10
−0.000009 (46), 2016-04-12 +0.000088 (45), 2016-04-24 +0.000389 (7, tag 115b), 2016-05-12 −0.000032
(29), 2016-05-13 −0.000201 (6). Without 115b the mean is −0.000010 (2 of 6).

The development model gave an own coda a coefficient of −0.011 m/s (slightly *less* climb than
forecast), opposite to the plan's expected direction. On the later dates the level-free contrast
went the other way (+0.006 m/s). Neither is distinguishable from rotated codas.

**Independent recount.** [check.py](../../experiments/caller-own-climb/check.py) is separate code
(pandas, vectorised grid, least squares on an augmented system, a different random generator and
rotation). It re-reads the same table and all 22 prh files, redoes the C1/C2 selection, and gives the
same counts, per-date gains, contrast and placebo, rotation p = .333 (contrast p = .598) and the same
verdict, NOT HELD.

## Sensitivities (planned; none changes the verdict)

| Check | Later gain | Dates positive | Contrast |
| --- | ---: | ---: | ---: |
| Without 115b | −0.000010 | 2/6 | +0.0133 |
| Rival and cue model without absolute pitch (drift not repaired) | +0.000061 | 5/7 | +0.0035 |
| Drop 128 cue points with a heard coda within 1 s of the cue coda | +0.000028 | 3/4 | −0.0088 |
| Deep only (≥ 100 m) | +0.000061 | 4/5 | −0.0066 |

Removing each date in turn leaves −0.000010 to +0.000088. The `S06_COMPASS=mag` sensitivity named in
the plan was **not run** (it would only change |roll| on three development tags, and the cue never
gained on development).

## Reading

The 30 s change in climb rate after the wearer's own coda is carried by its depth and vertical motion;
the coda adds nothing that random placements of the same codas do not. This agrees with
[T-362](../current/deep-rise.md): codas at depth come during transit, and transit is
already in the rival. It is a failed forecast for one outcome, horizon and cue, on reused dates. It
does not show that a whale's codas have nothing to do with its movement.

## Limits

- **Reused dates.** The later dates were scored by other studies ([Which recordings
  count](../../experiments/README.md#which-recordings-count), [#876](https://github.com/DenisSergeevitch/whales2human/pull/876)).
  The plan said in advance that even a pass would be read as a held-out sensitivity check. The
  failure stands either way. Before the plan I had read the published results of caller-own-turn and
  T-362 on these dates, but had not computed this outcome on any date.
- **Overlapping points.** Outcome windows (30 s) of grid points 5 s apart overlap; the date is the
  scoring unit and the null moves whole own-coda trains within a tag. Paired tags on one date
  (091a/b, 100a/b) can list the same coda; such codas were not removed.
- **Credits.** `Focal` = 1 can be wrong, most of all where codas overlap (128 of 228 later cue points
  have a heard coda within 1 s).
- **Coverage.** Grid times exist only within 60 s after an annotated coda. Silence outside annotated
  bouts is unknown, so the result covers only moments inside coda bouts.
- **Posture.** Absolute pitch carries the slow drift found in [drifting
  posture](../../discoveries/drifting-posture.md) (not repaired; `put_right` not used). Without it the
  result is the same. Roll has no repair; only |roll| is used.
- **Clock.** `TsTo` is taken as the movement-record clock, as in earlier studies. 091a and 078c skip
  seconds in their records (not repaired); a few seconds of offset hardly matter at a 30 s horizon.

## Related work

- [caller-own-turn](../current/caller-own-turn.md) (same owner, merged): same design and dates,
  heading change after own codas; inconclusive.
- [T-362 deep-rise](../current/deep-rise.md): heard codas and a deep listener's rise.
- Open [#2932](https://github.com/DenisSergeevitch/whales2human/pull/2932) and
  [#2935](https://github.com/DenisSergeevitch/whales2human/pull/2935): a presumed caller's vertical
  travel or final gap and another whale's vertical travel or reversal (listener outcomes, paired tags).
- Open [#356](https://github.com/DenisSergeevitch/whales2human/pull/356): W02 fast onset beyond
  continuous descent speed for the 20 min absence. Open [#41](https://github.com/DenisSergeevitch/whales2human/pull/41):
  another voice's opening and the wearer's 5 s vertical-speed variation.

## Next test

A call-specific link to the caller's own vertical motion needs moments where the rival cannot already
tell the dive phase: level stretches at depth, where T-362 found no annotated codas at all on these
tags. That requires new recordings with caller-credited codas and depth, which no public collection
now offers.
