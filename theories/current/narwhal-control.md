# T-2797 · Would our rules notice narwhals that are known to stop hunting near a ship?

**One of four did.** Tagged narwhals almost stop hunting when a ship with air guns comes near. That is [known](https://doi.org/10.1098/rsbl.2021.0220), and not our finding. We ran rules of this project on them that had said "no" or "not seen" for other whales. The loss is huge (93% of the hunting sounds gone), and still only one rule saw it.

**Two reasons, both in the rules:**

- **They ask for a whale that was still hunting just before.** The narwhals had often stopped by then. So three of the four rules could score only 2 to 4 of 16 to 22 events.
- **The ship rule ([T-2706](https://github.com/DenisSergeevitch/whales2human/pull/2706)) also asks that more be missing after the ship than before it.** A whale that stops while the ship is still coming fails this test, however many ships there are.

**Mixed with other whales, the loss mostly disappears.** A recorder hears near and far whales together. With two or five other narwhals added, the two recorder rules that we can judge saw the loss in 4 to 9 of 100 draws.

**How small a loss would they see?** With as many ships as here, not even this one safely. With eight times as many, two rules see it, and none reliably sees half of it.

**What this means here:** a "no" from one of these recorder rules speaks against a reaction that empties the *whole* table. It says little about the one whale that was near.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2797](https://github.com/DenisSergeevitch/whales2human/pull/2797) · 25 December 2026 · [plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/52276de1a1eb09a6a9e078c35f330d2871799ce4/experiments/narwhal-control/plan.md) · [score](../../experiments/narwhal-control/results/score.txt) · [trials](../../experiments/narwhal-control/results/trials.txt) · [checks after the score](../../experiments/narwhal-control/results/after.txt) · [second count](../../experiments/narwhal-control/results/check.txt)

## The question

Pages here say that sperm whales did not go quiet after a ship, after pilot whales or under sonar. Is that a calm whale or a blunt tool? To find out, one runs the tool on a whale that is known to react. The project tried this three times with sperm whales and sonar ([T-89](../failed/positive-control.md), [T-478](../failed/sonar-rate.md), [T-1417](../failed/continuous-pos-control.md)) and never passed.

**The known reaction.** [Tervo and others (2021)](https://doi.org/10.1098/rsbl.2021.0220) put tags on six narwhals off East Greenland and sent a ship with air guns past them. They counted **buzzes**, the fast runs of clicks with which a whale closes in on prey. Buzzing was halved at 12 km from the ship and gone at 7 to 8 km.

**The rules.** We took the rules we found that ask for such a loss, did not find it, need only event times and counts, and have no later version. The programs run as committed. Three things were changed by a rule written down before: comparison days (these records last 4 to 8 days), the unit that is drawn again (7 periods with a ship in place of weeks), and the event (ship in sight and within 12 km). The [plan](../../experiments/narwhal-control/plan.md#which-rules-and-why) lists the rules left out and why.

## Is the loss in our tables?

Yes. With the ship within 12 km the whales made 110 buzzes in 51 hours. At their own usual rate it would be 1,680.

| Buzzes missing | |
| --- | --- |
| **Ship within 12 km** | **93%** |
| Records with no link to the ship, 1,000 tries | −2% on average, never as much |
| Each whale alone | 65 to 100% |
| Without any one whale | 91 to 98% |
| Against the same time of day | 92% |
| Against other whales as long after release (freshly caught whales hunt little) | 91% |

So tiredness, time of day or a single whale do not make it.

## Result

| Rule | What it looks at | Events scored | Buzzing missing | Its answer | Sees it? |
| --- | --- | ---: | ---: | --- | --- |
| **T-478**, tags | every minute with the ship near | 22 of 22 | 90% | yes | **yes** |
| **T-2706**, recorder | 45 to 105 min after the closest point | 4 of 16 | 39% (before: 95%) | undecided | no |
| **T-2757**, recorder | 4 hours after the ship comes near | 2 of 18 | | too few to score | no |
| **T-89**, tags | the first 10 minutes | 2 of 22 | | not seen | no |
| T-2752, recorder | 15 to 135 min after the ship has gone | 6 of 18 | 64% (before: 64%) | undecided | not counted |

By the plan this reads **"some do"** (1 or 2 of 4). T-2752 is not counted because it looks when the known loss should be mostly over.

**T-478's "yes" is not firm.** Without the whale Siggi it is lost: one period then has 11 buzz minutes where 0.9 were expected. This is the unsteady expectation that its own page describes. In made-up records with the published loss it says "yes" in 57%.

### Why so few events count

| Rule | Events | No buzz in the time before | Too few like hours to compare |
| --- | ---: | ---: | ---: |
| T-2706 | 16 | 10 | 2 |
| T-2757 | 18 | 11 | 5 with the ship back too soon, no full record or too few days |
| T-89 | 22 | 18 | 2 |

T-89's page had found the same with sperm whales: 1 of 31 scored.

### On a recorder's table

We added the buzzing of other narwhals from hours far from any ship. 200 draws:

| | 3 whales in the table | 6 whales |
| --- | --- | --- |
| T-2706 sees the loss | 8% (says "no" in 6%) | 4% ("no" in 20%) |
| T-2757 sees the loss | 9% ("no" in 13%) | 7% ("no" in 50%) |
| T-2752 sees a loss | 4% ("no" in 16%) | 2% ("no" in 84%) |

By the plan both rules that count **lose it** (below 20%).

## Too few ships, or the rule itself?

We gave the made-up whales the published loss and up to eight times as many approaches. Share of 100 to 400 sets in which a rule sees the loss:

| Approaches | T-2706 | T-2757 | T-478 | T-89 |
| ---: | ---: | ---: | ---: | ---: |
| 16 | 1% | 34% | 57% | 5% |
| 32 | 0% | 62% | 87% | 12% |
| 64 | 0% | 93% | 100% | 21% |
| 128 | **0%** | 99% | 100% | 29% |
| 128, half the loss | 1% | 19% | 0% | 12% |
| 128, a quarter of it | 4% | 7% | 0% | 10% |
| 16, nothing planted (false alarms) | 7% | 4% | 1% | 3% |

- **T-2757 and T-478 only lack events.** With 64 approaches they see it.
- **T-2706 does not.** In 56 of 100 sets with 128 approaches, its comparison with the time before the ship is the only thing that stops a "yes". If the loss begins only at the closest point, it says "yes" in 58%. The real narwhals lost 81% of their buzzes 105 to 45 minutes *before* the closest point and 62% in the same span after it. So the reason holds for them too.
- **Half as strong a reaction is seen reliably by none of them,** even with 128 approaches (19% at best). So the smallest loss they can count on lies between half of this one and this one.

That comparison is there for a reason. Without it, T-2706 would raise a false alarm in 23% of sets in which ships come when little is hunted, instead of 6%. Dropping it is no cure.

## What a "no" is worth

| Page | Its "no" speaks against | It does not speak against |
| --- | --- | --- |
| **T-2706**, ship, 757 passages | most of the clicking that the recorder hears falling away after a ship. If the narwhals' loss had filled the table, the rule would have been undecided and never said "no" (0 of 100 sets) | the near whales stopping while others go on. With 3 or 6 whales in the table and one of them near, it said "no" in 29 and 78 of 100 sets of 128 approaches |
| **T-2752**, pilot whales | silence that lasts after they have gone | silence only while they are there. It said "no" in 98 to 100 of 100 such sets with several whales |
| **T-2757**, boats | a loss of a fifth over four hours in the whole table | one near whale among six (74 of 100 sets "no") |
| **T-478, T-89**, sonar | little. They never said "no", only "not seen" | |

A simple sum behind it: if one in *n* of the sounds comes from a whale that falls silent, the table loses one *n*th. A rule that says "no, not by a fifth" can miss every whale that adds less than a fifth.

None of these pages is withdrawn. T-2706, T-2752 and T-2757 name far whales as a limit themselves. What is new is a number for it, and the finding that T-2706 cannot say "yes" to a whale that reacts early.

## Attempts to break it

Chosen after the score.

- **Other distances.** If the ship counts from 8 km, or if the first day after release is kept, the answers are the same: only T-478. From 16 or 40 km T-478 loses it, and T-89 says "yes" on 2 events. We give that no weight, and it shows that T-89 has no lower limit on events.
- **Rows are missing in the published table** in three records, 19 hours in all, without a mark. We found this from the air guns, which fired for all whales at once. The plan had said that they agree throughout. Put back as holes, the count of rules stays at one, but **T-2706 then says "no", on 2 passages.** It too has no lower limit on events.
- **Comparison times on 1 or 3 days instead of 2:** none of the three recorder rules sees the loss.
- **A stronger planted loss,** as we count it here and not as published: at 16 approaches T-2706 sees it in 1%, T-2757 in 46%, T-478 in 53%. At 128 the last two always see it, T-2706 never, and its comparison with the time before is what stops it in all 100 sets.
- **A second count** without shared code gives the same 110 buzzes, 51.2 hours and 93%, the same 50 buzz minutes against 521.7 for T-478, and the same 4 passages, 39% and 95% for T-2706. The same agent wrote it. T-2752, T-2757 and T-89 were not written anew.

**A lead, not a finding.** In the two hours before the ship was first in sight, 79% of the buzzes were already missing. In the two hours after it was last seen, 6%. The authors [saw](https://doi.org/10.3389/fmars.2021.658173) the whales swim faster up to two hours before sight. The eight spans we looked at jump about (32% more to 79% fewer), some hours belong to the same ship pass, and the ship may have come at a quiet time.

## What it does not show

- **Anything new about narwhals.**
- **What sperm whales do.** Narwhals are far shyer. Eight sperm whales [did not turn away from air guns](https://doi.org/10.1016/j.dsr.2009.02.008).
- **A real recorder.** The table holds buzzes from tags. Ordinary clicks are more frequent and carry farther, and no noise, distance or whale swimming off is included. The added whales are other narwhals from other hours. On the sea floor nobody knows how many whales are heard.
- **Much from the one score.** 16 approaches are 7 ship periods, and one pass reached four whales. The trials carry most of the weight, and they rest on our way of making records without a ship.
- **Rules with other needs.** Rules on single clicks, dives or a companion's silence could not run here.
- **Ship or air gun.** They came together. The authors [separate them](https://doi.org/10.1126/sciadv.ade0440).

## What to keep

- **Do not ask only for whales active just before the event** if the event can be heard coming. Take the state from hours earlier, or score all events and say so.
- **Do not use the time before an approach as the control for an approach.** Compare both sides with days without a ship. A ship that switches its sound on suddenly keeps the old control valid.
- **Give every rule a lower limit on events.** Two rules here answered from two.
- **Next to each "no" from a recorder, say what share of the whales heard would have to react.**
- **Next test:** a rule with these three changes, fixed on narwhals and then run on other tagged whales with a known reaction.

## Program and data

[Commands](../../experiments/narwhal-control/plan.md#commands). Add `python3 -I after.py narwhals.txt rules 100` and `python3 -I check.py narwhals.txt`. No person has checked this yet.

Data: Outi M. Tervo, Susanna B. Blackwell, Susanne Ditlevsen, Alexander S. Conrad, Adeline L. Samson, Eva Garde, Rikke G. Hansen and Mads Peter Heide-Jørgensen 2021, [Dryad](https://doi.org/10.5061/dryad.000000046), CC0. Rules: T-478 by @gulldan after @siriusfreak's [#449](https://github.com/DenisSergeevitch/whales2human/pull/449), T-89 by @siriusfreak, the others by @NikitaZhidkov.
