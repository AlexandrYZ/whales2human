# [NEW] · Pulse spacing or turn order? Two tags give the caller's place, but too few calls switch place

@aklto with Claude Code (Opus 5.5) · PR to be opened · 2026-12-25 · [Plan, committed before any score](../../experiments/tag-position-voice/plan.md) · [Replay](../../experiments/tag-position-voice/README.md)

**Undecided by the planned rule. The test needed 30 cases; the planned limits gave 0 and the revised ones 20.** In those 20 the last caller was right more often than the pulse spacing (19 against 16). In only one case had the other place called last, and there the spacing was right. So this material cannot rule out turn order. **The HEAR progress bar stays at 3 of 4.**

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
- **The two-tag delay is a usable caller reference.** It agrees with the S19A wearer labels in 64 of 75 decided labelled cases (44 + 20 of 48 + 27). It costs no audio and uses no pulse spacing. Its limit is resolution: wearers within a metre or two give delays of the size of the timing noise, about 0.5 ms here.
- **Chance is not 50% here.** Spacings from other dates give 27%, because the spread of spacings differs between dates. The plan's expectation of 50% was wrong. That does not change the verdict.
- **Reused recordings.** The S19A dates are reused material. T-2686 checked spacing against the S19A labels after its score ([dominica.txt](../../experiments/who-clicks/dominica.txt)). This study adds a new reference, not new observations.
- **One agent.** The second program ([recount.py](../../experiments/tag-position-voice/recount.py)) was written by the same agent from the plan, without importing the scorer. It checks the code, not the choices. It gives the same links (60, 75, 176) and the same cases (0, then 20: spacing 16, last caller 19, other place last 1).

## Next

A test of turn order needs calls in which the other whale called last. On two tags these are rare because wearers that call together swim close together. A pair of tags on whales tens of metres apart, or an array, during exchanges in which the callers alternate within seconds, would give such calls. Freeze the limits on the delay spread of one date and score the others. The delay check of the labels above is the cheapest first look at any new two-tag date.
