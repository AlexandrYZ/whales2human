# Pacific coda types on held-out encounters: the frozen template rule misses the bar (re-check of Hear · transferred)

Owner @aklto, with Claude Code (Opus 5.5). [Plan](plan.md), committed before
any score of the planned split. Data: [S02](../../SOURCES.md#s02-pacific-codas)
(Hersh, Gero, Rendell, Cantor, Weilgart and colleagues), SHA-256
`96bbf264…acf`, which matches `experiments/inputs.sha256`.

**Verdict: BROKEN under the planned rule.** The #1948 template rule does not
reach 0.80 on S02. It scores 0.7515 on unseen Pacific encounter blocks.
*Added post hoc:* the same rule scores only 0.7836 on the codas it was
trained on, which is already below the 0.80 line. The planned break therefore
says that this rule does not fit how the S02 types are cut. It says little
about whether the types hold on new encounters. For this rule, unseen blocks
cost 3.2 points (0.7836 → 0.7515).

By the plan's wording, the re-check fails the **Hear · transferred** check, and
the **Hear** row (3 of 4) is the one affected. Post hoc checks, made after the
verdict and after a blind review, point the other way. A 5-nearest-neighbour
rule restricted to the same library types scores 0.8678 on all held-out codas
and reaches 0.80 in all 7 named clans. Under the plan's thresholds that would
be QUALIFIED, not BROKEN. Those rules were chosen after the result.
**Our proposal: Hear stays at 3 of 4, with its status qualified, not
withdrawn.** We have not edited `assets/progress.json`. The maintainer decides
whether the planned break or the post hoc reading governs.

## What was tested

The Hear row counts **transferred** because published catalogues sort codas by
rhythm and tempo in both the Caribbean and the Pacific. #1948 froze one rule
(per-type mean template of rhythm = gap/duration and tempo = log duration,
scaled by the pooled within-type SD, nearest template wins). That rule held at
0.9128 on later Dominica tags. Its Pacific line, trained on years up to 1999
and tested on 2000 and later, gave 0.7376. That split also confounds clan with
year. Here the same rule is trained on four fifths of S02 **encounter blocks**
and scored on the held-out fifth. A block joins dates of one area that are no
more than 3 days apart, and any `grpvar` spanning two blocks. Blocks are dealt
into 5 folds in date order, so every period and every clan stays in training.
Every labelled coda is scored once. A coda whose label is missing from its
fold's library counts as a miss.

## Counts

23,429 labelled codas, 256 dates, 251 `grpvar`, **123 blocks**, 23 areas.
There were no abstentions, because every click count had a library type. 568
codas carry a label outside their fold's library and count as misses.

| Fold | Codas | Blocks | Dates | Years | Accuracy |
| --- | ---: | ---: | ---: | --- | ---: |
| 0 | 4,494 | 25 | 62 | 1978–2014 | 0.6751 |
| 1 | 5,064 | 25 | 53 | 1985–2015 | 0.7840 |
| 2 | 5,287 | 25 | 52 | 1985–2017 | 0.7488 |
| 3 | 3,359 | 24 | 46 | 1985–2014 | 0.7782 |
| 4 | 5,225 | 24 | 44 | 1985–2014 | 0.7715 |

## Result (planned)

| Rule | Accuracy (block bootstrap 95%) |
| --- | --- |
| Rhythm + tempo templates (planned rule) | **0.7515** (0.7261–0.7731) |
| Click count only | 0.1524. Gain +0.5992 (+0.5483 to +0.6398) |
| Rhythm only | 0.5407. Tempo adds +0.2108 (+0.1843 to +0.2416) |
| Tempo only | 0.3739 |
| Library labels only (22,861) | 0.7702 |

- P1 (≥ 0.90, 2.5th percentile ≥ 0.85): **fails**.
- P2 (gain over count ≥ 0.10, lower bound > 0): passes.
- P3 (tempo adds ≥ 0.02, lower bound > 0): passes.
- P4 (every clan group with ≥ 500 codas ≥ 0.80): **fails**. Only PO
  (0.8283) and REG (0.8072) reach it. FP 0.7211, PALI 0.7173, RI 0.7069,
  SH 0.7029, SI 0.6716 and the 600 codas without a clan 0.7017 do not. The
  "none" group mixes unlabelled rows and is not a clan. Over the 7 named clans
  the count is 2 of 7.
- Accuracy < 0.80, so the planned verdict is **BROKEN**.

Other planned figures: without the largest block (CHL_N from 2000-04-09,
2,587 codas) accuracy is 0.7458. The median date scores 0.7500, and 18 of 256
dates score below 0.5. The margin share is 0.2605: 26% of codas have a
second-nearest template within a distance ratio of 0.8. The largest
confusions are 58→59 (133), 42→414 (132), 59→510 (130), 66→62 (112),
411→412 (105), 33→37 (103), 51→513 (99) and 313→36 (96). Most are neighbouring
types of one click count.

Secondary (planned, does not decide the verdict):

- **S1 leave-one-area-out:** 0.6501 pooled (count only 0.0720), and 0.7251 on
  library labels. Galápagos scores 0.5387 when trained on the other areas;
  2,005 of its 10,507 codas carry a type that no other area has 20 times.
  Other areas range from 0.1778 (EAS, 90 codas) to 0.8439 (ESP, 237).
- **S2 year split, reproduction of #1948:** 0.7376 on 10,544 library-label
  codas. This reproduces #1948's figure exactly. All codas give 0.6202,
  against 0.1017 for click count.

Independent recount (`hear_transfer_recount.py`, a separate program that reads
the CSV with the csv module and rebuilds blocks, folds, templates and the
bootstrap): 123 blocks, the same fold accuracies, 0.7515 (lower 0.7261), gain
+0.5992 (lower +0.5483), tempo +0.2108 (lower +0.1843), the same clan figures,
`RECOUNT VERDICT: BROKEN`.

## Post hoc diagnostics (after the verdict, not in the plan)

They ask whether the miss is about **new encounters** or about **the rule**.

| Diagnostic | Accuracy |
| --- | --- |
| (a) Planned rule, trained and scored on all codas (no split) | 0.7836 |
| (b) Same template rule on absolute gaps, block folds | 0.6865 (0.6654–0.7058) |
| (c) 5-nearest neighbours on absolute gaps, block folds | **0.8829** (0.8656–0.8986) |
| (d) 5-nearest neighbours on rhythm + log duration, block folds | 0.8538 (0.8326–0.8745) |
| (e) As (c), but random coda folds that split encounters | 0.9091 |

(b)–(d) intervals come from 1,999 block resamples. By clan, (c) gives FP
0.865, PALI 0.815, PO 0.902, REG 0.897, RI 0.885, SH 0.887, SI 0.907 and no
clan 0.855.

Reading: the planned rule tops out at 0.78 even on its own training codas.
On Dominica the same rule matches its own 2005–2012 training labels at 0.9775
and later years at 0.91 ([#1948 post hoc](../hear-catalogue/posthoc2.txt)). One mean template per type cannot
fit how the S02 types are cut. Those labels come from a clustering of the
whole archive, and a type there can be curved or several-lobed in gap space.
A rule that follows the training codas more closely recovers the labels on
unseen blocks at 0.88. For that 5-NN rule, scoring on unseen blocks rather
than on random coda folds costs 2.6 points, (e) against (c). This is a
different quantity from the 3.2-point in-sample gap of the planned rule. So the Pacific types are largely reproducible on
new encounters from rhythm and tempo. The single-template catalogue rule that
carried the Caribbean result does not transfer at the same bar. These
diagnostics were chosen after the verdict and k = 5 was not tuned or varied,
so they qualify the break and do not reverse it. Even (c) misses the 0.90
CONFIRMED line.

## Post hoc checks after a blind review (not in the plan)

A reviewer subagent that had not seen our reasoning read the branch, reran
every command and matched every quoted number. It found nothing that changes
the planned verdict. Its points and our responses follow. All earlier output
above is unchanged. The new checks are in `hear_transfer_review.py`. That
program reuses only the separately written recount code, not the main scorer
or the first post hoc script.

1. *The break tests the rule's fit, not transfer.* We agree. The in-sample
   ceiling now sits beside the verdict at the top of the page, and we propose a
   qualified status, not a withdrawal (see below).
2. *The recount covered only the primary.* Separate code (cKDTree 5-NN, csv
   reader) now recounts the in-sample ceiling, **0.7836**, and the 5-NN on
   absolute gaps, **0.8830** against 0.8829 (ties are broken by label in
   both, so one or two codas with equal distances differ). It also recounts
   S1, **0.6501**, and S2, **0.7376** on 10,544 library labels and 0.6202 on
   all codas. The recount's bootstraps use new seeds.
3. *The 5-NN comparison was not like-for-like.* The first 5-NN trained on
   every label, while the planned rule used library types only. Restricted to
   library types (≥ 20 training codas in the fold), with out-of-library labels
   counted as misses as in the plan:

   | Rule (block folds) | All codas | Library labels | Block 95% | Area 95% |
   | --- | ---: | ---: | --- | --- |
   | Planned template rule | 0.7515 | 0.7702 | 0.7259–0.7737 | 0.7209–0.7860 |
   | 5-NN, all labels | 0.8830 | 0.8893 | 0.8655–0.8985 | 0.8689–0.9089 |
   | 5-NN, library types only | **0.8678** | 0.8894 | 0.8511–0.8857 | 0.8567–0.8958 |

   Per named clan, 5-NN on library types gives FP 0.837, PALI 0.815, PO 0.898,
   REG 0.881, RI 0.881, SH 0.877 and SI 0.836: 7 of 7 reach 0.80. The planned
   rule reaches 0.80 in 2 of 7. Scored with the plan's P1, P2 and P4, the
   library-type 5-NN would be **QUALIFIED**. It fails P1, misses 0.90 and
   passes P4. k = 5 was not varied, and the rule was chosen after the verdict.
4. *Blocks are not fully independent.* Clans and social units recur across
   blocks. An **area-cluster bootstrap** (resampling the 23 `loc` values)
   widens the planned rule's interval to 0.7209–0.7860. That interval is still
   wholly below 0.80, so the planned verdict does not depend on the block
   bootstrap. Same-unit leakage would inflate accuracy, not lower it.
5. *Missing related PRs.* We add them below.
6. *The bar handling was inconsistent.* We now state one proposal in every
   record. By the plan the check fails this re-check. Because the rule cannot
   reach the break line even in-sample, we propose Hear stays at 3 of 4 with a
   qualified status. The maintainer decides, and `assets/progress.json` is not
   edited.
7. *Wording.* We now separate the 3.2-point and 2.6-point figures and note
   that "none" is not a clan.

Related open PRs added after review. None of them scores type recovery on
held-out Pacific encounters:

- #99 (T-99): patterns at click four forecast coda length on held-out dates
  and years. A length or ending forecast, not type assignment.
- #776 (T-776): a four-click rhythm template classifies sex across families
  at 39%. A different label (sex) and population, with templates as the
  method.
- #67 (W04): the fourth-click rule by Pacific clan. Coverage-limited and about
  length, not types.
- #1980 (T-1980): whether clan-specific tempo from typed 3–10-click S02 calls
  predicts long untyped calls. It uses the labels as given.

## What this does and does not show

- It re-checks the **Pacific half** of Hear · transferred with the rule that
  held in the Caribbean. That rule does not reach the Caribbean bar on unseen
  Pacific encounters, and it fails P4 in six of eight clan groups.
- Tempo matters in the Pacific too. Adding log duration to rhythm gains +0.21,
  so the status text's "and tempo" is supported.
- S02 labels come from one clustering of all S02 codas. Train and test labels
  are therefore not independent of each other. High agreement would only have
  shown that the partition is reproducible, not that the types are natural
  categories. The 26% margin share leaves the continuum rival open. This is
  the **settled** question and it is not tested here.
- Blocks are a proxy for encounters. The same group seen more than 3 days
  apart can sit in two folds, which would inflate accuracy. S1 (by area) is
  stricter and lower.
- It says nothing about who made each call, the other half of the Hear stage.

## Effect on the progress table

The **Hear** row's **transferred** check, which the table counts as passed,
fails this planned re-check. The pre-declared consequence is Hear 3 → 2 of 4,
subject to the maintainer. *Revised post hoc after review:* the rule's
in-sample ceiling (0.7836) is below the break line, and a like-for-like 5-NN
reaches 0.8678. We therefore **propose that Hear stay at 3 of 4 with a
qualified status**, for example: "Pacific types are recovered on unseen
encounters at 0.87 by a nearest-neighbour rule (post hoc) and at 0.75 by the
Caribbean template rule (planned)". We have not edited
`assets/progress.json`. The maintainer decides. A clean confirmation would need a nearest-neighbour or
mixture rule frozen in advance and scored on Pacific encounters outside S02,
or on S02 types relabelled by a team blind to the clustering.

## Reproduce

Set `D` to the folder holding `pacific_coda_data.csv`.

```sh
python3 -I experiments/hear_transfer.py $D/pacific_coda_data.csv
python3 -I experiments/hear_transfer_recount.py $D/pacific_coda_data.csv
python3 -I experiments/hear_transfer_posthoc.py $D/pacific_coda_data.csv
python3 -I experiments/hear_transfer_review.py $D/pacific_coda_data.csv
```

The last command was added post hoc after review. Expect R1 0.7836. Then the
table rows 0.7515 / 0.8830 / 0.8678 with the intervals above, 2/7 and 7/7
named clans, S1 0.6501, and S2 0.7376 and 0.6202.

Expect `VERDICT (Hear . transferred re-check): BROKEN` at 0.7515, S1 0.6501,
S2 0.7376, then `RECOUNT VERDICT: BROKEN`, then the post hoc lines (a) 0.7836
to (e) 0.9091. Each run takes about a minute. No manual step.
