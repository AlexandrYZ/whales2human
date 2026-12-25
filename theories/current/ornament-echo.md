# Ornament echo · After one whale's extra final click, the other whale's next coda carried one 2 times in 46, as often as chance

**The frozen rule's verdict is inconclusive (it abstained). No echo was seen, and "found" is not passed.** Reading the result as "not found" rather than "inconclusive" is a judgement made after seeing the result, explained under [Limits](#limits). An *ornament* is an extra final click on a coda (label of Sharma et al. 2024). This study asked whether one whale's ornamented coda makes it more likely that the next coda of a *different* whale is ornamented too. It looked at 1,177 turns in the Dominica dialogue table. In 46 turns the coda heard last was ornamented, and **2** of the answering codas were ornamented. Chance predicts **1.90** for those dates (P of 2 or more = 0.58). The forecast with the cue did no better than the whale's own history (−0.00008 bits per target, within-date permutation p = 0.46). The mirror comparison has no events: the heard coda had 0 echoes in 32 and the unheard one 0 in 34, against about 1.2 expected. It therefore cannot separate an answer from a shared moment. The plan required at least 5 echoes before it would score, so its verdict is **inconclusive**. That gate was badly designed: it abstains whenever there is no echo (see [Limits](#limits)).

Exploratory reanalysis of reused recordings · [plan](../../experiments/ornament-echo-plan.md) and scorer committed in `8de5351eb` before any outcome was computed · @aklto with Claude Code (Claude Opus 5.5) · Stage 4 Listener, check "found": **not passed**

## The question

Can the *sound* of one whale's coda forecast the *sound* of another whale's next coda? Copying of click count, type and tempo has been tested many times on these recordings and not shown ([question guide](coda-choice-summary.md)). The ornament is the one sound feature with a published link to another whale's behaviour ([T-1034](ornament-change.md)). That link is to the *timing* of chorusing. No earlier test asked whether the other whale's next coda carries an ornament itself.

- **Cue.** The authors' ornament label of H. H is the coda of another role that ended last before the target began, at most 10 s earlier.
- **Outcome.** The ornament label of the target T, which is the next coda of role B.
- **Baseline (what B already brings).** Whether B's own previous coda P was ornamented, B's ornament share so far in the recording, the number of its codas, the recording's ornament share so far, the time since P, T's position in its block and P's click count. P started before H and at most 60 s before T.
- **Mirror.** F is the caller's first coda after T began, starting within 10 s of T's end. B cannot have heard F before calling, so if F forecasts T as well as H does, the link is a shared moment and not an answer.
- **Clean turns only.** B did not call between H and T, and no other voice was still calling when T began.

## Result

| Reading | Turns | Ornamented cue | Ornamented target | Both | Expected (by date) | Gain, bits per target |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Primary, all 13 dates | 1,177 | 46 | 40 | **2** | 1.90 | −0.00008 (coefficient −0.11) |
| Mirror turns, heard cue H | 1,017 | 32 | 33 | 0 | 1.17 | −0.00363 |
| Mirror turns, unheard cue F | 1,017 | 34 | 33 | 0 | 1.47 | +0.00074 |
| Tag wearer is A or B | 803 | 28 | 26 | 0 | — | −0.00029 (coefficient −0.85) |

Eligibility: 3,840 codas. Excluded: 716 with no earlier coda from another role, 497 with that coda more than 10 s back, 936 where B had called in between, 380 with another voice still calling, 134 without B's own coda within 60 s. That leaves 1,177.

The five planned readings were all printed although the gate abstained. Readings 3 and 5 rest on subsets with **zero** cue-and-echo pairs. Their gains and coefficients come from penalised fits with no positive pair and are noise, not evidence in either direction. The per-date gains of reading 4 are dominated by +0.52 on 2 March 2015 and −0.56 on 24 April 2016, one echo each. 1 gain > 0 and coefficient > 0: no. 2 permutation p < 0.05: no (0.46). 3 heard beats unheard: no. 4 positive on more than half of the 4 dates with at least 3 cues: yes (3 of 4, with 2 March 2015 at +0.52 bits summed). 5 positive coefficient among wearer turns: no.

By date, the two echoes fall on 2 March 2015 (1 of 26 cues) and 24 April 2016 (1 of 2). No other date has one.

### Sensitivities (planned, not deciding)

- **S1 · recounted from click counts, without the authors' labels.** The cue is H having one click more than A's previous coda (within 10 s). The outcome is T having one click more than B's own previous coda P. Result: 1 of 54 cues followed, against 62 of 1,177 targets overall. The coefficient is −0.98. The held-out gain is +0.005 bits, but it comes from the *negative* direction, which is the opposite of an echo.
- **S2 · could one label depend on the other?** In 14 of the 46 cue turns, H and T differ by exactly one click. A label based on neighbouring codas could therefore compare H with T. This was not traced further. It affects at most 14 of the 46 cue turns.
- **S3 · without 2 March 2015:** 1 echo in 20 cues, gain −0.0015.
- **S4 · seven development dates:** 1 in 38. **Six later dates:** 1 in 8.
- **S5 · both cues together:** heard −0.69, unheard −0.65.

### Who called (credit)

Callers are the authors' local `Whale` roles. Joined to the retagged table (S19A) on recording and start time within 1 ms, 2,788 of 3,840 rows match. Role 1 agrees with the tag's own `Focal` flag on 2,628 of the 2,631 rows that carry it (3 rows have Focal = 1 on another role). This shows that the two tables agree on the wearer where they join. It does not show that the credit is right, because both tables come from the same project, and 1,052 rows do not join while 157 lack the flag. The credit among the other voices is not checked by this. In 805 scored turns both codas have a first inter-pulse interval (IPI) in S19A. It differs by at least 0.2 ms, a sign of two different body sizes, in 348 of them. The other 457 turns could involve two whales of similar size, or one whale split across two labels.

