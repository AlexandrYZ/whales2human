# T01 · Can the marked openings support the date comparison at all?

28 December 2026 · @Billibonk with OpenAI Codex · exploratory extension.
Written before computing the timing bounds, after reading the published
counts and our earlier synthetic and coverage calculations. Those results
stand. No raw movement, held-out outcomes or new encounters enter this check.

Closest work: [#14](../../theories/current/paired-descent.md) has zero
matched pairs, [#1456](../../theories/current/paired-descent-sources.md)
checks six label pairs, and [#3074](../../tools/coda-pairs.md) lists
further two-tag links. All reuse Dominica recordings. If the time and
direction restrictions alone prevent ten pairs on three dates, even
perfectly matched prior movement on the retained links cannot rescue #14.
Check whether changing the linkage list removes this obstacle.

## Scope and versions

Use [Sharma et al. 2024](../../SOURCES.md#s01-dominica-dialogues) with
Project CETI and the Dominica Sperm Whale Project (Shane Gero and the
field team collected and annotated the calls). Use S01
[sperm-whale-dialogues.csv](https://github.com/Project-CETI/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv)
at revision 7228c8eed2cc27ddd23b74c51aeccec9d762389e. Verify SHA-256
`1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`.
Standalone repository table terms unclear. Link only. The ledger also
identifies the same bytes at [Zenodo](https://doi.org/10.5281/zenodo.10817697).
No raw tables in this contribution.

Use @lemonleks's T-3074 [link list](../../tools/coda-pairs.csv) from
[3fccf7e](https://github.com/DenisSergeevitch/whales2human/tree/3fccf7ee9c55b8ca98ddd3d4600d9935decd7d79),
SHA-256 `61ef598949fd2ba1bf3dacbc674aa67f7cd0dfe9d4046959bfd87bea0fb45c8b`.
Inspect [known faults](../../tools/known-faults.md), [#429 on 078c](../../theories/failed/next-click.md#078c-skips-too-and-that-touched-this-test)
and [S06 corrections](../../tools/s06.md) at the same revision. S06 is
credited to Jacobs et al. Use published cutoffs only, no sensor files.

| Development date | S01 tag suffixes, kept together | Use |
| --- | --- | --- |
| 2014-04-16 | 106a,b | linkage replay |
| 2014-04-24 | 114a,b | linkage replay |
| 2014-04-29 | 119a,b | replay and bound |
| 2015-03-02 | 061b | replay, no partner |
| 2015-03-19 | 078a,b,c | replay, bound on 078a/c |
| 2015-03-26 | 085a | replay, no partner |
| 2015-03-31 | 090a,b | replay and bound |

Use all marked times per listed tag. Use REC positions 3–6, never the
ambiguous Date field. No train/test split, no tests on later dates.
For a source view, count its CSV header as line 1. S19A is another
view of these encounters and does not provide replication.

## Reconstruct the opportunities

1. Reproduce the [#14 code](../paired_descent.py) up to the movement
   screen. Use TsTo and successive ICI1 through ICI(nClicks−1) in seconds
   as binary64, added in order. An opening needs four positive initial
   intervals. Compare different tags on each listed date. All four gap
   differences must be strictly below 0.002 s. Within a tag pair
   retain the unique most populated bin of the second tag's first time
   minus the first tag's, rounded to the closest second (ties to even),
   with at least five candidates. Do not retain a tied bin.
2. Count multiplicity across retained links. Exclude both ends of a
   link if either row appears more than once. Reject equal wearer flags
   (Whale exactly "1" on both or neither), disagreement on first four
   gaps summing to <0.5 s, then any first-five mark within strictly
   0.002 s of a different row's mark on its own tag. Keep the two
   directions distinct. Verify 273 linked, 97 directed, 25 fast, and
   the six published row pairs. On mismatch stop and investigate.
3. On just 119a/b, 078a/c and 090a/b, compare #14 with an alternative
   list from the dialogues rows of T-3074. Each link must join two
   valid openings. In the principal alternative exclude part=1,
   nonempty nonzero click_twice and multiply linked rows, then apply
   the same role, tempo and competition rules. As a generous envelope
   retain the union of #14 directed links and all T-3074 links with
   valid openings, just one wearer flag and concordant tempo, even
   allowing contested, repeated and split rows. Count identical row
   pairs once. This envelope can overcount and cannot establish identity.
   No substitutions of intervals or imputation of calls.
4. Show the historical #14 bound before the following cutoffs. Then
   show all three lists with cutoffs. Require floor(10 × first) ≥154
   on both tags. For the marked wearer A use the first tick as the end
   of its history. For the other tag B use floor(10 × fifth)+350 as
   the end of follow-up. Both end ticks must be strictly before 10
   times the tag end in seconds (119a 33440, 119b 31580, 078a 35570,
   078c 36143, 090a 36851, 090b 32480). For 078c require the end
   tick strictly before 163460 as well. Report these losses separately.
   Show how many of the six published forecasts remain in each panel.
   No pressure, depth, pitch or heading data are used. In particular
   drift on 090a/b, the axis on 119b and false pressure readings remain
   for a separate sensor replay. Missing surface marks are not silence.
   The arbitrary offset of two tags cancels for within-B differences.
   Path delays, clock drift and caller identity remain unresolved.

## Decision and independent check

The target in #14 was a run at ≥0.9 m/s downward for 50 ticks at 10 Hz,
starting within 30 s strictly after B's fifth mark. We test only whether
the comparisons are possible, without consulting that outcome.

For each directed tag pair, make an edge between a fast and slower
opening if B's fifth marks differ by at most 900 s and the later
opening (by B's first arrival, then B row) has its fifth mark strictly
more than 35 s later. These are necessary conditions from #14. Compute
maximum bipartite matching without reuse, ignoring separation *between*
matched pairs. Tighten this upper bound by taking its minimum with the
maximum count of fast endpoints and the maximum count of slow endpoints
incident to an edge at mutual fifth-mark spacing strictly above 35 s
within each type. Use earliest fifth mark first. Ignoring order inversions,
cross-type collisions between edges, depth, prior movement, coverage gaps
and the actual greedy allocation can only inflate this bound.

Sum by date and report each date, totals and deletion of the largest
date (all ties separately). Independently certify the bipartite optimum
using a vertex cover and check the spacing bound with interval dynamic
programming. A count below ten or fewer than three dates with positive
capacity proves insufficient support for that panel, irrespective of
outcomes. Otherwise the bound is inconclusive. The third gate of at
least three starts is unobserved. These are deterministic bounds, with
no p-value, claimed response, generalization or progress change.
