# Does a second annotation sheet change which opening comes next?

30 December 2026 UTC · @wargoblin with OpenAI Codex · exploratory
publication copy after scoring. All four recordings and several
candidate omissions had been examined before the joint count.

[Shared rhythm](../../theories/current/shared-rhythm.md) and
[the joining guide](../../theories/current/joining-summary.md) use the
sequence of openings. [#749](../../theories/current/two-tag-labels.md)
checks whether two clocks identify callers. [#2557](https://github.com/DenisSergeevitch/whales2human/pull/2557)
looks at late arrivals. [#4970](https://github.com/DenisSergeevitch/whales2human/pull/4970)
changes the acoustic screen on a set of turns. Here keep one set of
supported openings fixed and change which worksheet is visible.
An extra start strictly between two previously adjacent ones breaks
their link. The windows are reused, especially in #5036 and #5039.

* One day, 20 May 2018, two overlapping clip pairs from [S04](../../SOURCES.md#s04-may-recordings).
  Use the four original recordings and first worksheets in [inputs](inputs.sha256).
  A15/B19 and A16/B21 are short names for the recorder and clip.
  Map from A to B seconds by adding +1.190 and −18.280 respectively.
  The offsets and the ±12 ms search were already known.
* Test every marked train one direction at a time. Search the receiving
  audio without giving it any receiving marks. Require the opening
  three and at least half the pulses in a common lag corridor. Use
  absolute cosine ≥.55, both levels ≥12 dB above local noise and
  ≥1000 PCM RMS on at least one side in two of the opening pairs.
  Rank by support then summed log projection. Require a strict win
  over every covered displaced clock. Preserve failures and clipping.
* Group unique starts within 12 ms after applying the coarse offset.
  A passing direction suffices. Prefer the larger first-three source
  median to break ties. Compare the next visible opening on each
  sheet with the next in the combined sequence. Count a link when
  its original spacing is ≥0.1 and <8 seconds. Keep both views of
  a link in the denominator if both sheets offer it.
* After seeing the first ledger, reconcile two possible suffixes
  (B19:12 with A15:14, A16:8 with B21:2). Keep a count without
  reconciliation. Include the two losses to displaced clocks only
  in a sensitivity check. Challenge the main list with a separate
  pressure-envelope rule and removal of rail hits. Inspect gaps on
  the original clocks as well as the common one.

The target is the order of annotated arrivals under stated selection
rules. This is a measurement audit. No listener prediction, identified
speaker, biological turn, reaction time or absence of sound follows.
