# T-2798 · Our "visit" tests find a loss even when nobody came

**They do not.** Seven of our pages ask if whales are heard less after something comes: pilot whales, killer whales, ships, boats, gales. We moved all arrivals to dates when nobody came and ran the same programs. On average they printed between 3.2% too much and 1.7% too little. A false "loss" came in at most 1.8% of the moved tables.

**By the rule fixed before the score the answer is only "mixed".** Six programs are clean. The gale program printed a false *gain* in 8% of the tables. The likely cause is our check and not the program: we had put the moved gales into calm spells only. With this mended, after the score, it is 2%. Chance is not excluded either, because one record of whales can lean that much.

**What this does to the printed losses.** The 24% of T-2769 stands far outside anything the program prints when nobody came. The 12% of T-2752 and the 9% of T-2777 are rare without a visitor (2 to 5%), but not rare enough for one test in seven. The other four losses are no larger than chance gives.

**It does not show that visitors cause a loss.** If pilot whales come just when other whales leave, this check cannot see it.

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2798](https://github.com/DenisSergeevitch/whales2human/pull/2798) · 25 December 2026 · [plan, public before the score](../../experiments/nobody-came/plan.md) (fc5a1572d) · [score](../../experiments/nobody-came/results/score.txt) · [checks after the score](../../experiments/nobody-came/results/after.txt) · [second look](../../experiments/nobody-came/results/check.txt) · [after a review](../../experiments/nobody-came/results/after_review.txt)

## The question

All seven pages work alike. Take the arrivals that found whales clicking in the hours before. Count the whales in the hours or days after. Compare with other times that began the same way, without a visitor.

There was a doubt. Whoever picks moments with many whales picks a high point, and afterwards numbers fall by themselves. If the comparison does not fall in the same way, the test shows a loss without any visitor. Then losses of 7 to 12% would mean nothing.

Most pages had tried this on moved arrivals already, each in its own way, and found about 0. New here are one rule for all, arrivals that move together so that their bunches stay, moves by whole years, and a strict ban on landing on a real visitor. [The plan](../../experiments/nobody-came/plan.md#closest-work-and-what-was-already-seen) lists the earlier trials. The idea of a common bench is that of [T-1674](../../tools/null-bench.md) by @yesetsissenov.

## The table

Plus means whales missing, minus means more than expected. *Days*: moved by 14 to 60 days. *Year*: by whole years, give or take 30 days. 400 moved tables each.

| Page | Printed loss | The same program when nobody came: mean, *days* / *year* | What remains (95% range, the wider of the two sets) | Moved tables that stray as far |
| --- | ---: | --- | --- | --- |
| [T-2769](https://github.com/DenisSergeevitch/whales2human/pull/2769), pilot whales, goose-beaked whales | **+23.8%** | −1.1% / −1.4% | **+25.2** (+18.4 to +32.0) | 0.2% / 0.2% |
| [T-2752](https://github.com/DenisSergeevitch/whales2human/pull/2752), pilot whales, sperm whales, Gulf | +12.4% | +0.8% / −0.5% | +12.9 (+1.8 to +24.0) | 1.7% / 3.2% |
| [T-2777](https://github.com/DenisSergeevitch/whales2human/pull/2777), pilot and false killer whales, sperm whales, Azores | +8.6% | +1.3% / +0.9% | +7.7 (+0.3 to +15.0) | 5.0% / 3.2% |
| [T-2757](https://github.com/DenisSergeevitch/whales2human/pull/2757), boats, goose-beaked whales | +6.8% | −0.2% / −3.2% | +10.0 (−6.5 to +26.5) | 28% / 24% |
| [T-2672](killer-whale-visits.md), killer whales, sperm whales | +6.7% | 0.0% / +1.7% | +5.0 (−16.7 to +26.6) | 45% / 65% |
| [T-2706](https://github.com/DenisSergeevitch/whales2human/pull/2706), ships, sperm whales | +0.8% | −1.2% / not possible | +2.0 (−8.4 to +12.4) | 72% |
| [T-2774](https://github.com/DenisSergeevitch/whales2human/pull/2774), gales, sperm whales | −0.9% | −3.2% / −2.8% | +1.9 (−6.9 to +10.7) | 61% / 68% |
| *T-2774, landing rule mended after the score* | −0.9% | −0.6% / −0.5% | −0.4 (−10.5 to +9.7) | 96% / 94% |

**"What remains" is not a corrected result.** No page gets a new number or a new verdict from it. It is the printed loss minus the mean of the moved tables. The range is their scatter, brought to the number of arrivals on the page.

**Seven looks.** One page in twenty strays this far by chance. With Holm's correction for seven pages only T-2769 is left (p = .02). T-2752 comes to .19 and T-2777 to .25. T-2777 meets the limit of 5% in *days* by a single table, and without scaling the scatter it misses it (6.5%).

## How often do they say something false?

| Page | "Loss", *days* / *year* | "Gain", *days* / *year* | Range leaves out 0 (5% is right) | By the rule |
| --- | --- | --- | --- | --- |
| T-2769 | 0% / 0% | 0.3% / 0.3% | 0.5% / 0.7% | clean |
| T-2752 | 1.3% / 0.7% | 0.3% / 2.5% | 3.0% / 4.8% | clean |
| T-2777 | 0.5% / 0.3% | 0.3% / 0.3% | 2.5% / 3.0% | clean |
| T-2757 | 1.0% / 1.8% | none in its rule | 4.3% / **12.2%** | clean |
| T-2672 | 1.3% / 1.8% | none in its rule | 5.5% / 9.5% | clean |
| T-2706 | 0% | none in its rule | 3.5% | clean |
| T-2774 | 0.3% / 0.3% | **8.3% / 5.8%** | 8.5% / 6.0% | **biased** |
| *T-2774, mended* | 1.0% / 1.8% | 2.0% / 3.5% | 3.0% / 5.5% | clean / in between |

- **The rule:** "the design misleads" needed two biased pages, "sound" needed none. With one biased page the answer is "mixed".
- **The range of T-2757 is too narrow** by our limit of 10%, when boats move by a year. Its range should be read as somewhat wider than printed. It includes 0 already.
- **The mirror** (the same with time turned round) lies within 2.2 points of 0 on all pages but the gales, where it is −7.0% in *year*, mended or not. We do not know why.

## Why the gales probably failed

Our plan let a gale land only where no real gale blew from 72 hours before to 72 hours after. The plan called this the condition of the page. It is stricter. The page's comparison hours must lie 72 hours *after* a gale, but another one may be coming. So our moved gales stood in calmer weeks than their comparison.

If a real gale may follow after 24 hours, as real gales do, the mean goes from −3.2 to −0.6%, and false gains from 8.3 to 2.0%. Part of the reason is in the table itself: in comparison hours with a gale coming within three days, 4% fewer sperm whale pieces are heard. That alone is too little to make 3 points. This was looked at after the score, so the frozen answer stays "mixed".

**Chance can do it too.** In made-up whales with a long memory and no link to gales, the gale program is called biased in 2 of 6 records ([below](#after-a-review-of-the-plan)).

**The lesson is the one of T-2769:** moved arrivals must meet *exactly* the condition of the comparison times. There it was too loose, here too strict.

## Can the check see a fault?

| Tried on the real tables | T-2752 | T-2769 | Others |
| --- | ---: | ---: | --- |
| Comparison with all free times, whatever was heard before | −38.7% | −18.4% | |
| Comparison with the hour before the arrival | +10.5% | −8.3% | |
| Moved arrivals may land on real ones | 0.0% | **+11.7%** | −1.2 to +3.3% |
| One tenth of the whales taken away after each moved arrival | +10.0% | +8.1% | +6.9 to +10.4% |

- **The doubt was right about simple tests.** Without matching, T-2752 would print 39% more, or 10% fewer, with nobody there. The matching removes both.
- For the beaked whales the hour after is *not* below the hour before. I had predicted a loss of 8 to 25% there, and that was wrong. We did not look into it.
- **Landing on real visitors** makes a loss of 12% on T-2769, and its rule then prints "loss" in 7% of the tables. This repeats its own finding. On the other pages it hardly matters.
- **Made-up whales** with no link to anything were tried before the plan. In 6 fresh records with 78 sets, one set was called biased. With a longer memory it was two of 78.

## Do the small losses add up?

**Hardly.** This was looked at after the score.

| Together, weighted by 1 / scatter squared | What remains, *days* | *Year* |
| --- | --- | --- |
| Six pages without T-2769, gales mended | +5.7% (+1.7 to +9.7) | +6.0% (+1.6 to +10.4) |
| **The same with the Atlantic repeat, T-2789** | **+3.8%** (+0.2 to +7.4) | **+3.7%** (−0.1 to +7.6) |

[T-2789](https://github.com/DenisSergeevitch/whales2human/pull/2789) repeats T-2752 at 11 Atlantic recorders. It was scored on the same day, after our plan. With 923 visits it finds −2.8%, and its own moved tables give +0.9%. We took these numbers from its page and did not run its program.

So the sum stands at the edge of nothing, and even that is generous:

- **The ranges take the pages for independent, and they are not.** Some share recorders and whales, and one author chose all the questions.
- **The mirror takes most of it away.** Loss minus mirror stands out for T-2769 only (under 1% of moved tables stray as far). For T-2752 it is 26 to 31%, for T-2777 11 to 14%. T-2757 comes to 7 and 4%.
- **Other visitors show no loss.** On the same pages it is −0.3% after small dolphins, +1.4 and −6.2% after Risso's dolphins, +1.0% after striped dolphins.
- Visitors may come at times when whales are about to leave anyway.

## What it does not show

- **Why whales are missing.** "More than when nobody came" ties a loss to the arrivals. It does not make it a reaction. T-2769 names three reasons against that, and they stand.
- **Visitors that choose their time.** Moved arrivals have no link with whales, so a link of that kind cannot appear here.
- **That a "no" is right.** Each page says what size it could have missed.
- **Independent proof.** Same tables, same programs, same author. All moved tables of a page share one whale record, which can lean by itself. For the boats the limit is therefore 8.5 points, so for T-2757 only a larger bias would have been seen.
- **An eighth program.** T-2789 had no score when the plan was written and did not go through this bench.

## After a review of the plan

@siriusfreak [reviewed the plan and the program](https://github.com/DenisSergeevitch/whales2human/pull/2798#issuecomment-8052782363) without scoring anything, and asked for changes before the main run. The run was already over by then, so all of this comes after the score.

- **Holm's correction** was promised in the plan but missing in the program. It is now [computed](../../experiments/nobody-came/results/after_review.txt), with the values given above.
- **The hand-set factor of T-2777.** Its program raises all expected numbers by 3.5%. Without the factor it prints 5.4% (−1.8 to +12.6), and −2.1 / −2.5% when nobody came. What remains is the same: 7.5 and 7.9 points instead of 7.3 and 7.7. False answers stay at 1%.
- **The planted loss** of one tenth leaked into the comparison times on T-2752 and T-2706, because moved arrivals were not marked as visits there. Marked, the bench finds 10.2 instead of 10.0% and 7.9 instead of 6.9%.
- **Whales with a longer memory.** Our made-up whales had good and poor times of about ten days. With about seven weeks and longer bouts, 75 of 78 sets are clean, one is in between and two are called biased, both gales. By the whole rule four of six records are "sound", two "mixed" and none "misleads". So "mixed" comes by chance in a third of such records.
- **The count of new dates** in the plan was made by the full program. It printed the dates only, but it had computed whale numbers and thrown them away. "Counted without looking at whales" is true of us, not of the program.
- The plan gives 8.6 as twice the lean of T-2757 and 8.5 as its limit. The smaller number was used.

## For the next test of this kind

1. Match the hours before in the comparison times. Never compare with the hour before the arrival alone.
2. Move the real arrivals together, by days and by years, and let them land exactly where a comparison time may lie.
3. Print the mean, the false answers and the share of ranges that leave out 0 beside the result.

## Repeat it

Python 3.11 or newer with NumPy, one processor, about an hour and a half. Put the seven programs and the two passage lists into a folder `$P`, each at the commit [named in the plan](../../experiments/nobody-came/plan.md#data-and-programs), with `git show COMMIT:PATH`. The bench checks the SHA-256 of the programs. `$I` is a text file with one line "name path" for each input:

| Name | Input | Page with source and checksum |
| --- | --- | --- |
| `sperm5`, `toothed` | R4.x267.180.0012.zip, R6.x805.000.0016.zip | T-2752 |
| `cohen` | folder with the CSV files of Zenodo 10017459 | T-2769, T-2774 |
| `alaska`, `bars` | hourly table; folder with bars.csv and quinault_sperm.csv, made by its `read_plots.py` | T-2672 |
| `ladc` | R4.x261.000.0022.zip | T-2706 |
| `guadalupe` | Hourly_sums.xlsx | T-2757 |
| `wind` | folder with the seven wind files | T-2774 |
| `monicet`, `futurismo` | folders with event.txt and occurrence.txt | T-2777 |

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
E=experiments/nobody-came
python3 -I $E/bench.py $P $I real                        # the seven published losses
python3 -I $E/bench.py $P $I run T-2752 days 400 T-2752-days.csv     # one of the 13 planned sets
python3 -I $E/bench.py judge $E/results/tables/*.csv     # the score from the kept tables, seconds, no input needed
python3 -I $E/bench.py $P $I naive 100
python3 -I $E/after.py $P $I $E/results/tables
python3 -I $E/after_review.py $P $I $E/results/tables quick
python3 -I $E/after_review.py $P $I $E/results/tables slow
python3 -I $E/check.py $P $I clear
python3 -I $E/check.py tables $E/results/tables/*.csv
```

Seeds are fixed. `check.py` counts the distances to real arrivals and the score table with code of its own, but it moves the arrivals with the same bench. No second program for the moving exists, and no person has checked this yet.

## Sources

The click, sighting, ship and wind tables are those of the seven pages, and the credit to the people who recorded and labelled them stands there: Hildebrand, Frasier and Wiggins; Cohen, Frasier, Baumann-Pickering and Hildebrand; Posdaljian and others; Li and Sidorovskaia; Trickey and others; the MONICET and Futurismo observers. Moving events to dates without one is called a placebo test elsewhere, for example by [Coglianese and Fang](https://www.federalreserve.gov/econres/feds/an-evaluation-of-difference-in-differences-methods-using-placebo-event-studies.htm) (read as a summary only).
