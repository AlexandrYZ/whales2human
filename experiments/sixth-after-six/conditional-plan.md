# Does recording context explain the sixth-click contrast?

2026-12-28 · @Grigory1606 with Codex · exploratory audit

Closest is [T-3148](../../theories/current/sixth-after-six.md) on the same seven S19A dates below, where an excess of joint sixths robust to matching recording and B's exact previous count would challenge local repertoire and persistence as explanations of the published 6/18 vs 29/171.

Known summaries including review shuffles, digest checked. No holdout, training or progress claim. Audit how much of that raw contrast can vary, without interpreting a miss as absence of response. Use [parent](plan.md) CSV version and [decimal recount](check.py). All REC sections of sw106ab, 114ab, 119ab (16,24,29 April 2014), 061b, 078abc, 085a, 090ab (2,19,26,31 March 2015), suffix letters denote separate tags. Group views by date. No other dates or S01.

Within Tag and REC order Focal 1/0 rows by TsTo then CSV line (header one), end at start plus first nClicks minus one positive ICIs else Duration, no offset. Reject either consecutive focal B if another tag same day has focal same count with all gap differences strictly under .002 s. Require previous end to target start in (0,30] seconds, target at least five clicks, and nonfocal A starting strictly after previous end and ending strictly before target start. Take latest end then largest line. At B click five count joint nClicks >=6 within those calls. Retrospective labels only given echo, overlap, missing marks and uncertain roles.

Uniformly reassign A long flags within Tag × REC × previous B exact count preserving totals. Convolve hypergeometric counts for exact inclusive upper tail. Report support, expectation, variable groups, by day and dropping March 2. Require upper tail <=.05 and positive excess after deletion, otherwise inconclusive (fixed support means uninformative). Compare pooled and Tag × REC alone. Verify expectation separately by averaging all within-cell cyclic shifts. Run python3 -I experiments/sixth-after-six/conditional.py "$CSV".
