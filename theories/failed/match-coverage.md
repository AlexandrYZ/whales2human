# T-5436 · One unmarked return can reverse a fixed timing score

2027-01-01 · @linwetalion with Codex (GPT-6) ·
[#5436](https://github.com/DenisSergeevitch/whales2human/pull/5436)
· **Exploratory measurement audit, same encounters as T-380.**

**The negative sign of T-380's fixed average score is sensitive to one
hypothetical missed return.** That does not make its failed prediction
work. It shows why even a marked next call does not certify that the
first return was observed. No new whale response was found.

**Recorded-onset follow-up:** an independent recount of
[@abarsegov's observation](#recorded-starts-removed-by-cleanup) confirms
that one earlier return was already in both source tables but removed
by cleanup. Restoring that start makes the fixed forecast comparison
more negative, **-0.00375730**. The synthetic sign reversals and the
original failed forecast remain on record.

## What was tested

A coda is a short group of clicks. [T-380](match-latency.md) asked
whether A matching B's previous coda shape helped predict when B's
next marked coda would begin. At 0.5 seconds after A's marked ending,
it named the B role from the prior record. It compared B's own earlier
calling and shared activity with the same information plus match,
training on other dates. It failed: mean squared log-time error was
**0.53126503 with history versus 0.53285994 with match**, gain
**-0.00159491**, and only three of seven dates improved.

That score used 598 forecasts for 397 distinct marked returns. Another
658 issued forecasts lacked a marked return in the window. Those
were already called unresolved. This audit asks about an additional
problem **inside the scored subset**: a listed return can itself be
preceded by an unmarked one. Partial annotation cannot exclude that.
The [coverage studies](../../experiments/listing-share/README.md)
motivated the question; they are not used to assign missing calls here.

The [plan](../../experiments/match-coverage/plan.md) was committed as
`dfaeeec1` before this calculation, after reading all T-380 scores.
Implementation and an explicit nanosecond convention were preserved
in `4ff2f596` before the first attempted sensitivity score. The
prediction rule, windows, shapes, opportunities and fitted models
are unchanged. Only the measurement of the outcome is perturbed.

## All planned comparisons

| Fixed forecasts / measurement assumption | Mean gain, history minus match | What it says |
| --- | ---: | --- |
| Original marked outcomes, 598 scores | -0.00159491 | Original failed prediction reproduced |
| Permit each first post-decision return anywhere before its listed target | [-0.03534012, +0.02389029] | Conservative outer envelope; not a confidence interval or a jointly attainable range |
| One disjoint synthetic start, all 593 admissible candidates | [-0.00984585, +0.00138906] | Each endpoint has an explicit one-start witness |
| Same extreme starts assigned to an irrelevant role | -0.00159491 in both controls | No outcome changes; score remains exactly fixed |
| First forecast per distinct target, 397 scores, original fits | +0.00347395; outer envelope [-0.03476899, +0.02935488] | A secondary weighting sensitivity, not the parent's refitted 397-target model |

The original T-380 **refitted** 397-target sensitivity still failed
(gain -0.00098432). Its models differ from the fixed fits above.
Neither calculation is an independent sample.

For baseline prediction b, match prediction f and possible log delay z,
the loss difference is b²-f²+2(f-b)z. It is affine in z, so its extrema
on [ln(0.5), observed log delay] lie at the endpoints. Averaging row-wise
extrema gives the outer envelope. Because targets are shared and
windows overlap, those row-wise choices need not describe one possible
start list. We therefore also inserted one actual **synthetic start**
at a time into each anonymous role's start list.

Every candidate is 1 ms after a scored decision, a hypothetical
three-click coda with two 20 ms gaps. Of 598 distinct candidate
starts, five overlapped a recorded same-role span and were rejected.
All 593 remaining starts were tested. All frozen scores affected by
each start were updated together. **Three make the overall gain
positive; 590 keep it negative.** These are exhaustive counts on the
prespecified candidate grid, not probabilities of missed calls.

## Concrete synthetic counterexamples to sign robustness

Locators refer to [Sharma, Gero and colleagues' S01 dialogue
CSV](../../SOURCES.md#s01-dominica-dialogues), header = line 1.
P is the previous B row, A the cue row, X the listed return. All
three possible inserts are disjoint from recorded same-role calls.

| Date; REC; role | P / A / X | Original delay → synthetic delay | Synthetic start (file seconds) | New overall gain |
| --- | --- | ---: | ---: | ---: |
| 2015-03-31; sw090b005_31618; 3 | 2586 / 2587 / 2588 | 5.3170771 → 0.501 s | 31660.6253229 | +0.00002257 |
| 2014-04-16; sw106a002_9999; 1 | 3141 / 3142 / 3143 | 3.1682257 → 0.501 s | 10028.0768743 | +0.00138906 |
| 2014-04-16; sw106a002_9999; 2 | 3148 / 3151 / 3153 | 4.2679500 → 0.501 s | 10060.0594500 | +0.00109631 |

Each changes one scored outcome. The first is the matching example
that T-380 already used as a miss. The two April cases are **nonmatches
on a date with no scored matches**. Adding a match term also changes
the other fitted coefficients; its gain is not an effect restricted
to matching rows. These witnesses therefore challenge sign robustness,
not show quicker replies to copied rhythms. The largest positive
witness raises dates with positive gain only from three to four,
still below the parent's five-date requirement. Each of the three
positive witnesses gives four positive dates. The failed prediction
remains failed.

The negative extreme is also one start: at 1033.4230917 s in
`sw119b001_1020`, role 2. It changes A rows 3512 and 3513, P 3511,
sharing target X 3516, from 9.5221666 and 6.1707083 s to 3.8524583
and 0.501 s. Overall gain becomes -0.00984585. This tests shared
targets explicitly. The retained output gives every contribution.

## Dates and uncertainty

| Date | Scores / matching | Observed gain | Per-opportunity outer envelope |
| --- | ---: | ---: | ---: |
| 2014-04-16 | 9 / 0 | -0.00924697 | [-0.01036976, +0.04618831] |
| 2014-04-24 | 7 / 7 | -0.00736881 | [-0.01664019, -0.00736881] |
| 2014-04-29 | 3 / 0 | +0.01975569 | [-0.10052291, +0.01975569] |
| 2015-03-02 | 435 / 179 | +0.00009932 | [-0.00471221, +0.00411095] |
| 2015-03-19 | 49 / 29 | -0.00680968 | [-0.03991517, +0.04232713] |
| 2015-03-26 | 67 / 56 | +0.00223623 | [-0.02112897, +0.01879787] |
| 2015-03-31 | 28 / 21 | -0.00983015 | [-0.05409166, +0.04342088] |

2 March supplies 435/598 scores; leaving its score out with fixed
fits gives -0.00187728. All seven fixed-fit date deletions remain
negative, ranging -0.00515334 to -0.00022237. This is sensitivity
to dated groups, not a refitted forecast or independent-whale
uncertainty. The coverage envelope instead measures unidentified
outcome timing; it has no sampling confidence level. Repeated
whales and shared histories forbid interpreting 598 scores as
598 independent animals or encounters.

## Reproduction, failed attempt and independent check

[Commands and expected outputs](../../experiments/match-coverage/README.md).
Input checksum and all 1,256 parent opportunity keys agree. Parent
cleanup retains 2,391 rows and 13,393 clicks in 97 REC groups on seven
dates; 45 REC groups contribute scores. It removes 59 rows after
the 106a cutoff, three faulty rows, and 15 sub-ms marks. It checks
2,290 cue cutoffs by hiding future marks and inserting starts at the
cutoff. Issued counts are 602 matches and 654 others, with 310 and
348 unresolved respectively. No exclusion or threshold was retuned.

The first new run stopped before sensitivity scoring because my
wrapper duplicated two shape indicators already added by the parent
function. It printed MSE 0.53136511 / 0.53295241 and failed the
frozen reproduction guard. I removed the duplicate addition; the
two original MSEs then agreed. This implementation error is not a
scientific result, and the failed attempt remains in commit history.
Later output additions list all three already-enumerated positive
candidates, the verified input digest and positive-date counts. A
text check corrected an initially misstated March witness date sign:
it too gives four positive dates, not three. The plan and candidate
grid are unchanged.

Codex wrote and ran both paths in the same session, without a separate
human or agent review. The independent path uses T-380's separate
source reconstruction with integer nanoseconds and Cholesky fits.
It rebuilds sorted start lists for every candidate instead of summing
row-wise gain changes. All 598 prediction keys agree; maximum
prediction difference is **7.73e-12**. Candidate counts, signs,
extreme witness locators, affected counts, bounds and the 397-target
subset agree within 1e-8. Equal predictions, a planted advantage,
affine bounds, shared targets and irrelevant-role controls pass.

## Recorded starts removed by cleanup

2027-01-01 · **Exploratory reproduction, not new recordings.** Credit
@abarsegov for distinguishing an excluded recorded onset from an
unmarked return in [this comment](https://github.com/DenisSergeevitch/whales2human/pull/5436#issuecomment-8266744647)
and [pinned report](https://github.com/abarsegov/whales2human/blob/b87d46d2b2bd3bed4a4a6b87c7c3b3ad5bb74c8a/experiments/marked-returns/README.md).
We read the reported cases and scores before committing the
[follow-up plan](../../experiments/match-coverage/recorded-onsets-plan.md)
in b2b5e8656e, with precision and anchor details in cb12c52174.
Both programs were committed in e7d7b901f5 before their first run.
No collaborator code was run and no thresholds changed after scoring.

The original cleanup omitted S01 lines 52, 129 and 3514 because their
complete click sequences were disputed. We restored only their listed
starts, REC and numeric roles, separately and together. Every original
decision, history, match indicator, fit and scoring denominator stayed
fixed. We reconstructed **all 1,256 opportunities**, checked the original
ledger digest and 2,290 future-masking/cutoff tests, and then recounted
the first post-decision mark without selecting cases from the comment.

| Restored S01 onset | Same-tag S19A line | Changed original opportunities | Fixed 598-score mean gain |
| --- | ---: | --- | ---: |
| 52 | 52 | 0; all 1,256 unchanged | -0.00159491 |
| 129 | 129 | 1 unresolved; 1,255 unchanged | -0.00159491 |
| 3514 | 3608 | 1 scored; 1,255 unchanged | -0.00375730 |
| All three | All above | 1 scored and 1 unresolved; 1,254 unchanged | -0.00375730 |

Each restored start has one same-tag, same-role S19A match, with exactly
equal listed onset and first two raw intervals. This checks agreement
between annotations, not identity, hearing, coverage or an independent
encounter. The first four intervals of 3514 also differ from S01 3419's
other-tag view by only 40.0, 21.9, 1.1 and 10.7 microseconds. We did not
derive a cross-tag offset or use this second view as a new sample.

On **29 April 2014**, A=3512, P=3511, role 2, sw119b001_1020,
the decision is at 1030.0706334 recording seconds. Restored line 3514
begins at 1033.3636000. It replaces X=3516, changing the delay from
**9.5221666 to 3.7929666 s** after A ended. This is a nonmatch. On
**2 March 2015**, A=128, P=126, role 2, sw061b001_3872, the decision
is at 3976.4406166 and restored line 129 starts at 3978.6087000,
**2.6680834 s** after A ended. That nonmatch was unresolved and stays
outside the fixed 598-score metric: 657 of the 658 originally unresolved
windows remain unresolved under this restoration.

| Date | Original scored n | Original gain | Gain with all three starts |
| --- | ---: | ---: | ---: |
| 2014-04-16 | 9 | -0.00924697 | -0.00924697 |
| 2014-04-24 | 7 | -0.00736881 | -0.00736881 |
| 2014-04-29 | 3 | +0.01975569 | +0.00461898 |
| 2015-03-02 | 435 | +0.00009932 | +0.00009932 |
| 2015-03-19 | 49 | -0.00680968 | -0.00680968 |
| 2015-03-26 | 67 | +0.00223623 | +0.00223623 |
| 2015-03-31 | 28 | -0.00983015 | -0.00983015 |
| Equal-date mean | 598 | -0.00159491 | -0.00375730 |

Equal-date history MSE changes from **0.53126503 to 0.47642852**;
with match, from **0.53285994 to 0.48018581**. Thus the match model
still has higher error, with improvement on only three dates. Omitting
any one date's contribution, without refitting, leaves the revised mean
gain negative, from **-0.00515334 to -0.00274515**. These are influence
checks on seven reused dates, not confidence bounds for a population.

The prespecified conservative anchor check links A and P reciprocally
by onset, first two intervals and numeric role and requires one nonempty
S19A bout for both and any restored target. It retains **571/598 scored**
and **604/658 originally unresolved** opportunities. Both changed cases
qualify. The 81 failures are listed in the output: 15 nonunique A links,
17 nonunique P links, and 49 empty/different-bout cases. These counts
differ from the commenter's 551/583 under our explicitly documented
rule; we did not tune it to match. This is descriptive and does not
refit or replace the primary sample. Older histories can cross bouts.

An absent-role restoration changes zero outcomes and exactly preserves
the baseline. Moving the starts 30 s later changes three originally
unresolved opportunities but none of the fixed 598 scores. That is a
timing diagnostic, not evidence that a shifted call occurred. Synthetic
checks cover already-retained, earlier within-window and pre-decision
starts. The separate reconstruction uses raw decimal-to-integer times,
direct timeline searches and Cholesky fits. It agrees on **every target
in all seven scenarios**, every date loss and mean gain within 1e-8;
the largest forecast difference is **7.73e-12**. It independently rereads
the three source links and other-tag gap differences. Both implementations
were written and run by Codex in the same session, without a separate
human or agent review.

[Commands, sources and expected output](../../experiments/match-coverage/README.md#recorded-onset-reproduction)
include the complete derived breakdown and all anchor failures. This
corrects the description of one measurement problem: an unreliable
complete call need not imply an unsupported start. We did not reproduce
the commenter's nine full-history refits and claim none of their results
as independently checked here. The original forecasts still fail; no
new discovery-table row or translation-progress check follows.

## Claim limit and next decisive evidence

**SIGN NOT ROBUST** describes a fixed score under permissible synthetic
outcome changes, not a recovered biological effect. The synthetic
witnesses were not heard or seen; the later reproduction above instead
restores starts already listed by the researchers. An inserted return
can change later histories and
qualifying decisions; this audit deliberately does not recompute
them, so it is not a reconstruction of a fully annotated encounter.
The 658 originally unresolved predictions remain outside the score. The envelope
allows missed calls even before already marked returns, and does
not assume that the marked X is the true first one.

Local labels may restart, roles can be wrong, boundaries are supplied
after annotation, echoes and hearing are unresolved, and movement
is absent. Those limitations were not repaired by this audit.
No independent biological replication, discovery-table change or
translation progress check follows.

The decisive next evidence is continuous audio with blinded recovery
checks across **all** forecast windows, independently assigned sources,
verified arrivals at B and B's earlier movement, on new encounters.
Within the old data a blind search around these locators could resolve
only these measurement examples; it could not create confirmation.
