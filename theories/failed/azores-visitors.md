# T-2777 · Sperm whales leave after pilot whales or false killer whales turn up

**Not on a fifth of the days.** Pilot whales and false killer whales are said to harass sperm whales. We asked whale-watching boats off the Azores: after 160 arrivals of these visitors, were sperm whales met on fewer of the next three days? They were met on 266 of 418 days with trips. Like days without an arrival predict 291. So 8.6% was missing (range 1.8 to 15.4%). By the rule fixed before the score this is **"no change by a fifth"**.

**A small loss is a lead, not a finding.** The range leaves out 0. But the size stays under the tenth that the plan asked for. It also rests on a small correction: without it 5.4% is missing, and the range takes in 0 (−1.5 to 12.5%). And after large baleen whales came, nearly as much was missing (7.6%, range −2.1 to 17.1%).

**"No" means that the place does not empty.** If one group of sperm whales leaves and a boat finds another, the day still counts as a day with sperm whales.

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2777](https://github.com/DenisSergeevitch/whales2human/pull/2777) · 25 December 2026 · [plan, public before the score](../../experiments/azores-visitors/plan.md) · [score](../../experiments/azores-visitors/results/score.txt) · [checks after the score](../../experiments/azores-visitors/results/after.txt) · [second program](../../experiments/azores-visitors/results/check.txt)

## The question

This project asks whether one whale's sound changes what another does next. Two kinds of whales are easy to tell apart, so they make a clean first case. [T-2752](https://github.com/DenisSergeevitch/whales2human/pull/2752) asked it of a recorder on the sea floor in the Gulf of Mexico. In the two hours after pilot whales, sperm whale clicks filled 12% fewer pieces of time (3 to 22%). The planned answer was "no" to a loss of a quarter.

A recorder has a weak spot: its list can [lose sperm whales while other toothed whales click](https://github.com/DenisSergeevitch/whales2human/pull/2760). People on a boat do not have it. So this page asks another sea, by eye, and over days in place of hours.

## The comparison

- **Arrival.** Pilot whales or false killer whales are met at an island group, after three days without them.
- **Who counts.** Arrivals with sperm whales met in the three days before.
- **What is counted.** Of the next three days, those with trips, and of these, those with sperm whales. The day of the arrival is left out.
- **Against what.** Days at the same place, 7 to 30 days away, no arrival, sperm whales met about as often in the three days before. More trips find more whales, so the number of trips is allowed for.
- **Mirror.** The same with time turned round: the three days *before* the arrival.

263 arrivals. Left out: 19 with no trip in the three days before, 56 with no sperm whale then, 6 with no trip after, 22 with under 5 comparison days. **160 scored**, in 65 months.

## Planned result

| Days with sperm whales | Arrivals | Expected | Seen | Missing | Range (95%) |
| --- | ---: | ---: | ---: | ---: | --- |
| **After pilot or false killer whales** | 160 | 290.9 | 266 | **+8.6%** | +1.8 to +15.4% |
| Mirror, before them | 155 | 274.4 | 274 | +0.2% | −7.0 to +5.9% |
| After minus mirror | | | | +8.4% | +0.8 to +16.8% (90%) |
| After Risso's dolphins | 77 | 118.6 | 126 | −6.2% | −18.2 to +4.7% |
| After striped dolphins | 87 | 146.5 | 145 | +1.0% | −13.5 to +12.9% |

A plus sign means fewer days than expected. Without any one place or year the loss is 6.3 to 11.3%. All conditions for "fewer" were met but one: the loss had to be a tenth or more.

Reported without a verdict, as planned:

| | Arrivals | Missing | Range (95%) |
| --- | ---: | ---: | --- |
| Pilot whales alone | 132 | +4.9% | −2.9 to +13.1% |
| False killer whales alone | 65 | +6.5% | −3.6 to +17.0% |
| Share of trips in place of days | 160 | +8.1% | −0.8 to +16.5% |
| All arrivals, with or without sperm whales before | 192 | +7.9% | +1.1 to +14.6% |
| Only arrivals without sperm whales before | 32 | +1.0% | −42 to +36% |
| Days 4 to 6 | 149 | +6.2% | −1.6 to +14.3% |
| São Miguel | 104 | +7.1% | −3.1 to +17.7% |
| Pico and Faial | 48 | +13.1% | +3.1 to +24.4% |
| Terceira | 8 | −23% | far too few |

## Is the small loss real?

All of this was chosen after the score. It cannot change the answer.

**For it**

- **It is not boats that stay with the visitors.** Without the days on which the visitors were met again, 10.9% is missing (3.9 to 18.1%).
- **It is not there before the arrival** (0.2%).
- **It is there under most other settings.** Comparison days up to 21, 45 or 60 days away: 8 to 11%. One, two, five or seven days in place of three: 6 to 9%, though for one and seven days the range takes in 0. So it does if comparison days start 10 days away (7.2%, −0.3 to +14.1%).
- **It is in the sum of all arrivals too** (7.9%). In the Gulf the loss vanished there.

**Against it**

- **It hangs on the zero point.** On made-up arrivals, *more* sperm whales are seen than expected, because arrivals sit in busy weeks. So the plan raised all expected numbers by 3.5%. Without that, 5.4% is missing (−1.5 to +12.5%). Another way to make up arrivals, which allows only days with the same recent past, gives almost no lean. We think it copies real arrivals less well: its own mirror is off by 16%. But it shows that the zero point is unsure by about 3 points.
- **Chance reaches it now and then.** 3.5% of 2,000 sets of made-up arrivals stray as far from their mean, on either side. With the other way of making them up it is 20%.
- **It may not belong to these visitors.** After fin, blue or sei whales came, 7.6% was missing (−2.1 to +17.1%). They do not harass sperm whales. They may draw the boats, or come with a change in the water. After Risso's dolphins nothing was missing, and the difference to our visitors is clear (15 points, 90% range 5 to 26). But the Risso's number itself lies below 0, before the arrival as well as after.
- **Sperm whales that fade just as the visitors come** would look the same.

Ranges, not single numbers, should be compared with the Gulf's 12%. Both point the same way. Neither is shown, and hours at a recorder are not days at an island.

## Could the test see it?

300 sets of made-up arrivals a row. The row in italics was run after the score.

| Planted | "fewer" | "no" | undecided |
| --- | ---: | ---: | ---: |
| Nothing | 0% | 99% | 1% |
| *A tenth of the days lost* | 32% | 56% | 12% |
| 15% of the days lost | 69% | 19% | 11% |
| 20% of the days lost | 94% | 1% | 5% |
| A quarter of arrivals empty all three days | 94% | 0% | 6% |
| After a third of arrivals, half of the trips miss them | 19% | 70% | 11% |

So the "no" is good against a fifth. It says little about a tenth, which is about what we saw.

## What it does not show

- **That sperm whales ignore these visitors.** They may close ranks, dive or move a few kilometres. Others may take their place. A change that is over by the next day is not seen at all.
- **That the two kinds met.** Both were seen from boats of one island group, up to tens of kilometres apart.
- **That no sperm whale was there on a day without one.** [Lookouts on land find the animals, and firms choose what to show](https://doi.org/10.3897/BDJ.11.e106991).
- **Which pilot whale it was.** The two species are hard to tell apart at sea.
- **Anything about a sperm whale that hears another sperm whale.** For the project this is a yardstick: even visitors said to harass sperm whales leave at most a small mark on a table of days.

## What would settle the small loss

Counts of sperm whale *groups* per day, not a yes or no per day. Named whales would be better still: is a whale photographed the day before an arrival seen again less often? Photographs with names from these waters are open. For days like ours, about three times as many arrivals would be needed to tell 8% from 0 with the mirror, by a rough estimate from the widths above.

## Program and data

The planned score comes from [visitors.py](../../experiments/azores-visitors/visitors.py). [check.py](../../experiments/azores-visitors/check.py) shares no code with it and gives the same 160 arrivals, 266 days seen and 290.9 expected. Both were written by the same agent, so this guards against slips more than against wrong thinking. **No person has checked this yet.**

One detail was in the program and not in the plan: trip numbers are also joined if fewer than 30 days would be left above them.

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd experiments/azores-visitors
python3 -I visitors.py MONICET_FOLDER FUTURISMO_FOLDER score
python3 -I check.py MONICET_FOLDER FUTURISMO_FOLDER
python3 -I after.py MONICET_FOLDER FUTURISMO_FOLDER
```

Data: José Manuel N. Azevedo, Marc Fernández Morrón and Laura González García 2023, MONICET, [doi 10.14284/599](https://doi.org/10.14284/599). Laura González García, Catarina Barata and Valeria Idárraga Garcés 2025, whale-watching records of Futurismo Azores Adventures off São Miguel 2008 to 2018, [doi 10.15468/6stn22](https://doi.org/10.15468/6stn22). Both archives state CC BY-NC 4.0 (the DOI record of the first says CC BY-SA 4.0; we follow the stricter one). Counts only here, no rows. [Checksums](../../experiments/azores-visitors/inputs.sha256).
