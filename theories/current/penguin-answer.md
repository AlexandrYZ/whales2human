# T-2765 · Penguin groups that have answered a played call are more often the next to come, but most answers are not followed

**Yes, by the planned test.** A boat played a penguin's call to 139 groups of African penguins at sea. 23 groups swam towards it. **17 of these 23 had already called back** at least a second before they set off. Among the groups still waiting at the same moments, 8.9 of 23 would have (p .001).

**But an answer promises little.** 19 of the 76 groups that answered came (25%), against 4 of the 63 silent ones (6%). **Three of four answers were not followed by an approach** within the minute.

**It did not improve a forecast on unseen dates.** Asked at 5 seconds "who will still come?", the forecast with the answer was no better than without it (−2.0% of the error, −6.5 to +0.5). So we do not claim that an answer *forecasts* the move on new days.

**What it does not show.** That the answer causes the approach, or means "I am coming". A group that is simply more alert may both call and come. We could not exclude that. And this is about penguins. It says nothing about whales by itself.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2765](https://github.com/DenisSergeevitch/whales2human/pull/2765) · 24 December 2026 · [plan, public before the score](../../experiments/penguin-answer/plan.md) (`9d8ca42c3`) · [output](../../experiments/penguin-answer/output.txt) · [checks after the score](../../experiments/penguin-answer/after.txt) · [plain recount](../../experiments/penguin-answer/check.txt) · [replay](#replay)

## Why penguins

The project asks whether a sound tells what another whale does next. With whales nobody chooses the first call, so it may only echo what the listeners were about to do. Here people chose the call and the moment.

Andréa Thiebault and her colleagues did this in False Bay, South Africa, on 12 days of June 2022. They [showed](https://doi.org/10.12688/openreseurope.24618.1) that penguins call back to a played call and sometimes swim towards it, and hardly react to a control sound of waves. The field work, [the table](https://doi.org/10.5281/zenodo.21376649) and those results are theirs (Thiebault, Huetz, Aubin, Pichegru, Carpenter-Kling, McInnes and Charrier; not yet peer reviewed). They studied each reaction alone. Their Figure 2 shows the combinations as coloured bars. New here is the question whether one reaction goes before the other, and more often than chance.

## Result

| | Seen | Compared with | Link | p |
| --- | ---: | ---: | ---: | ---: |
| **Planned: had the comers already answered?** | **17 of 23** | **8.9 of 23** among groups still waiting | an answer makes the next approach about **5 times** as likely | **.001** |

- Kind of played call, activity, group size, distance and calls in the minute before are held equal.
- The excess is there on all 11 dates that had an approach. With 11 dates, .001 is the smallest p this test can give.
- **The strength is poorly known.** The planned range starts at 2.5 times and has no upper end. A usual formula, used after the score, gives 1.7 to 13 times.
- The planned rule for "no" was a link clearly below half of the geese's. Ours is about half of it.

| 139 groups that heard a call | Came | Did not come |
| --- | ---: | ---: |
| Answered | 19 | 57 |
| Silent | 4 | 59 |

## Can something else explain it?

The first six rows were planned, without a vote. The others were chosen after the score.

| Other explanation | Check | Outcome |
| --- | --- | --- |
| **Some groups are more alert** | Head lifting in place of the answer | It foretells the approach too: 3.7 times, p .03 |
| | Head lifting held equal | The answer keeps 3.7 times, p .001 |
| | Those that called before the playback left out | 6 times, p .004 |
| Birds call while they swim | Which came first, in the 19 groups that did both | Answer first in 17, together in 1, approach first in 1 |
| Near groups do both | Distance and size held equal | 5 times, p .001 (this is the planned row above) |
| The two happen together | Only answers at least 3 s before the approach | **Weaker: 2.7 times, p .14** |
| Head lifting is timed too | Head lifted *by then* and answered *by then*, side by side | Answer 3.9 times, head 2.7 times |
| Near groups do both, in a crooked way | Up to 60 m: 12 of 32 answering groups came, 4 of 30 silent ones | 3.7 times, p .04 |
| | Beyond 60 m: 7 of 44, against 0 of 33 | p .06 |
| Birds that react to any sound | Only groups that ignored the control sound | 5.5 times, p .004 |
| It is about the day | Answers shuffled among groups of the same date | p .006, one-sided |
| | The same, within date and activity | p .025, one-sided |
| It is about the recording played | The same, within the played recording | p .022, one-sided |

**Alertness stays open.** We made up penguins with no link between answer and approach, but with a hidden alertness that drives both. A middling one gives an excess as large as ours in 13% of tries, a strong one in 92%. Head lifting is only a rough sign of it, so holding it equal does not settle the matter.

**That the answer comes first is weak evidence by itself.** Penguins call sooner than they swim: half of all answers begin within 2.9 seconds, half of all approaches within 8. This is why the test compares with groups still waiting. The mirror test (does an approach foretell an answer?) has too few late answers to tell anything, as the plan said.

**The link is mostly quick** *(after the score)*. 9 of the 17 approaches began 1 to 5 seconds after the answer. That fits one burst of excitement that brings out both, as well as an answer followed by a move.

## Why did the forecast fail?

At 5 seconds many groups had not made up their minds. Of 83 still silent, 8 came later, close to the share of the 48 that had answered (7). Four of these 8 answered just after the mark and only then came. *After the score*, at 8 seconds, it is 2 of 69 against 9 of 58, and the forecast gains 3.5%. We chose that moment after seeing the data, so it counts as a lead, not a result.

With a true link of this size the planned forecast would have improved in 65% of made-up trials. So its failure is no strong evidence against the link. It does mean that we have not shown a forecast.

## How this stands beside geese and whales

| | Did the move, after an answer | after silence | Error taken off on unseen dates |
| --- | ---: | ---: | ---: |
| [Geese](https://github.com/DenisSergeevitch/whales2human/pull/2755): neighbour flies along | 79% | 16% | +23% (−9 to +50) |
| Penguins: group comes, answered at any time *(after the score)* | 25% | 6% | +2.1% |
| Penguins: group still to come at 5 s *(planned)* | 15% | 10% | −2.0% (−6.5 to +0.5) |
| Sperm whales: did a companion just move? ([T-2544](../failed/companion-gain.md)) | | | +0.5% (−1.5 to +2.6) |

The whale line is about moves, not calls. **The lesson:** a link can be clear in a planned test and still add next to nothing to a forecast, when the move is rare. A whale study that looks only at forecast gain could miss a link like this one.

**How much data does it take?** *(After the score.)* If new dates were like these, 6 dates would give a yes in 40% of tries, 8 in 80%, 12 in 95%. This rests on our own 12 dates and is likely too rosy.

## Limits

- **The unit is the group.** The times belong to the first bird that called and the first that swam. These may be two birds. Of the 15 single birds 14 answered, 4 of them came, and the one silent bird stayed.
- "Came" means towards a boat with a loudspeaker, seen by eye on video. "Silent" means that the microphone caught no answer. A faint answer far off could be missed.
- We do not know whether the people who timed the answers knew which groups came.
- 23 approaches in one bay in one month. No group came to the control sound, so the link cannot be compared between call and control.
- Wind is not in the table. The authors went out only in light wind.

## What next

The same 23 films could show whether **the bird that called is the bird that swam**, and whether it had turned towards the boat before it called. That would separate an answer from mere alertness. For whales: a played call to many listeners of known identity, with the answer and the next move timed for each animal.

## Checks

`check.py` counts again in plain Python, without the scoring program's code: the same 19, 57, 4 and 59, the same 17 against 8.86, the same p. Compared only with waiting groups of the same activity and kind of call it is 17 against 10.4. It was written by the same agent. **No second agent and no person has checked this page yet.**

## Replay

Download `Data02_AfricanPenguins_playbacks_data.csv` from [Zenodo 21376649](https://doi.org/10.5281/zenodo.21376649) (CC BY 4.0; the program checks the SHA-256). Python with numpy, seconds to two minutes each:

```sh
cd experiments/penguin-answer
python3 -I penguin.py Data02_AfricanPenguins_playbacks_data.csv score     # output.txt
python3 -I after.py Data02_AfricanPenguins_playbacks_data.csv penguin.py  # after.txt
python3 -I check.py Data02_AfricanPenguins_playbacks_data.csv             # check.txt
python3 -I penguin.py Data02_AfricanPenguins_playbacks_data.csv trial 1000 # trial.txt
```
