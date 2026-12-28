# El Niño and the whales off Hawaii: an open file mended, and a look at other years

28 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). A note on data and method, no finding about whales. [Plan](plan.md), each planned count public before it was made.

[Ziegenhorn and others 2023](https://doi.org/10.1038/s43247-023-01088-7) counted the clicks of eight classes of toothed whales off Hawaii Island and at Manawai (Pearl and Hermes Reef) between 2009 and 2019, and asked what the climate has to do with them. They gave their data and their program to everybody. We wrote the analysis again by the methods of the paper, and all 14 models came out with the variables of the paper and its explained deviance to one decimal place ([control.txt](control.txt)). For whoever uses these data:

1. **185 of the 3,387 days in the two files have the climate index of another year, and 148 days for which there are no labels stand as days without detections.** [days-mended.csv](days-mended.csv) puts the index right and names these days
2. **The main counts of the paper stand on the mended file.** Off Hawaii Island El Niño stays in four of its five models, at Manawai the Pacific Decadal Oscillation in all seven
3. **This count alone does not single out the right years off Hawaii Island.** The El Niño index of other years stays in as many models in 21 of 35 cases. At Manawai the question is open
4. **An open table of beaked whales met by boats has lost five sightings.** By its authors' index they belong to a neutral time and leave the ratio of El Niño to La Niña as it is

## What was wrong in the files

- **The index of 16 to 31 December.** ENSO is the El Niño–Southern Oscillation, here the index MEI.v2. Each of its values stands for two months, and the files hold it from the 16th to the 15th, so the end of December belongs to the next January. In the file for Hawaii Island it has the January before: 16 December 2010, in the strongest La Niña of these years, has +0.93 instead of −1.83. It is so in all seven Decembers, 105 days. At Manawai ENSO is right, but the Pacific Decadal Oscillation (PDO) and the NPGO index are those of the December after, 80 days. The right values are in the same release, in `allClimate.mat`, and all other days agree with it to the sixth decimal ([mend.py](mend.py), [mend.txt](mend.txt))
- **The days without labels.** At the end of four recorders off Hawaii Island there are 34, 43, 24 and 47 days without a label of any class, not even of noise ([days.csv](days.csv)). The [sister paper](https://doi.org/10.1002/ece3.9688) shades them as "No effort". 141 of the 148 have an ENSO index above 0
- **Smaller:** on 28 February 2010 nothing was recorded. From 24 March to 3 April 2014 the file says recorder 16, and the counts are those of 17. In the later half of ten recorders the hour after midnight stands in the day before. With all of this put right, ENSO stays in the same four of five models off Hawaii Island and PDO in all seven at Manawai ([local.txt](local.txt)). The planned fits keep the names and days of the files

## What stays and what changes in the models

SSH, SSS and SST are the height, the salinity and the temperature of the sea surface. In brackets the deviance that the model explains.

| | As published | Mended |
| --- | --- | --- |
| **Hawaii Island** | | |
| Rough-toothed dolphin | ENSO, PDO, SSS (21.9%) | ENSO, SSS (19.1%) |
| Stenellids | SST (11.0%) | SST (18.5%) |
| Bottlenose dolphin and melon-headed whale | SSH, SSS (4.9%) | ENSO, SSH (3.9%) |
| Short-finned pilot whale | ENSO, SSH (17.9%) | ENSO, PDO, SSS, SST (29.0%) |
| Blainville's beaked whale | ENSO, SSH (16.1%) | none \* |
| Cuvier's or goose-beaked whale | ENSO, SSH, SST (8.9%) | ENSO, PDO, SST (10.7%) |
| *Kogia* | ENSO, PDO, SSH, SST (27.7%) | ENSO, PDO, SSS (30.6%) |
| **Manawai** | | |
| Rough-toothed dolphin | ENSO, PDO, SSH (40.5%) | ENSO, PDO, SSH (42.4%) |
| Stenellids | ENSO, PDO, SSH (31.3%) | ENSO, PDO, SSH, SST (34.5%) |
| Bottlenose dolphin and melon-headed whale | PDO, SSS (22.4%) | PDO, SSS (24.7%) |
| Short-finned pilot whale | PDO, SST (28.1%) | PDO, SST (29.2%) |
| Blainville's beaked whale | ENSO, PDO, SSS (22.8%) | ENSO, PDO, SST (30.7%) |
| Cuvier's or goose-beaked whale | ENSO, PDO, SSH (12.1%) | PDO, SSH, SST (10.3%) |
| *Kogia* | PDO, SSH (5.8%) | PDO, SSH (7.1%) |

\* Before it compares models the program drops a variable if the others can stand in for it to more than 0.6 (concurvity). ENSO reaches 0.611 here. With a limit of 0.62, tried afterwards, it stays, alone, with 12.8%.

**The height of the sea changes most:** nine models have it as published, five on the mended files. But the choice among weak variables is not steady. With 148 other days left out at random, all five models off Hawaii Island keep ENSO in only 126 of 200 draws ([draws.txt](draws.txt)).

**Differences from the printed tables:** the model of Blainville's beaked whale at Manawai averages 15 days, the paper has 16. For pilot whales there our p-values of PDO and SST stand the other way round. ENSO for rough-toothed dolphins off Hawaii Island has 2.67 effective degrees of freedom, printed is 2.63. The released program still has NPGO at the start, the paper leaves it out, and so did we.

## Other years

The index moves slowly, and none of the 18 recorders off Hawaii Island spans both −1 and +1. So 18 recorders, each with its own place, depth and hearing, stand against a curve that goes up and down a few times in ten years. Would another such curve do as well? We gave each day the index of the same date some years earlier or later, from NOAA's series, and changed nothing else ([other-years.csv](other-years.csv), [other-years.txt](other-years.txt)).

| | The right years | Other years that do as well |
| --- | --- | ---: |
| **ENSO off Hawaii Island, as planned:** models of seven that keep it | 5 with the values of the release | 21 of 35 |
| | 4 with NOAA's values of today | 30 of 35 |
| Improvement of the fit, AICc, all seven models | 62 | 12 of 35 |
| **PDO at Manawai, as planned:** models of seven that keep it | 7 | 7 of 67 |
| Improvement of the fit, AICc, all seven models | 115 | 3 of 67 |

We had set before: at most 5% of the other years with as many models speaks for the climate, 20% or more does not, between them it is open. So **off Hawaii Island this count does not speak for El Niño (60%), and at Manawai it is open (10%).**

Other ways to look, tried afterwards:

| | The right years | Other years that do as well |
| --- | --- | ---: |
| ENSO off Hawaii Island, PDO left out. In the right years the two go together (0.58) | 6 models | 4 of 35 |
| ENSO off Hawaii Island, all five variables, separate blocks \*\* | AICc 48 | 7 of 35 |
| PDO at Manawai, ENSO left out | 6 models | 23 of 67 |
| PDO at Manawai, all five variables, separate blocks \*\* | AICc 128 | 0 of 67 |
| and with a level of its own for each of the two places of Manawai | AICc 38 | 13 of 67 |

\*\* The paper averages some days of two recorders together. Here each block of days lies within one recorder and has no gap, with the lengths of the paper. Counts are summed, with the number of days as an offset, no variable is screened out, and the model with all five variables is compared with the one without the index.

**At Manawai** the recorder was moved between 2012 and 2014, by about 10 km and to some 200 m deeper, while PDO went from −1.2 to +0.8 on average. The authors name this possibility for pilot whales and stenellids. A level for each place takes away the move and also any true change between the two times, and these data cannot tell them apart. Recordings at the newer place in a lasting negative PDO could.

**This does not say that the climate does nothing,** nor that any slow curve fits as well. The other years overlap one another, so the shares are no p-values ([why](https://doi.org/10.1371/journal.pbio.3002758)). An agent with a program of its own refitted all 102 series and found the same numbers.

**For your own model** of a slow index and a few recorders this is a cheap look: give the days the index of other years, refit, count how many do as well.

## The boats

[Barrios, Baird and Kratofil 2024](https://doi.org/10.3354/meps14742) met both beaked whales off Hawaii Island about twice as often in El Niño as in La Niña, and note a contrast with the study by sound. We put both on one measure ([boats.py](boats.py), [boats.txt](boats.txt)), not planned. The recorder here is the [mended hourly table](https://github.com/DenisSergeevitch/whales2human/pull/4540), 2008 to 2019, with more deployments than the climate study: 24 for Blainville's beaked whale and 23 for the goose-beaked whale, because deployment 3 has no labels of it. In brackets a rough 95% range, from leaving out one field period or one deployment at a time.

| El Niño over La Niña | Goose-beaked whale | Blainville's beaked whale |
| --- | --- | --- |
| Boats, sightings per hour | 2.2 (1.1 to 4.4) | 2.1 (1.2 to 3.7) |
| Recorder, share of hours with a click | 1.4 (0.2 to 8.5) | 0.7 (0.3 to 1.5) |
| Recorder without deployment 10, the winter of 2010 to 2011 | 3.3 (1.4 to 7.8) | 0.9 (0.4 to 2.0) |

- **The recorder's numbers are too uncertain to tell whether the two agree.** The curve of the paper for goose-beaked whales is lowest near −0.5 and rises to both sides, as the authors say. Its La Niña end is one winter at one recorder, 165 of the 166 days below −1.5. And the recorder hears only some 2 km around one point
- **Five sightings are lost in the open table of the boats,** three of goose-beaked and two of Blainville's beaked whales, of November and December 2004. They have the month 12 in the list of sightings, and the 91 hours of effort of these weeks have the month 11, so the join gives that period none. By the authors' index it was a neutral time, so the ratios above do not change. Their test over all three phases does: p goes from 0.094 to 0.072 for goose-beaked whales (0.090 in the paper) and from 0.042 to 0.028 for Blainville's
- **Other years for the boats:** NOAA's index of today makes that period an El Niño. With it and the five back the test gives p = 0.023 and 0.069, and is as strong in 1 of 25 other years for goose-beaked whales and in none for Blainville's. Without the five, in 4 and 3

## Use it

[days-mended.csv](days-mended.csv) has the columns of the two released files and before them:

| Column | |
| --- | --- |
| `site`, `dep`, `recorder` | The place, the name in the file, and the right number of the recorder |
| `date`, `day` | Hawaiian time |
| `hours` | How many hours of the day had a recording with labels around, by the [hourly table](https://github.com/DenisSergeevitch/whales2human/pull/4540). **Take only days with more than 0.** The archive of NOAA calls 20 of all these hours unusable |
| `labels` | "none" for the 148 days. This is what the planned counts leave out |

The numbers of detections are the authors' own. No detection does not mean no whale.

```sh
# HOURS: hawaii-hours.csv.gz of T-4540. DAILY: the folder with the release, meiv2.data and pdo.txt. inputs.sha256 has what we used
python3 days.py HOURS DAILY && python3 mend.py HOURS DAILY
for how in control without recorders mended; do Rscript run.R $how DAILY > $how.txt; done
Rscript run.R draws DAILY 1 200 > draws.txt
Rscript run.R local DAILY HOURS > local.txt
(echo how,site,index,years_moved,models_that_keep_it,aicc_saved,by_class
 for how in planned alone worth; do Rscript run.R years DAILY Hawaii -30 7 $how; Rscript run.R years DAILY Manawai -60 9 $how; done
 Rscript run.R years DAILY Manawai -60 9 places) > other-years.csv
python3 tell.py > other-years.txt
python3 boats.py HOURS DAILY > boats.txt
```

R 4.6 with mgcv 1.9-4 and MuMIn 1.48, Python 3.12 with NumPy, pandas and SciPy. All of it takes one to two hours on one core.

**Data:** Ziegenhorn and others (2023), [10.5061/dryad.3n5tb2rq4](https://doi.org/10.5061/dryad.3n5tb2rq4), CC0, their [program](https://doi.org/10.5281/zenodo.10011944), MIT, and the labels, Ziegenhorn (2022), [10.5061/dryad.8pk0p2npb](https://doi.org/10.5061/dryad.8pk0p2npb), CC0, through [this version](https://github.com/lemonleks/whales2human/blob/c1be39034356217441a6cf04e44af38fe3af587b/experiments/false-silence/hawaii-hours.csv.gz) of the mended hourly table. The boats: [enso_beaked](https://github.com/dannybarrios/enso_beaked), no licence, so only our numbers from it are here. The indices: [MEI.v2](https://psl.noaa.gov/enso/mei/data/meiv2.data) and [PDO](https://www.ncei.noaa.gov/pub/data/cmb/ersst/v5/index/ersst.v5.pdo.dat) of NOAA, taken on 28 December 2026. Nobody outside has been told yet. If you find a mistake, please open an issue or write to @lemonleks here.
