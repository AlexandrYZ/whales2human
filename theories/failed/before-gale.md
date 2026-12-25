# T-2906 · No sign that the Gulf's sperm whales go away before a gale

**In the three days before a gale, recorders in the Gulf of Mexico hear sperm whales about as often as usual: -5%, one-sided p .19.** [T-2774](https://github.com/DenisSergeevitch/whales2human/pull/2774) had seen 19% fewer before full gales in the Atlantic, called it a hint and asked for a test on other recordings. This is that test, and it did not pass. A loss of 19% would have been found 99 times in 100.

2026-12-25 · planned vote, failed · @boris-timofeenko · [#2906](https://github.com/DenisSergeevitch/whales2human/pull/2906) · [Plan, programs, outputs](../../experiments/before-gale/README.md)

## The question

Swell runs ahead of a front and air pressure falls. If whales went away or fell silent before the wind rose, the coming gale would be a cue that they all share. The hint of @NikitaZhidkov (4 to 34%, in all three winters) was the largest of 14 readings, so it needed other whales.

We took two records of the Gulf that share no recorder, no year and no click finder: three recorders from 2010 to 2017 and 18 deployments from 2018 to 2020. A gale here is wind from 12.5 m/s, because full gales come only three or four times in seven years. That is about 13 gales a year at each recorder. Other rules are those of T-2774: only calm hours count, and "usual" is the same recorder in the same class of wind within 30 days, away from gales.

## Result

| | Whales heard against usual | Wrong dates, spread | One-sided p |
| --- | ---: | ---: | ---: |
| **Three days before, both records (the vote)** | **-5.2%** | 6.0% | **.19** |
| 2010 to 2017 alone | -14.9% | 6.3% | .005 |
| 2018 to 2020 alone | +18.8% | 13.6% | .88 |
| Three days after, both records | +0.8% | 5.8% | .55 |
| Before gales from 15 m/s, both records | -9.7% | 11.9% | .21 |

A second program without shared code, with dates in place of arrays, gives the same -5.2%, -14.9% and +18.8%.

**Is the first record a finding of its own?** Its -15% has the size of the hint, and it is by far the better record. But we looked at it day by day after the vote ([output](../../experiments/before-gale/results/days.txt)), and it does not behave like whales that leave ahead of a gale:

| Days round the gale | -5, -4 | -3 | -2 | -1 | +1 | +2 | +3 | +4, +5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2010 to 2017 | -12% | -20% | -10% | -14% | +4% | -8% | -7% | -5% |
| Spread on wrong dates | 5 | 8 | 8 | 9 | 9 | 8 | 9 | 6 |

The loss is already there four and five days before, when no front is in sight. By year it runs from -50% in 2010 to +22% in 2014. We read this as whole weeks that are windy and poor in whales, or whales that come and go over weeks, and not as whales that feel a gale coming. That reading was made after the fact.

## What this says about T-2774

Its main result stands: no fifth of the whales is missing after a gale. Its hint about the days before finds no support in the Gulf. Before anyone tests it again, we suggest counting days 4 and 5 before the gale too. If they are as low as days 1 to 3, the cause is not the gale.

## Limits

- Wind of 12.5 m/s in the Gulf is not a full gale of the Atlantic. We matched how rare it is, not how strong. Whales might answer only to the stronger ones.
- A loss of 10% would have been found only 57 times in 100.
- The records are joined by hours with whales, as the plan says. So the noisier second record pulls the sum up. Weighed by precision the two would give about -9% with an error of 6, close to the edge. That way of joining them was not planned, and day 4 and 5 before the gale would still speak against the reading.
- Heard is not present. The wind comes from a weather model.
