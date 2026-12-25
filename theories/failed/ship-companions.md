# T-2819 · A killer whale family does not turn up more often once its usual companions have found the ship

**No sign that companions come one after the other.** Killer whales off the Crozet islands take fish from fishing lines, and observers photograph them family by family. A family that was not there turned up at the ship's next catch in **95 of 1,678** cases (5.7%) when one of its usual companions was already there, and in **484 of 8,417** (5.8%) when none was. Compared fairly the chance is **1.00 times** as high (0.71 to 1.40). By the rule fixed before the score this is a **no**.

**Trust the plain comparison, not our finer scale.** Our made-up tables gave ratios of 1.7 to 2.8 even when nobody follows anybody, partly because a companion that was there all along is sometimes missed by the camera. None of 2,500 tables, with following or without, came as low as the real one. So these tables do not describe the real whales well, and the error rates we worked out from them do not carry over.

**What remains open.** "Usual company" is loose here: such pairs are together only 1.4 times as often as chance in a year not used to pick them. Following that is weak, rare, or cancelled by something that keeps families apart could still hide.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2819](https://github.com/DenisSergeevitch/whales2human/pull/2819) · 25 December 2026 · no sound used · [plan, public before the score](../../experiments/ship-companions/plan.md) · [score](../../experiments/ship-companions/score.txt)

## Why we asked

It is this project's question without the sound: one group's move, known by name, and the next move of another, also by name. For sperm whales the names, the hour or the second group is always missing. Wild tits do find new feeders in an order that their company foretells ([Aplin and others 2012](https://doi.org/10.1098/rspb.2012.1591)).

The table comes from [Auguin, Guinet, Mourier, Clua, Gasco and Tixier (2025)](https://doi.org/10.1016/j.anbehav.2025.123228) ([data](https://doi.org/10.6084/m9.figshare.28595852), CC BY 4.0). They asked in which *year* each family began to take fish, and found learning from others. We found no published test from one catch to the next. Tagged whales of this region turn towards ships [from more than 100 km away](https://doi.org/10.1016/j.marenvres.2026.107938), so a family can find a ship alone. [Delaire and others (2026)](https://doi.org/10.1007/s00265-025-03688-z) describe the lasting company among these whales.

## What we compared

A **haul** is one pull of a line, with killer whales photographed. There are 1,463 hauls on 874 dates from 2005 to 2022, with 11 ships and 17 families. In 725 cases the same ship had another such haul within 24 hours. **Hauls without killer whales are not in the table**, so everything here means "given that killer whales are photographed there again".

- **Usual companions** are families seen together at least 1.5 times as often as place, season and year explain. They are picked from *other* years only.
- **The comparison** is made inside one haul, among the families not seen at that ship for 24 hours. It allows for how often each is seen at that place and season, and for its size.
- **Sure absences** keep only cases in which the photographs would have shown the family with a chance of 85% or more.

| | Companion at the last haul | None there | Ratio (95%) | Made-up tables, nobody follows |
| --- | ---: | ---: | ---: | ---: |
| **All cases, planned** | 95 of 1,678 | 484 of 8,417 | **1.00** (0.71 to 1.40) | 2.20 (1.70 to 2.83) |
| **Sure absences, planned** | 36 of 1,059 | 484 of 8,417 | **0.74** (0.45 to 1.24) | 2.09 (1.38 to 3.00) |

The planned scale of following gives 0.28. YES began at 2.04 and NO, "a twofold chance is excluded", below 1.21. **The value 0.28 itself means nothing**: the ratios are outside the range on which the scale was built.

## "They came together and the camera missed one"

This was the main rival, and it can only *raise* the ratio. In made-up tables where friends come in the same haul the ratio is about 2, and an ordinary interval would call that following in nearly every table. (Missed families are not the whole reason. The ratio stays near 1.8 when only the surest absences are kept, so part of it comes from how we built the tables.) The real table shows no rise to explain.

The camera does miss families: of 233 times that a family was seen before and after a haul, with a companion present all along, it was missing in 34 (15%).

## Trying to break it

**Planned rows.** Leaving out any one family as the newcomer gives 0.86 to 1.09, any one ship 0.94 to 1.10. The years 2005 to 2015 give 0.98, and 2016 to 2022 give 1.01. A family that stays beside a usual companion saw it appear 150 times and vanish 158 times, so there is no surplus of late arrivals. Read backwards in time the ratio is 1.35, higher than forwards, so the order in time carries no sign of following. Families seen at another ship in the three days before are too few to judge (5 of 101 beside a companion, 51 of 839 without).

**Chosen after the score** ([output](../../experiments/ship-companions/fresh.txt), [more](../../experiments/ship-companions/rows.txt)):

| | Cases beside a companion | Ratio (95%) |
| --- | ---: | ---: |
| The companion has only just found the ship | 57 of 909 | 0.96 (0.66 to 1.39) |
| It has been there for longer | 38 of 769 | 1.07 (0.68 to 1.69) |
| Second haul of a visit | 14 of 301 | 0.74 (0.39 to 1.39) |
| Next haul within 6 hours | 45 of 917 | 1.03 (0.64 to 1.67) |
| Next haul after 6 to 24 hours | 50 of 761 | 0.97 (0.67 to 1.40) |
| Looser company, 1.2 times | 250 of 3,902 | 1.20 (0.94 to 1.53) |
| Closer company, 2 times | 12 of 377 | 0.91 (0.48 to 1.73) |

**Companions do come together.** A family was 1.5 times as likely to turn up (1.2 to 2.0) at a haul to which a usual companion also came anew ([output](../../experiments/ship-companions/after.txt)). We had seen a sign of this before the plan, and the plan says so. It fits families that arrive as one party, not one after the other.

**What foretells a newcomer best is its own past.** A family that was at this ship 1 to 10 days earlier turned up in 252 of 1,377 cases (18%), 3.7 times as often as others (2.9 to 4.7). We saw this after the score and did not test it further. It may only say who is in the area.

## Why our made-up tables were wrong

We looked for the reason after the score ([output](../../experiments/ship-companions/yearly.txt)).

- **Real company shifts more from year to year.** Pairs picked from other years were together 1.40 times as often as chance in the scored year, against about 1.66 in the made-up tables.
- **Letting friendships shift closes only part of the gap.** With company at about 1.3, no following gives a ratio near 1.5, twofold following 1.6 and threefold 1.8. None of the 60 tables of each kind reached the real 1.00.
- **In such tables the test could hardly tell threefold following from none.** So the planned power (80% for a threefold chance) was too hopeful.
- **Something else lowers the real ratio, and we do not know what.** Perhaps a family that stays away while its companion comes is truly elsewhere, or has no need of the ship. That was not tested.

A check on 12 features had passed the made-up tables as "like the real one". It did not contain the ratio, because we wanted to stay blind to it. That is a lesson for the next test: a likeness check says little about the one number it leaves out.

## What follows for sperm whales

A photograph log can show that two families are often together and still give no sign that one follows the other. So "they were seen together" in sperm whales, or even "one came the day after the other", is no evidence of a call or of following. A test of following needs the moment of arrival, a check that the second group was really absent, and the chance that it would have come anyway. Here the family's own recent visits said more than its company did. For the families off Dominica, too, [T-2467](who-comes-next.md) found that knowing which other families were there did not improve a forecast from each family's own habits. A sperm whale coda that seems to bring another family must beat that first. This page says nothing about whether sperm whales follow each other.

## Limits

- The upper end, 1.40, holds for the *net* chance. A rise of up to about 40% would still fit the data.
- We cannot tell "did not follow" from "followed, but was held back by something else".
- A family near the ship and never near the camera counts as absent.
- Only 17 families and 16 usual pairs, on 194 separate blocks of dates.
- Nothing here is about sound, about how the first family found the ship, or about hauls without killer whales.
- No years were held out. There were too few arrivals.

## Checks

A second program by the same agent, sharing no code and using the exact likelihood, gives the same four counts and ratios of 1.00 and 0.71 ([output](../../experiments/ship-companions/check.txt)). Nobody else has checked this yet.

**Not run:** the plan's retraining of the scale without one family and one ship. It was meant for a YES only.

**What would settle it:** the full list of hauls, with those without killer whales, and tags on two families that keep company.

## Run it again

Download `global.csv` (SHA-256 `74203a10…6545`, in full in the plan). The [plan](../../experiments/ship-companions/plan.md#run) lists the commands for the made-up tables and the score. Then:

```sh
python3 -I experiments/ship-companions/rows.py global.csv
python3 -I experiments/ship-companions/after.py global.csv DIR 60
python3 -I experiments/ship-companions/fresh.py global.csv DIR
python3 -I experiments/ship-companions/yearly.py global.csv company
python3 -I experiments/ship-companions/yearly.py global.csv worlds 60 5
python3 -I experiments/ship-companions/check.py global.csv
```

It needs numpy and scipy. The 5,500 made-up tables take about 15 minutes of computing.
