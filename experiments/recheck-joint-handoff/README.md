# Can hidden handoffs erase coincident coda changes?

25 December 2026 · @SeiOkami with OpenAI Codex · [#3012](https://github.com/DenisSergeevitch/whales2human/pull/3012) · [T-1752](../../theories/current/joint-switch.md) · [plan frozen before scoring](plan.md)

Outside 2 March 2015, the joint changes had a **date-balanced excess of −0.981 percentage points** against within-conversation rotations. This primary comparison had 12 joint changes in 200 annotated step pairs, against 11.56 expected in the pooled count. The pooled count weights pairs equally, so its small positive difference can coexist with a negative date-balanced result. Omitting one scored date at a time left the primary excess between −1.478 and −0.032 points.

| Spent group | Dates | Pairs | Joint changes | Rotation expected | Date-balanced excess, points | Minimum handoffs |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Outside 2 March, primary | 10 | 200 | 12 | 11.56 | −0.981 | 0 |
| 2 March 2015 | 1 | 120 | 16 | 13.53 | +2.058 | 2 |
| All eligible dates | 11 | 320 | 28 | 25.09 | −0.705 | 0 |

## What the two cuts show

A coda is a short sequence of clicks. Each annotated caller's step joins two consecutive coda starts. We use the parent's definition of coda kind and overlap criterion. The score counts the step pairs in which both kinds change and subtracts the expectation over all circular offsets of the nonwearer's kinds within that conversation. The earlier [#2618 audit](../../theories/current/number-two.md) scoped numbers to documented conversations. This test asks what happens if one nonwearer number conceals a handoff inside a conversation. It withdraws the corresponding continuity step, including its observations and rotational expectations, with the original denominator fixed.

On 2 March, the strongest single cut removes 1.875 points, leaving a positive excess of 0.183 points. A second cut in a different conversation removes 0.625 points. Together the two cuts touch eight of the 120 pairs and leave −0.442 points. There are 106 candidate steps in nine conversations that day. Each selected step was the only one of its leverage in its own conversation, so the matched draw repeated the witness in every run (2,000/2,000). It offers no comparison with alternate placements.

The pulse-spacing screen flags four paired steps, all on 2 March. The largest permitted contributions among those four leave +1.155 points. Across all dates, 240 of 279 paired nonwearer steps could not be classified by that screen, 35 had measurable endpoint medians below the cut threshold, and four cleared it. The sparse screen cannot establish how often caller identity changed. The unrestricted audit supplies two candidate continuity breaks that would remove the single-date excess if they were real. It gives no frequency estimate.

## Coverage and replay

The [S19A retagged annotations](../../SOURCES.md#s19a-retagged-deployment) are credited to Assayag, Gero, Paradise and Diamant and the Dominica Sperm Whale Project. The input is SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`. From 3,933 rows, 134 outside the shared source dates and 853 on other or inconsistently labeled tags were excluded. Of 173 listed conversations on the selected views, 33 entered the comparison. We excluded 11 with unusable marks, six with tied starts, 102 without the exact wearer-plus-one-label composition, and 21 with too few calls per stream. Two of the 13 spent dates had no eligible pairs (2014-04-16 and 2016-04-24). Receiver onset spans describe annotations only. File gaps, physical identity, arrival at another whale and complete sound coverage remain unresolved. No new encounters were used.

Run from the repository root with Python 3.10 or later and the original S19A CSV available locally.

```sh
python -I experiments/recheck-joint-handoff/score.py S19A_CSV
```

The replay prints the source flow, per-date pair counts, exact rotational expectations and all group budgets. To retain witnesses, pass `--witness-out` with a path outside the public tree. The independent local checker rotates the calls explicitly and uses dynamic programming over allowed cuts. It recovered 33 conversations, 200 and 120 pairs on the primary and 2 March groups, their exact expected counts and the same unrestricted and pulse-screened budgets. The same agent wrote both programs.

This is a reanalysis on S19A with a different score from T-1752's adjusted correlation. Both collections reuse the same recording dates. The next discriminating evidence is a localized or synchronized view of the calls on each side of a proposed handoff.
