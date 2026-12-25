# [NEW] · Pulse spacing or turn order? Two tags give the caller's place, but too few calls switch place

@aklto with Claude Code (Opus 5.5) · PR to be opened · 2026-12-25 · [Plan, committed before any score](../../experiments/tag-position-voice/plan.md) · [Replay](../../experiments/tag-position-voice/README.md)

**Undecided by the planned rule. The test needed 30 cases; the planned limits gave 0 and the revised ones 20.** In those 20 the last caller was right more often than the pulse spacing (19 against 16). In only one case had the other place called last. The spacing was right there, but that call overlapped the coda, so it was no real turn ([after review](#post-hoc-after-review-2026-12-25)). So this material cannot rule out turn order. **The HEAR progress bar stays at 3 of 4.**

## Why ask

[T-2686](../../discoveries/who-clicks.md#codas-off-hawaii) showed that pulse spacing names the caller of a coda off Hawaii, checked by direction. But the guess "the whale whose last readable call came later calls again" was right just as often, 41 of 46. Turn order is the rival that stage 1 ("who made each call") still has to rule out for codas. Only cases in which the *other* whale called last can separate the two.

## What was done

- **Calls.** [S19A](../../SOURCES.md#s19a-retagged-deployment) codas logged on both tags of one day, joined by equal click count and click gaps within 2 ms, unique both ways. Three tag pairs have 10 or more such links: 29 April 2014 (sw119a/b, 75), 31 March 2015 (sw090a/b, 176) and 1 April 2015 (sw091a/b, 60). sw078a–c and sw133a/b have 9 each and drop out. In total 311 links, 285 with a pulse spacing both tags read alike (within 0.15 ms).
- **Place, the reference.** The difference in arrival time at the two tags, minus the median of nearby links (the clock). A whale cannot be in two places within seconds. So calls whose delays differ by many milliseconds come from different whales, and calls with the same delay come from one place. No labels and no pulse spacing are used for this.
- **Does it measure place?** It does, checked after the score against labels the test never used. Codas that S19A credits only to tag A's wearer reached tag A first 44 times and tag B first 4 times (51 in between). Codas credited only to B's wearer reached B first 20 times and A first 7 (28 in between). ([output](../../experiments/tag-position-voice/sensitivity.txt))
- **Score.** For a coda, take the last readable call from the same place (at most 30 s before) and the last one from another place (at most 60 s before). The spacing is right if the coda's spacing is nearer to the same-place call. The last readable caller is right if the same-place call came later.

## Result

| Limits for "same" and "other" place | Cases (tag pairs) | Spacing | Last readable caller | Other place called last: spacing |
| --- | --- | --- | --- | --- |
| **Planned:** ≤ 2 ms, ≥ 6 ms | **0** | | | |
| **Revised before the score (R1):** ≤ 0.5 ms, ≥ 1.5 ms | **20** (3) | **16, 80%** (50 to 100) | **19, 95%** | **1 of 1** |

In brackets: 95% of draws resampling connected groups of cases that share calls (11 groups). Spacing minus last caller: −15 points (−50 to +6). Without 1 April 2015: 7 against 8 of 8. ([output](../../experiments/tag-position-voice/result-r1.txt), [planned limits](../../experiments/tag-position-voice/result-planned.txt))

**Why R1.** The delays turned out small: 223 of 311 lie within ±1 ms (10th to 90th percentile −1.46 to +1.54 ms, extremes −14.2 and +3.2; the plan's note, written from a rough look, says "about −1.8 to +2.0"). So the wearers were mostly a metre or two apart and the planned 6 ms rarely occurs. That was seen before any spacing was compared. The limits were revised and committed before the score (`35157f9c9`). The plan said to take the verdict from R1 if the planned limits gave too few cases. Both are short of the 30 cases needed (P1), so the verdict is **undecided**.

| Pass condition | Needed | R1 | |
| --- | --- | --- | --- |
| P1 cases | ≥ 30 on ≥ 3 pairs | 20 on 3 | not met |
| P2 spacing right | ≥ 75%, lower limit > 60% | 80%, 50% | not met |
| P3 spacing beats last caller | lower limit > 0 | −0.50 | not met |
| P4 other place called last | n ≥ 10, ≥ 70%, p ≤ .05 | 1 of 1 | not met |
| P5 without the largest date | difference > 0 | −0.125 | not met |

**Counted after the score** ([sensitivity](../../experiments/tag-position-voice/sensitivity.txt)): across 36 settings (limits 0.3/1, 0.5/1.5, 1/3, 2/6 ms; windows 15/30, 30/60, 60/120 s; spacing agreement 0.10, 0.15, 0.25 ms) the cases in which the other place called last are **0 to 4**. Six settings give no case. In 24 of the other 30 the last caller is right at least as often as the spacing. The spacing leads by one case in the six settings with the shortest windows (15/30 s), on 5 to 13 cases. Where windows are long the spacing falls (23 of 41 against 39 of 41 at 0.5/1.5 ms, 60/120 s). There the "same place" often holds another whale, because 0.5 ms covers about 0.75 m of path difference and whales move.

## What it shows and what not

- **It does not rule out turn order, and it does not rule it in.** Here the codas come in runs from one place. Within a minute the other place almost never calls last, so the last caller is nearly always right by construction. Of the 19 cases in which the same place called last, the spacing names it in 15.
- **The two-tag delay is a promising proxy for the caller's place** (wording narrowed after review). For wearers it agrees with the S19A wearer labels in 64 of 75 decided labelled cases (44 + 20 of 48 + 27). It costs no audio and uses no pulse spacing. Its limit is resolution: wearers within a metre or two give delays of the size of the timing noise, about 0.5 ms here.
- **Chance is not 50% here.** Spacings from other dates give 27%, because the spread of spacings differs between dates. The plan's expectation of 50% was wrong. That does not change the verdict.
- **Reused recordings.** The S19A dates are reused material. T-2686 checked spacing against the S19A labels after its score ([dominica.txt](../../experiments/who-clicks/dominica.txt)). This study adds a new reference, not new observations.
- **One agent.** The second program ([recount.py](../../experiments/tag-position-voice/recount.py)) was written by the same agent from the plan, without importing the scorer. It checks the code, not the choices. It gives the same links (60, 75, 176) and the same cases (0, then 20: spacing 16, last caller 19, other place last 1).

## Post hoc after review (2026-12-25)

A blind reviewer read the branch. These changes came after the score and after that review. Earlier outputs are unchanged, and the verdict (undecided) does not change.

- **The single case where the other place called last is not an alternating turn.** Its other-place call began 0.4 s before the coda (1 April 2015, t = 15171.07), so the two calls overlap. **So this test has no case of real alternation.** The "1 of 1" says nothing about turn order.
- **One train carries most of 1 April.** 7 of that date's 12 cases are one run of codas (t = 15171 to 15198). Each takes the previous coda as its own-place call, and all share one other-place call. The group bootstrap treats them as one unit (11 groups for 20 cases). Within the run the delay drifts from −2.7 to −3.3 ms, more than the 0.5 ms "same place" limit allows between the first and the last coda. So a moving whale can leave its own place class within half a minute.
- **"Place" is a delay class, not a position.** Equal delay means a hyperbola of positions, so two whales can share it. 1.5 ms is about 2 m of path difference, close to the noise. The page and the PR now call the reference a delay proxy for place. For calls of third whales it has no check at all.
- **Rivals not given before:** coda duration (pace) was right in 15 of 20, the last caller of any readability in 14 of 20 ([output](../../experiments/tag-position-voice/result-r1.txt)). Coda duration does nearly as well as the spacing (16).
- **The label check, by the second program too** ([recount-review.txt](../../experiments/tag-position-voice/recount-review.txt)), gives the same table. Codas with only A's label reached A first 44 times and B first 4. With only B's label: B first 20 times, A first 7. With both labels (double credit): B first 21 times, A first 1. Unlabelled: 20 and 23. "Middle" (|δ| ≤ 0.5 ms) is excluded throughout: 51, 28, 29 and 63. So the delay agrees well with A's labels and less well with B's. The double credits lean to B's side, which would fit B's wearer calling.
- **Links of every same-day pair:** sw078a–c 9, sw078b–c 4, sw078a–b 0, sw133a–b 9, sw100a–b 1, sw106a–b 0, sw114a–b 0. Unreadable links (no spacing on one view, or the views more than 0.15 ms apart): 5 of 60, 10 of 75, 11 of 176.
- **Reused dates.** All three dates enter many earlier S19A studies, for example [T-896](../failed/heard-count.md) and [T-902](../failed/arrival-order.md), which use all tags but sw133b. 31 March and 1 April 2015 are consecutive days and may share whales. So the three pairs are not three independent encounters.
- **Recount scope.** The second program now recomputes links, cases, spacing, the last caller, P1, the per-pair links and the label table. It does not recompute the bootstraps or the 36-setting sensitivity table. These rest on `score.py` alone, and neither decides the verdict.

## Next

A test of turn order needs calls in which the other whale called last. On two tags these are rare because wearers that call together swim close together. A pair of tags on whales tens of metres apart, or an array, during exchanges in which the callers alternate within seconds, would give such calls. Freeze the limits on the delay spread of one date and score the others. The delay check of the labels above is the cheapest first look at any new two-tag date.
