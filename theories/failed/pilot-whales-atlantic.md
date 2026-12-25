# T-2789 · Sperm whales are rarer after pilot whales have passed, in the Atlantic too

**No. The loss seen in the Gulf of Mexico does not repeat.** There, sperm whales clicked in 12% fewer 5-minute pieces in the two hours after pilot whales had passed a recorder ([T-2752](https://github.com/DenisSergeevitch/whales2human/pull/2752)). At 11 Atlantic recorders, with the same rule and 923 visits instead of 122, nothing is missing: **−2.8% (range −11.3 to +5.6%)**, so slightly more clicking, if anything. A loss of 12% lies outside the range.

**Both seas together leave +3.9% (−2.4 to +10.3%), and +0.1% against the control with time turned round.** The two leads from the Gulf (fewer clicks, larger loss after loud visits) do not repeat either.

**This does not show that sperm whales ignore pilot whales.** The recorders hear sperm whales from much farther away than pilot whales. Most of those counted may never have been near.

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2789](https://github.com/DenisSergeevitch/whales2human/pull/2789) · 25 December 2026 · [plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/e08dc0356/experiments/pilot-whales-atlantic/plan.md) (`e08dc0356`) · [score](../../experiments/pilot-whales-atlantic/results/score.txt) · [checks after the score](../../experiments/pilot-whales-atlantic/results/after.txt) · [second program](../../experiments/pilot-whales-atlantic/results/check.txt)

## The question

This project asks whether one whale's sound changes what another does next. Two *kinds* of whales are easy to tell apart by their clicks, so they make a clean first case. Pilot whales have been [seen harassing sperm whales](https://doi.org/10.1111/j.1748-7692.1996.tb00071.x), which fell silent once the pilot whales had left.

T-2752 looked for this at one recorder in the Gulf. Its planned answer was "no" to a loss of a quarter. A loss of 12% was left open: its range left out 0, but it was not safely larger than the control. Only new recordings could tell.

## The comparison

The rule is that of T-2752, word for word.

- **Visit.** Pilot whale clicks with no gap over 3 hours, in at least two 5-minute pieces, under 6 hours long.
- **Who counts.** Visits with sperm whale clicks in the two hours before.
- **When.** 15 to 135 minutes after the last pilot whale click.
- **Against what.** The same recorder, the same hour, 2 to 30 days away, sperm whales about as active in the two hours before, no pilot whales.
- **Mirror.** The same with time turned round. It shows what shared good and bad days alone would do.

**One worry was dealt with before the score.** On this very table, dolphin clicks [hide three in ten sperm whale entries](https://github.com/DenisSergeevitch/whales2human/pull/2760). But dolphins are as common after pilot whale visits (20% of pieces) as at the comparison times (21%), so both sides lose alike. Cutting all pieces with dolphins gives the same answer (−1.2%). The other places where the new table forced a choice are [listed in the plan](../../experiments/pilot-whales-atlantic/plan.md#choices-this-table-forced-all-made-without-the-answer).

## Planned result

Of 8,029 visits, 2,203 had one piece only and 1,174 lasted 6 hours or more. Of the other 4,652, 3,296 found no sperm whale before, 431 had too few comparison days and 2 had gaps. That leaves 923, in 154 weeks.

| Pieces with sperm whale clicks. Plus means missing | Gulf (T-2752) | **Atlantic** | Both together |
| --- | ---: | ---: | ---: |
| Visits | 122 | **923** | |
| **After pilot whales** | +12.4% (3.0 to 22.0) | **−2.8% (−11.3 to +5.6)** | +3.9% (−2.4 to +10.3) |
| Mirror, before pilot whales | +3.0% | +1.6% (−5.7 to +8.8) | |
| After minus mirror | +9.4% (90%: −3.6 to +21.8) | −4.4% (90%: −13.2 to +4.7) | +0.1% (−8.6 to +8.8) |

| Planned answers | |
| --- | --- |
| Does the Gulf's 12% repeat? | **Does not repeat** |
| The rule of T-2752 as it stands | No change by a quarter |
| Lead 1: number of clicks, 32% missing in the Gulf | −14.6% (−40.3 to +7.9). Does not repeat |
| Lead 2: loud visits minus quiet ones, 19 points in the Gulf | −7.7 points (−23.1 to +7.3). Does not repeat |

Reported without a verdict, as planned:

| | Visits | Missing | Range (95%) |
| --- | ---: | ---: | --- |
| All visits, with and without sperm whales before | 3,947 | −1.9% | −8.8 to +5.0% |
| No sperm whale before | 3,024 | 0.0% | −13.2 to +12.7% |
| Single hours from the 1st to the 6th | 922 to 923 | −4.3 to +3.8% | each includes 0 |
| After common dolphins | 429 | −6.6% | −15.8 to +2.6% |
| After Risso's dolphins | 756 | +3.8% | −3.9 to +11.1% |

By recorder, north to south, the seven large ones give −4.5, −4.7, −12.3, −4.8, +14.7, +2.1 and −2.6%. Without any one of them the result stays between −4.2 and −1.1%. Among all 246 ways to move the visits by whole days, 39% stray at least as far as the real result. So it looks like no link at all.

## Trying to break it

All of this was chosen after the score.

| Check | Missing | Upper end of the 95% range |
| --- | --- | --- |
| 13 other settings: visits end after 1 to 6 h without pilot whales, single pieces, visits up to 24 h, other comparison days and hours, other scored times | −6.1 to +2.6% | 4.6 to 8.6% |
| Blocks of 2, 4 and 8 weeks instead of one | −2.8% | 4.1 to 5.4% |
| Each of the three years (297 to 319 visits) | −6.8 to −0.4% | 9.7 to **15.4%** |
| Norfolk, Hatteras and the south, where the label is safest | −0.6% (334 visits) | **12.4%** |
| Hatteras and the south alone | −2.9% (172 visits) | **13.8%** |
| Loudest quarter of visits | −1.7% (190 visits) | **16.5%** |
| No dolphins within an hour of the visit | −8.4% (220 visits) | 6.0% |
| Sperm whales in more than half of the hour before | −4.9% (219 visits) | 6.7% |

- **No setting and no group brings the loss back.** But where the upper end is in bold, the group is too small to exclude a loss of 12% by itself. That includes the southern recorders, where the pilot whales are most like those of the Gulf.
- **A small tilt.** The comparison times began with slightly fewer sperm whales: 33.2% of pieces in the two hours before, against 34.3% at the real visits. Even if all of this carried over into the two hours after, the upper end would rise from about 6 to about 9%, still below 12%.
- **The program reacts to these very visits.** If 12% of the real visits are made to empty the next two hours, the result moves from −2.8 to +9.9%.

## Could the test see it?

Made-up visits with no link, then something planted ([plan](../../experiments/pilot-whales-atlantic/plan.md#what-could-this-study-detect-can-it-be-fooled)):

| Planted | "Repeats" | "Does not repeat" | "Cannot tell" |
| --- | ---: | ---: | ---: |
| Nothing | 3% | 82% | 15% |
| **12% of visits empty the next two hours** | 64% | **2%** | 34% |
| 6% of visits | 20% | 33% | 47% |

So a wrong "does not repeat" is unlikely for a loss as large as the Gulf's. **For a loss half as large it is common.** Small losses stay open.

## Why did the Gulf show 12%?

We cannot tell between two readings.

- **Chance.** The 12% was one of several numbers read after a planned "no". Its own page showed that it vanished (1%) once visits without sperm whales before were added.
- **A real difference between the seas.** The two results differ by 15 points (2.5 to 27.9). Other sperm whales, other pilot whales, and another program that names the clicks. In the Gulf, sperm whales are heard in 38% of all pieces, here in 9 to 19% at the seven northern recorders.

## What it does not show

- **That sperm whales ignore pilot whales.** The team behind these recorders counts sperm whales out to about 35 km and dolphins, pilot whales among them, out to about 5 km. A reaction of the few that were near is thinned out by the many that were not.
- **What happens while pilot whales click.** Those hours are not scored.
- **That they were short-finned pilot whales.** The [authors](https://doi.org/10.1371/journal.pone.0264988) named the click type after sightings, places and seasons. In the north the long-finned kind is common.
- **Anything about one certain whale.** No sound was listened to for this, and no distance is known.
- **Anything about sperm whales answering each other.**

**For the project.** A single recorder is a blunt tool for "did the listener react?", even with 923 visits and two kinds that cannot be mixed up. What would settle it is a recorder array that places both kinds, or tags on sperm whales while pilot whales pass.

## Program and data

The second program uses plain loops and shares no code with the first. It gives the same 923 visits and −2.8%. The same agent wrote both, so it guards against slips in the program, not in the thinking. No person has checked this yet.

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
E=experiments/pilot-whales-atlantic; T=folder_with_the_csv_files
python3 -I $E/atlantic.py $T count
python3 -I $E/atlantic.py $T trials 120 41   # about 50 minutes
python3 -I $E/atlantic.py $T score
python3 -I $E/after.py $T
python3 -I $E/check.py $T
```

Python with NumPy. Checksums: [inputs.sha256](../../experiments/pilot-whales-atlantic/inputs.sha256).

Recordings, click detection and names: Rebecca E. Cohen, Kaitlin E. Frasier, Simone Baumann-Pickering and John A. Hildebrand (2023), [Spatial and temporal separation of toothed whales in the western North Atlantic](https://doi.org/10.3354/meps14396), data [Zenodo 10017459](https://zenodo.org/records/10017459), CC0.
