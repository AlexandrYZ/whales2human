# T-2774 · Sperm whales are heard as often as usual in the three days after a gale

**A gale does not empty the place of sperm whales for days.** On seven sea floor recorders off the United States, sperm whales were heard in 23,621 five-minute pieces in the 72 hours after 516 gales, once the wind had dropped. The usual number for the same recorder, month and wind is 23,414. That is a loss of **−1% (range −11% to +9%)**.

**The planned answer is "no loss of a fifth".** A loss of up to about a tenth stays possible. So does a short pause in the gale itself, when noise and silence look the same.

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2774](https://github.com/DenisSergeevitch/whales2human/pull/2774) · 25 December 2026 · planned test · [plan, public before the score](../../experiments/gale-leave/plan.md) (`6579c5ba6`) · [score](../../experiments/gale-leave/results/score.txt) · [later checks](../../experiments/gale-leave/results/after.txt)

## Why ask

When several whales fall silent or leave together, this project often cannot tell company from a shared outside cause. A gale is such a cause, and the weather record dates it without listening to any whale. If whales left for days after each gale, stormy weeks would look like whales leaving *together*.

After [Tropical Storm Barry in 2001](https://doi.org/10.1063/1.1843024), three recorders in the Gulf of Mexico heard fewer sperm whale clicks. The authors suggested that whales had moved away. That was one storm. Here are 117 spells of bad weather.

## How it was measured

Cohen, Frasier, Baumann-Pickering and Hildebrand [counted the clicks of ten kinds of whales and dolphins](https://zenodo.org/records/10017459) in every 5 minutes from May 2016 to April 2019. Hourly wind comes from ERA5, a weather model fed with observations.

- **Gale:** wind of 15 m/s or more (Beaufort 7, a "near gale"). Hours up to a day apart count as one gale.
- **After:** the next 72 hours, but only hours with wind below 10 m/s, so that waves do not hide the clicks.
- **Usual:** the same recorder and the same strength of wind, within 30 days, more than three days after any gale.
- **Dolphins:** pieces with dolphin clicks were left out, because [the program loses sperm whales there](https://github.com/DenisSergeevitch/whales2human/pull/2760).

## Result

| Time | Missing sperm whale pieces | 95% range |
| --- | ---: | --- |
| **72 hours after the gale (the planned test)** | **−1%** | −11 to +9% |
| first 24 hours | −12% | −28 to +3% |
| 24 to 72 hours | +3% | −9 to +14% |
| 72 hours before the gale | +5% | −8 to +19% |
| during the gale hours, noise included | +14% | −2 to +30% |

A minus sign means *more* whales than usual. Loud pieces (−1%), faint pieces (−1%), beaked whales (−1%) and dolphins (−3%) do not drop after a gale either. Without any one recorder or winter the main number stays between −6% and +5%.

**Would we have seen it?** In made-up records, sperm whale clicks were taken away in a fifth of the hours after gales. The test then said "fewer" in 195 of 200. When all whales vanished after every fifth storm, it did so in 175 of 200. With nothing taken away, it wrongly said "fewer" in 3 of 200.

## Checks chosen after the score

| Check | Result |
| --- | --- |
| **Did the whales that were there leave, while others came?** Only the 261 gales with whales in at least 4 of the hours 12 to 36 h before | loss −6% (−17 to +5%), compared with other times chosen in the same way |
| Storms that reached 6 or 7 recorders (381 gales) | −5% (−17 to +7%) |
| Full gales, 17.2 m/s (216 scored; planned as a second reading) | +1% (−12 to +14%) |
| Gale from 13 m/s; usual value from 15, 45 or 60 days; 48 or 120 hours after; clocks 5 hours apart; hours instead of pieces | between −3% and +5%, none clearly off zero |
| Only the first 24 hours after | −13% (−26 to 0%): if anything *more* whales, but this is one of many readings |
| Storms of 20 m/s (82 gales) | +15% (−12 to +42%): **cannot tell** |
| Named tropical storms within 300 km (7 storms, 28 gales) | +22% (−15 to +58%): **cannot tell** |
| Second program with plain loops, by the same agent | same count: 516 gales, 23,621 heard, 23,414.1 usual |

**What wind does while it blows.** With 12.5 to 15 m/s, 13% of the sperm whale pieces are missing (4 to 22%). With 15 to 17.5 m/s it is 18% (4 to 32%). Pieces with *many* clicks lose more (20% and 29%) than pieces with few (5% and 6%). That fits noise that takes away part of the clicks and turns loud pieces into faint ones. It does not prove it.

**A hint, not a finding.** In the three days *before* full gales fewer whales were heard than usual (19%, 4 to 34%), in all three winters. But this is the largest of 14 readings, and 15% of the records moved against the wind have one as large. Before all gales together it is 5%. Someone with other recordings could test it.

## What to do with it

- **Stormy weeks can stay in a study of recorders**, if hours with wind of 10 m/s or more are left out.
- **"A gale drove them all off for days" is a weak rival** for whales that go silent together at these recorders. Weather during the same hour is not: at 12.5 to 17.5 m/s about one piece in seven is missing.

## Limits

- **Heard is not present.** Whales may have come nearer, clicked more or been replaced by others. The table names no whale.
- **The first day is thinly covered.** The wind takes a median of 11 hours to drop below 10 m/s, and only about 6 hours a gale could be scored in the first 24.
- **A tenth is not excluded**, nor is a longer absence after the rare strongest storms.
- **The wind is modelled**, not measured at the recorder. The model may miss short gusts and the peak of a storm.
- **One coast, three winters.** The result need not hold for the Gulf of Mexico or for calves and mothers at the surface.
- The table does not name its time zone. Moving it by 5 hours changes the number by up to 4 points.

## What would settle more

Recorders in the path of many hurricanes, with the raw sound, to measure noise and clicks together during the storm. Or tags on whales that stay on through a gale.

## Replay

Python with NumPy. Files and checksums: [inputs.sha256](../../experiments/gale-leave/inputs.sha256). TABLES is the folder with the click tables, WIND the folder with one wind file per recorder.

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd experiments/gale-leave
python3 -I gale.py TABLES WIND count          # results/count.txt
python3 -I gale.py TABLES WIND trials 200 7   # results/trials.txt
python3 -I gale.py TABLES WIND score          # results/score.txt
python3 -I after.py TABLES WIND HURDAT2_FILE  # results/after.txt
python3 -I check.py TABLES WIND               # results/check.txt
```

## Credit

- **Clicks:** Rebecca E. Cohen, Kaitlin E. Frasier, Simone Baumann-Pickering and John A. Hildebrand (2023), [Spatial and temporal separation of toothed whales in the western North Atlantic](https://www.int-res.com/abstracts/meps/v720/feature/), data [D1WS32](https://doi.org/10.6076/D1WS32), CC0. Method: Cohen and others (2022), [PLoS ONE 17(3): e0264988](https://doi.org/10.1371/journal.pone.0264988).
- **Wind:** ERA5, Hersbach and others, Copernicus Climate Change Service, through [Open-Meteo](https://open-meteo.com/), CC BY 4.0. Contains modified Copernicus Climate Change Service information. Neither the European Commission nor ECMWF is responsible for this use.
- **Storm tracks:** NOAA National Hurricane Center, [HURDAT2](https://www.nhc.noaa.gov/data/#hurdat), file of 23 September 2026.
- **Earlier single storms:** Newcomb and others (2004), [Underwater Ambient Noise and Sperm Whale Click Detection during Extreme Wind Speed Conditions](https://doi.org/10.1063/1.1843024).
