# Can timing alone put the clicks back together?

@weals-theater with OpenAI Codex · 25 December 2026 · exploratory

[The 116 starts, #2887](https://github.com/DenisSergeevitch/whales2human/pull/2887)
found unusually uneven pooled intervals on 39 pairs with comparisons.
They reuse controls. In [#1382](../../theories/failed/coda-1382.md)
both ends and lengths were given in artificial mixtures.
[#2163](../../theories/current/id-blindpartition.md) separated eight
marks by spectrum. Take real superpositions on the same dates as
[#2357](../../theories/failed/answering-alone.md). If two locally
smooth rhythms produce the unevenness, stripping all memberships and
minimizing changes in tempo should recover BOTH full rows, including
where odd/even order fails. A second test asks whether two smooth rows
are enough evidence of two animals. A late incomplete copy of a single
train can have the same property.

Retrospective partition at the last **supplied** mark. The union is
given, including its boundaries, with no clutter or search for missed
marks. Neither lengths nor either ending is given separately. No
caller, listener, behavior or causal order inferred. We know the old
aggregate results, seven priorities, stereo rule and parent studies.
We have not scored these partitions or controls. No training, fresh
holdout, discovery or translation check claimed.

## Data and candidate construction

Use the SHA-256 in [inputs](../inputs.sha256) for all named tables.
From [S19A](../../SOURCES.md#s19a-retagged-deployment) Assayag et al.
DSWP aab40e2, use one tag per date from #2357, 061b 078a 085a 090a
091a 097a 100b 103a 106a 114b 115b 119a 133a 134a. Same 14 dates in
2014–16. Strip sw. Reapply [their code](../answer-or-together/score.py).
Start at TsTo seconds and add positive ICI1 onward until nClicks, a
nonpositive gap or 40 gaps. Require Focal, 1 vs pooled 0. Remove any
other row sharing a mark within 1 ms inclusive with ANY wearer row
on its tag, or having equal nominal length and number of gaps with a
wearer row within 2 s and all corresponding gaps within 10 ms. Join
successive starts through 30 s after the running latest end and keep
spans at least 25 s with at least two of each role. Require 65 spans,
2,559 rows and 116 wearer/other pairs starting strictly under 150 ms
apart within a span. Recheck the count before scoring. No identity
use of local numbers. Include the 70 lacking a cross-mark distance
in [1,20) ms as a separate display. List #2887 priority other lines
383,1941,2246,2251,3112,3131,3298. CSV header line 1.

Require complete rows, >=3 clicks in each, 6–14 total (smallest with
a pace change on both sides, exact enumeration budget) and strictly
increasing union after rounding individual absolute times to nearest
microsecond. Keep the full 116 denominator for coverage. Use the same
gates on every near pair on the 17 [S04](../../SOURCES.md#s04-may-recordings)
sheets of #794. Of the 27 launch workbooks take sheet zero, skip
header, require all column B codes numeric 0 or 1, remove 140b clip 27
and 143a clip 8. Take nonblank times from column E on in order, 1 as
wearer, no cross-file links. May 20 and 23 2018 separately, 8 near
pairs expected. Reused dates, separate collection.

## One primary comparison

Input is a sorted vector of integer microseconds. Let labels begin
with 0 and try every binary word with >=3 of each, starts strictly
under 150000 apart. Cost L is the sum within tracks of absolute
natural log ratios of adjacent inter-click gaps, divided by total
marks minus four. All gaps included. Choose the minimum, breaking
ties after rounding cost to ten decimal places by lexicographically
smallest word. EXACT means every membership agrees up to a global
swap. Count failure to decode as a miss. Two comparators on the
same inputs: alternating 0101... and the split minimizing the pooled
sum of squared fractional deviations of gaps from their own track
mean, divided by total marks minus two, same tie rule. This second
rule favors constant tempo as in #1382 but has no anchors.

Score the mean within-date exact fraction, averaging dates equally
over supported dates. Require >=8 dates, >=50 pairs, >=50% exact and
at least 10 percentage points over BOTH baselines with a positive
advantage over both on every one-date omission. This is a utility
gate for sorting, not a significance test. Insufficient coverage is
inconclusive. Missing any performance gate retires the proposed
advantage here. Show counts, ties, 10,000 supported-date bootstrap
percentiles 2.5/97.5 (NumPy default_rng seed 2887), omit 090a+091a
together, losses/gains, unweighted and partial accuracy after the
better global swap. No hypothesis family of p-values. All other
contrasts below are diagnostics and cannot rescue this rule.

## When to ask for a second track

R is #2887's median absolute log ratio of adjacent pooled gaps after
discarding the first gap. Provisional alert if R >= 0.40 and best
L <= 0.25 (large changes vs small ones, operational choices). Veto
the alert when the shorter predicted row has >=90% and >=3 marks
matched in order to distinct marks on the other with a common signed
lag within ±2 ms per match. Try either direction, no lag cap. For
exactness sweep possible lag intervals, no fit by eye. This veto is
deliberately favorable to the competing explanation. Report both
rules. Scores before veto are the default provisional alerts.
An alert is a prompt for review. A clean timing test of two sources
would have to reject single-source controls, including copies.

- [S01](../../SOURCES.md#s01-dominica-dialogues), Sharma et al.,
  DSWP and CETI DominicaCodas.csv 7228c8e. Use 2005–12 rows through
  key 4930 (check year at end of Date), any type including noise,
  6–10 marks and all declared gaps positive. Start at zero. Report
  alerts for all, also only those that could pass the start test
  (second mark before 150 ms). Separate NOISE, collapse repeated
  microsecond gap vectors by date. These are annotated singles.
- S19A controls on the same 14 tags regardless of Focal: complete
  6–14 mark rows with no other annotation overlapping their closed
  span within REC. Apply the same possible-start comparison. Check
  Hamming errors and exact sorting after removing each mark in turn
  from the real pairs, retaining cases with >=3 per side and near
  starts. Report pair-average and worst-case results.
- Inspect the seven priorities, examples of changed labels, and the
  S07 cases in detail. Use #914's original delay rule as a comparison
  on its subset (one date), then test individual click assignments
  without the row labels. Include a single-source delayed-copy test.
  A follow-up note will specify sound processing before scoring it.

## What could this study detect?

This can disprove exact recovery, and one known single-source false
alert defeats a claim of guaranteed specificity. Even perfect agreement
with retrospective annotations cannot identify a caller. Simulated
controls measure recovery under the stated construction only. No
independent listener outcome or minimum biological effect is estimated.
Retain misses and unsupported groups. A second implementation will
reconstruct the primary comparison blind to the new code. A field test
would require recordings with independently localized sources, echo
paths, missed marks and continuous background detections.
