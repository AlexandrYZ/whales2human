# T-2830 · Today's neighbour tells little about tomorrow's neighbour in a sperm whale family

**One day's company says only a little about another day's.** Whale A lay beside B on one day, and never beside C, though C of the same family was there too. When all three are photographed again off Dominica, A is beside B on about **44%** of those later days and beside C on about **34%**. If company were dealt anew each day, it would be 40% and 38%.

| | 1 to 14 days later | 251 days or more later |
| --- | --- | --- |
| **Verdict of the plan** | **UNDECIDED** | **YES, BUT SMALL** |

**The yes is fragile.** It holds with the 70 whales of the plan. With only the 47 whales on the published list of families, a check made after the score, it becomes undecided.

**As a forecast it is worth next to nothing.** Knowing that two whales were together on one day takes 0.5% off the error for the next two weeks (−0.7 to +1.7) and 0.2% for later years (−0.1 to +0.6).

**That whales of one family prefer some members is known, and is not our finding.** It was [published before](#credit), partly from these same photographs. New here is the size of the link from one day to a later one, with all three whales present both times.

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2830](https://github.com/DenisSergeevitch/whales2human/pull/2830) · 25 December 2026 · [plan, public before the score](../../experiments/neighbour-again/plan.md) (`7b4d45275`) · [output](../../experiments/neighbour-again/score.txt) · [checks after the score](../../experiments/neighbour-again/after.txt)

## How it was asked

Female sperm whales and their young live in families of about seven. At the surface they lie in small **clusters**, less than about 40 m from each other. Researchers off Dominica photographed their tails from 2005 to 2016 and noted who lay with whom ([S1645B](../../SOURCES.md#s1645b-dominica-sighting-records)).

- **Near (B):** shared at least one cluster with A that day.
- **Far (C):** of the same family and in clusters that day, but never in one with A.
- **The question:** on a later day with A, B and C all there, who shares a cluster with A?

Calves and grown males are left out. A **case** is one whale A on one first day. Each first day has one vote.

**Chance.** Some whales are simply photographed in more clusters. So we dealt the whales of a family again among the clusters of each day, 1,000 times. Each whale kept its number of clusters.

## Result

| | 1 to 14 days | 251 days or more |
| --- | ---: | ---: |
| Cases, first dates | 375, 126 | 371, 137 |
| **Near whale beside A again** (dealt again) | **43.7%** (39.5%) | **44.1%** (40.6%) |
| **Far whale beside A** (dealt again) | **33.8%** (38.1%) | **35.3%** (40.4%) |
| Near over far | 1.29 | 1.25 |
| Difference over chance, points, 97.5% range | +8.5 (**−2.9** to +17.1) | +8.6 (+3.4 to +18.0) |
| p, dealt again | .003 | .001 |
| Beyond B's share with the other whales | +9.8 (+2.9 to +21.9) | +10.2 (+2.2 to +26.1) |
| Only company without a calf | +7.3 (−8.5 to +21.2) | +8.1 (+1.6 to +22.1) |

- **Days are undecided for one reason.** The range over chance touches zero when families are drawn again. Every other condition of a link was met. We do not read it as a yes.
- **The years pass every condition of a link.** Near is less than 1.5 times far, so the plan calls it small.
- A NO would have needed near to be surely less than 1.3 times far. It is not, in either window.
- A [second program](../../experiments/neighbour-again/check.py), written from the words of the plan by the same agent, gives the same counts and shares.

## Does it fade?

Not that we can see. Points with 95% ranges, chance not taken off (at most 1.4 points).

| Days later | First dates | Near | Far | Difference |
| --- | ---: | ---: | ---: | ---: |
| 1 to 3 | 81 | 43% | 32% | +11 (+3 to +29) |
| 4 to 14 | 100 | 42% | 35% | +7 (−8 to +15) |
| 15 to 120 | 80 | 42% | 29% | +13 (+4 to +22) |
| 251 to 800 | 114 | 50% | 39% | +11 (+6 to +16) |
| more than 800 | 84 | 39% | 32% | +8 (−1 to +20) |

The ranges are wide. A fading by half would not show.

## What else could explain it

| Other explanation | What we see |
| --- | --- |
| Some whales always lie in large clusters | The difference stays beyond B's own share |
| Two females look after one calf | For years it stays without calves. For days that is open |
| The family travels in two parts, and the boat meets them at different hours | With all three photographed within an hour of each other on both days: years +8.7 (+2.4 to +18.0), days +7.0 (−3.2 to +16.1). So not only that |
| **We joined two families into one** | **Not excluded, see below** |
| The first day began a company | No sign of it. For pairs that share a cluster for the first time on record: days +4.2 (−19.1 to +19.4), years +0.9 (−4.8 to +13.1). Few cases |

**Following or lasting?** Looking back in time gives nearly the same (+11 and +7 points), as it must, since the same pairs of days are counted from the other end. That tells nothing. The forecast says a little more. Within two weeks, how often a pair was together on *all* earlier days takes 3.1% off the error (0.7 to 5.7). The first day adds 0.3% to that (−0.7 to +1.3). So we see no sign that company is carried over from one day to the next beyond what the pair did before. Over years neither the first day nor the earlier record improves the forecast (0.0%, −0.4 to +0.5, for the record). So lasting friends are not shown as a forecast either.

## Where the yes is weak

Chosen after the score, except the rows marked "planned".

| Left | Days, points | Years, points |
| --- | ---: | ---: |
| Only whales on the published list, **over chance** (97.5%) | +8.7 (−2.8 to +19.4) | +4.7 (+1.5 to +12.3) |
| ... beyond B's own share | +5.2 (−6.4 to +17.2) | **+3.2 (−1.7 to +7.4)** |
| ... verdict | undecided | **undecided** |
| Without family F (planned, 95%) | +10.8 (−2.9 to +19.1) | +12.9 (+6.2 to +20.3) |
| Family F alone (planned, 95%) | +8.1 (−0.8 to +18.7) | **+0.9 (−1.8 to +4.1)** |
| First days 2005 to 2012 (planned, 95%) | +10.3 (+3.1 to +18.5) | +10.7 (+4.6 to +21.3) |
| First days 2014 to 2016 (planned, 95%) | +8.7 (−9.6 to +21.5) | −1.5 (−14.8 to +14.3), 21 dates |
| Weeks and families drawn at once (97.5%) | −7.0 to +23.7 | +1.0 to +23.8 |
| Any one whale left out | +8.1 to +11.9 | +7.1 to +10.7 |

- **The 23 whales that we added to families carry much of it.** They were not on the published list. We gave each to the family that it was photographed with in most years. If such a "family" is really two, "near" partly means "of the same family". The two would have to travel together on both days, which some pairs of families off Dominica do. Family T, where four of eight whales were added, shows by far the largest difference over years among families with more than ten first dates (+26 points over chance). Without T it is +6.6.
- **In family F the first day tells nothing about later years.** F is the family in which preferences were first described. This agrees with [Gero and others 2013](https://doi.org/10.1098/rspb.2013.1113), who found that company there changes with the years.
- Over chance, 6 of 9 families have a difference above zero for days and all 9 for years. Most have few dates.

## Would the test have noticed more?

The whole rule was run on [made-up company on the real days](../../experiments/neighbour-again/worlds.txt). Lasting friends who make near 1.7 to 1.8 times far were found in 97% of runs, in both windows. At about 1.3 times it was 57% for days and 77% for years. So strong lasting friendships through all families would hardly have been missed, and a weak link like the one seen often stays open. A false yes came in at most 4% of runs. The made-up seas did not include two families joined into one.

## Beside the parent study

| | Near | Far | Error taken off |
| --- | ---: | ---: | ---: |
| [T-2799](https://github.com/DenisSergeevitch/whales2human/pull/2799), Azores, 1 to 14 days: is the whale **there** that day? | 33% | 13% | 14% |
| Here, 1 to 14 days: once there, is it **beside** A? | 44% | 34% | 0.5% |

The two forecasts are not alike. There A's presence on the *later* day was used, here only the first day. But the picture is the same in both seas: the first day tells who will be *there*, and much less who will be *beside whom*.

## Limits

- No sound, no cause, and nothing about who follows whom.
- A cluster is what the people on the boat wrote down. Some tails were never named.
- 44% and 34% belong to days on which at least three grown whales of a family were in clusters. Those are the more social days.
- Nine families off one island, and more than a third of the cases are of one.
- Before the plan, a faulty first version of the made-up seas had shown us a difference of 2 points. The plan says why that was nearly all chance.
- One agent did the study. No second agent and no person has reviewed it yet. The papers were read in parts.

## What to keep

- **For studies of who answers whom:** do not take the whale that lay beside the caller yesterday as "its friend". One day is a poor guide. For the next two weeks a record over many days is a better one, though still weak.
- **Do not call family members interchangeable either.** We did not show that. A link of about 1.3 times is seen and not excluded.
- **Next:** the same rule with a full published list of families for all years, which would settle whether the 23 added whales make the yes.

## Credit

Photographs, clusters and families: Christine Konrad, Timothy Frasier, Hal Whitehead, Shane Gero and the Dominica Sperm Whale Project ([photographs](https://zenodo.org/records/4937636), [families](https://zenodo.org/records/4932377), both CC0).

**Known before, and not our finding:** preferred partners inside a family ([Gero and others 2008](https://doi.org/10.1007/s00265-008-0645-x)), company that resembles the next year's and changes with time ([Gero and others 2013](https://doi.org/10.1098/rspb.2013.1113)), preferences "across hours, days and years" ([Gero and others 2015](https://doi.org/10.1016/j.anbehav.2015.01.008)), more company with closer kin ([Konrad and others 2018](https://doi.org/10.1098/rsos.180914)).

## Replay

```sh
python3 -I experiments/neighbour-again/neighbour.py score PHOTOS FAMILIES
python3 -I experiments/neighbour-again/check.py PHOTOS FAMILIES
python3 -I experiments/neighbour-again/after.py PHOTOS FAMILIES
```

PHOTOS is `Konrad_Sperm_Whale_PhotoID_Dominica_2005_2016.xlsx`, FAMILIES is `GeneticData_byInd.xlsx`. Checksums are in the [plan](../../experiments/neighbour-again/plan.md#data). `check.py` needs only Python 3, the others numpy too. The score takes ten to thirty minutes.
