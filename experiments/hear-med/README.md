# Mediterranean coda types and the rhythm-and-tempo recipe (re-check of Hear · transferred)

Owner @aklto, with Claude Code (Opus 5.5). [Plan](plan.md), committed before
any classification was run. Scorer [`hear_med.py`](../hear_med.py), separately
written recount [`hear_med_check.py`](../hear_med_check.py), post hoc
diagnostics [`hear_med_posthoc.py`](../hear_med_posthoc.py). Printed output:
[output.txt](output.txt), [check.txt](check.txt), [posthoc.txt](posthoc.txt).

**Verdict by the plan: BROKEN in this population.** Templates of rhythm and
tempo frozen on 2003–2009 Mediterranean codas assign the published type of
**1,284 of 1,755** codas from 2013–2021 visits (**73.2%**, 95% date-bootstrap
interval 69.3–77.3%), below the plan's break line of 80% and far below the
90% bar that the Caribbean re-check ([#1948](https://github.com/DenisSergeevitch/whales2human/pull/1948))
met. Like for like (post hoc after review): 74.0% of the 1,734 codas with a
library label here, against 91.3% in #1948; 73.2% of all codas here, against
89.9% there. The rule still beats click count by a wide margin (+56.1 points, interval
+47.9 to +63.8), and tempo adds to rhythm (+27.9 points). Post hoc, the same
recipe scores only 76.7% even on the codas it was fitted on, so the shortfall
is not a change between years: the published Mediterranean types overlap more
than nearest-template rhythm-and-tempo categories can separate. The source
model's own mean certainty in its labels (`codamax`) is 0.84.

**What this does to the progress table.** Hear stays at 3 of 4. The
transferred step rests on the Pacific catalogue, which this study does not
touch. What does not generalise is the wording "codas sort by rhythm and
tempo" read as a property of every catalogue: in a third population, labelled
by another team with a model, the recipe that held in Dominica misses one coda
in four. I flag the Hear row (stage 1, check *transferred*) for the
maintainer; I do not lower it, because the Pacific evidence is unchanged.

## Data

[S782M](../../SOURCES.md#s782m-mediterranean-dialects), Hersh, Alexiadou,
Brotons, Cerdà, Pirotta, Frantzis and Rendell (2026), `mediterranean_codas.csv`,
SHA-256 `67148f6e…2d71`, verified. 5,291 rows; one invalid (line 4382, an
interval ≤ 0 within the click count) and 19 duplicate copies (same area,
date, file, click count and every interval) were dropped, leaving 5,271.
[T-1925](../../theories/failed/tempo-repeats.md) counted 38 duplicates with a
looser key that does not include `file`; the plan's key is stricter.

| Split | Train codas | Test codas | Test date clusters | Library types |
| --- | ---: | ---: | ---: | ---: |
| Primary, ≤ 2009 → ≥ 2013 | 3,516 | 1,755 (BAL 1,427, HEL 328) | 66 | 23 |

Test codas whose published label is not in the library (fewer than 20
training codas): 21, all necessarily wrong. The 11 abstained codas (no
library type with that click count) are among these 21 (post hoc after
review), so 21 codas, not 32, are wrong by construction. On the 1,734 codas
with a library label the rule gets 1,284 = **0.7405** (post hoc after review;
#1948's like-for-like Dominica figures are 0.9128 on library labels and
0.8991 on all codas).

## Primary result (time split)

| Rule | Correct | Accuracy |
| --- | ---: | ---: |
| Rhythm and tempo (planned rule) | 1,284 / 1,755 | 0.7316 (0.6929–0.7732) |
| Rhythm only | 794 | 0.4524 |
| Tempo only | 757 | 0.4313 |
| Click count only | 300 | 0.1709 |

| Criterion | Needed | Observed | Pass |
| --- | --- | --- | --- |
| P1 | ≥ 0.90, lower bound ≥ 0.85 | 0.7316, 0.6929 | no |
| P2 | gain over count ≥ 0.10, lower bound > 0 | +0.5607, +0.4786 | yes |
| P3 | tempo adds ≥ 0.02, lower bound > 0 (applicable: rhythm-close pairs 41/43, 43/46, 45/48) | +0.2792, +0.2253 | yes |
| P4 | every date with ≥ 30 codas ≥ 0.80 | 13 of 20 below | no |
| Break line | accuracy < 0.80 or P2 lower bound ≤ 0 | 0.7316 | **broken** |

By area: Balearic 1,029/1,427 (72.1%), Hellenic 255/328 (77.7%). By click
count (rule / count-only / n): 3 clicks 154/96/176, 4 clicks 980/108/1,371,
5 clicks 68/29/97, 6: 37/31/43, 7: 23/14/25, 8: 19/19/22, 9: 3/3/10,
10: 0/0/11. The errors sit in the nine four-click types: the largest
confusions are 43→46 (107), 43→42 (63), 46→43 (45), 46→48 (27), 43→47 (25).
The worst date with at least 30 codas is Balearic 24 July 2018 (19 of 43). Every date's count is in
[output.txt](output.txt).

## Sensitivities named in the plan (descriptive)

| Variant | Accuracy | Verdict by the plan's rules |
| --- | ---: | --- |
| S1 clean rows only | 1,232/1,648 = 0.7476 | broken |
| S2 test codas with `codamax` ≥ 0.90 | 821/972 = 0.8447 (0.7712–0.9234) | qualified |
| S3 published `duration` column | 1,286/1,755 = 0.7328 | broken |
| S4a area, Balearic → Hellenic | 510/2,538 = 0.2009 | broken (1,946 test labels not in library) |
| S4b area, Hellenic → Balearic | 1,273/2,733 = 0.4658 | broken (1,025 test labels not in library) |
| S5 nearest/second distance ratio > 0.8 | 13.4% of 1,712 codas | — |

Even restricted to the labels the source model is surest of, the rule stays
below 0.90 (S2). The area splits mostly measure the dialect difference: most
types of one area have fewer than 20 codas in the other.

## Independent recount

[`hear_med_check.py`](../hear_med_check.py) was written separately (pandas and
numpy, no shared code), reads the same file, and recomputes exclusions,
templates, all four criteria and the verdict for the primary split and both
area splits. It reproduces every count: invalid line 4382, 19 duplicates,
1,284/794/300 of 1,755, P4 13 of 20 below, and BROKEN on all three splits.
Its bootstrap draws and percentile index differ, so lower bounds differ in
the fourth decimal (0.6938 against 0.6929). See [check.txt](check.txt).

As first committed, the recount did not recompute the P3 applicability
rule (it assumed close pairs exist) and did not cover S1–S3. **Post hoc after
review**, it now recomputes the rhythm-close pairs (41/43, 43/46, 45/48, the
same as the scorer), S1 (0.7476, broken) and S2 (0.8447, qualified). S3, S5
and the post hoc diagnostics are not recounted; none of them decides the
verdict.

## Post hoc diagnostics (written after the planned result was seen)

| Diagnostic | Accuracy |
| --- | ---: |
| D1a templates fitted and scored on all 5,271 codas | 0.7668 |
| D1b fitted and scored on the test years only | 0.7379 |
| D1c fitted and scored on the training years only | 0.7639 |
| D2 absolute intervals instead of rhythm + tempo, time split | 0.6729 |
| D3 mean `codamax` of test codas (train) | 0.8405 (0.8500) |

D1 shows that the planned rule loses only about 3.5 points between fitting
years and later years (76.4% → 73.2%). The miss is the recipe, not drift:
equal-weight nearest-mean templates in rhythm and log-duration cannot
reproduce the source's model-based partition of four-click codas, even
in-sample. For contrast, the same rule matched the Dominica catalogue's own
2005–2012 training labels on 0.9775 ([#1948 post hoc](../README.md#the-dominica-catalogue-on-later-tags)),
and its exploratory Pacific year split gave 0.7376 on 10,544 S02 codas
(clans are confounded with years there, so that miss is not cleanly a
recipe miss). So
the recipe reaches the Caribbean bar only in Dominica; in the Pacific (the
basis of the transferred step) and now the Mediterranean it lands near 0.74.
D3: the source model gives its own labels an average maximum probability of
0.84, below the 0.90 bar. *If* those probabilities are calibrated, the
published types overlap even under the model that made them. Calibration is
not checked here, so this is a hint, not a finding (wording softened post hoc
after review).

## Limits

- The labels come from a model fitted by the source authors to all years
  together, so the test years helped place the boundaries. This favours the
  rule; it still missed.
- The recipe is the one #1948 froze for Dominica (equal priors, pooled
  standard deviation per feature). A classifier that copies the source's
  model (for example its mixture on intervals) would agree better; that would
  test reproduction of a model, not whether codas fall into rhythm-and-tempo
  categories the way the Caribbean ones do.
- The 0.90 and 0.80 lines were set for the Caribbean re-check. With 9 types of
  four clicks against Dominica's few, the Mediterranean task is harder; the
  plan kept the same lines on purpose. "Broken" therefore means "misses the
  bar that held in Dominica", not a threshold calibrated to this catalogue
  (stated post hoc after review).
- Codas, not whales, are the unit. Bootstrap clusters are area-dates (66 in
  the test); visits (`grpvar`, 65): one Balearic visit (52) spans two dates,
  both in the test (post hoc after review). The same units and clans recur in
  training and test years; this favours the rule.
- P4's "eligible codas" was implemented as all test codas of a date,
  including abstained and out-of-library ones (clarified post hoc). Excluding the
  21 such codas could at most drop a date from the ≥ 30 set; with 13 of 20
  dates below 0.80, including dates of 221 and 126 codas, P4 fails either way.
- These dates were used before for timing questions (T-805, T-1925, T-2124,
  T-2459 and others), never to choose a coda-type assignment rule. They are
  not in [which recordings count](../README.md#which-recordings-count),
  which covers the launch data.
- Timeline: git shows the plan commit (`dfcabd9ea`) before the scorer and
  results commit (`5daae04cc`) and the plan unchanged between them; git shows
  order, not that nothing was run in between. The scorer was written after the
  plan commit.
- The Dominica (0.9775 in-sample) and Pacific (0.7376) comparators are quoted
  from #1948, not recomputed here.

## Commands

```sh
python3 -I experiments/hear_med.py --codas <data>/S782M/mediterranean_codas.csv
python3 -I experiments/hear_med_check.py <data>/S782M/mediterranean_codas.csv
python3 -I experiments/hear_med_posthoc.py --codas <data>/S782M/mediterranean_codas.csv
```

Run time is about a minute each. Input: S782M as above, nothing else.