## Post hoc: what the zero can exclude

[Script](../../experiments/ornament_echo_posthoc.py), written after the frozen run. It does not change the verdict.

- The echo share after an ornamented cue is 2/46 = 4.3%, against 3.4% after other cues. The one-sided 95% upper bound is **13.1%**. This bound treats the 46 cues as independent. 26 of them come from one date, so the bound is optimistic.
- If a share q of ornamented cues had been answered by an ornament on top of the observed targets, the planned gate of 5 echoes would have been reached in 38% of draws for q = 5%, **83% for q = 10%**, 97.5% for q = 15% and 99.6% for q = 20%. Reaching the gate is not the same as passing the five readings.

If the cues were independent, an echo after more than about one ornament in seven would be unlikely on these recordings. They are not independent (clustered on one date, and turns are chained), so the true bound is wider. A rarer echo cannot be excluded.

## Post hoc after review (25 December 2026)

An independent reviewer read the branch. Its points and what was done:

- **Recount scope.** The recount ([`ornament_echo_check.py`](../../experiments/ornament_echo_check.py)) reproduces the exclusions, every cue-by-outcome table and the abstain verdict. It does **not** recompute the model readings 1, 2, 3 and 5, the sensitivities S1 and S3–S5, or the credit check. The verdict printed by the frozen rule follows from the counts alone. A `--posthoc` section now recomputes, with separate standard-library code, the date-stratified expectation (1.90), P(≥ 2) = 0.580 and the 13.1% bound ([output](../../experiments/ornament-echo-check-posthoc.txt)). The recount was written after the frozen run.
- **One call on two tags.** The scorer builds turns per recording, so one exchange logged on two same-date tags could appear twice. The new check flags a turn when T or H has the same click count and every interval within 2 ms of a coda on another tag of that date: 192 of 1,177. Dropping all of them, including the copy that would be kept, leaves **2 echoes in 42 cues against 1.86 expected (P ≥ 2 = 0.568)**. The first version of this check had a lookup bug and found 0; it was fixed before reporting.
- **Chained turns.** One coda can be the target of one turn and the cue or own-history coda of the next. The permutation does not resample exchanges. This is not fixed, so p = 0.46 is approximate.
- **Cue in the baseline.** Feature 4 (the recording's ornament share before T) includes H itself. This matches the plan but slightly weakens the incremental gain of the cue, a bias toward no effect.
- **Counts.** The label file holds 151 ornamented rows; T-1034's 150 is the number entering the published comparison. Before freezing, the author had read T-1034's date table (2 March 2015 holds 67), which is why S3 exists.
- **Timeline.** The plan and scorer were committed (`8de5351eb`) before the scorer was first run. Git cannot prove that order. The recount, the post hoc script and this section came after the result.
- **Withdrawn.** An earlier draft said about 150 cues would detect a 10% echo share. No script computed that, so it is withdrawn.

## Limits

- **The abstain gate counted the effect itself.** It required at least 5 targets that were both cued and ornamented. With no echo the expected count is about 2, so the gate abstains whenever the effect is absent. A gate on the number of cues alone, which was met (46 ≥ 20), would have led to scoring, and all but one of the five readings went against an echo. Read "inconclusive" as "no echo seen, power for a rare echo low". This is a flaw in the plan, kept as frozen.
- **Reused recordings.** All 13 dates have been used, including by T-1034 for ornaments. This is a reanalysis, not a replication. The planned outcome could pass "found" at most.
- **A recorder is not a listener.** That B's tag (or A's) recorded H does not show that B heard it. Roles are retrospective labels; see the credit check above.
- **The authors' ornament labels** cannot be regenerated from the paper's sentence (T-1034 recovered 126 of 151). S1 uses a rule that can be recomputed and agrees: no echo.
- **Units are not independent.** One cue H can precede targets of two roles, and turns within one exchange share state. The permutation keeps dates and B's previous label fixed but does not resample exchanges.
- **The mirror needs the caller to call again after T.** That is less likely at the end of a sequence, where ornaments cluster.

## What would change this

An echo should be looked for on recordings outside S01 with callers identified separately, for example the May 2018 tags (S04) or the 2023 birth encounter (S05). Recompute the ornament rule before reading them. Gate on the number of cues, with the size set by a planted-echo simulation run before reading the new data, and keep the unheard mirror.

## Replay

```sh
D="$HOME/whales-data"
python3 -I experiments/ornament_echo.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --ornaments "$D/S01/ornaments.p" --retag "$D/S01/retag.csv"
python3 -I experiments/ornament_echo_check.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --ornaments "$D/S01/ornaments.p"
python3 -I experiments/ornament_echo_posthoc.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --ornaments "$D/S01/ornaments.p"
python3 -I experiments/ornament_echo_check.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --ornaments "$D/S01/ornaments.p" --posthoc
```

The last command was added after review ([output](../../experiments/ornament-echo-check-posthoc.txt)).

Expected outputs: [score](../../experiments/ornament-echo-score.txt), [independent recount](../../experiments/ornament-echo-check.txt) (standard library, written separately; identical exclusion counts and tables), [post hoc](../../experiments/ornament-echo-posthoc.txt). The first command runs 2,000 shuffles and takes a few minutes.

Sources: [S01](../../SOURCES.md#s01-dominica-dialogues) Sharma et al. 2024 dialogue table and ornament labels (Project CETI, Dominica Sperm Whale Project); [S19A](../../SOURCES.md#s19a-retagged-deployment) for the credit check only.
