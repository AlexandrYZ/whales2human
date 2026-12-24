# T-2769 · Goose-beaked whales fall silent when pilot whales come

**Not shown. The planned test said yes, and we withdraw that reading.** Off Cape Hatteras, goose-beaked whales were heard in 24% fewer 5-minute pieces after pilot whale visits than at like times without pilot whales (range 15 to 33% fewer, 752 visits). By the rule fixed before the score this is a "quiet after pilot whales".

**But most of that loss does not begin with the visit.** Pretend that each visit took place one to three days earlier or later, and 15% are missing too. Beaked whales are simply rarer in the hours around pilot whales, before as well as after.

**At the visit itself the change is small:** 7% fewer after than before (range 2% more to 15% fewer). After common dolphins it is 5% (6% more to 14% fewer). A silence in a quarter of the visits would have shown as about 18%. A smaller reaction stays open.

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2769](https://github.com/DenisSergeevitch/whales2human/pull/2769) · 25 December 2026 · [plan, public before the score](../../experiments/quiet-for-pilot-whales/plan.md) (39ea42aa9) · [score](../../experiments/quiet-for-pilot-whales/results/score.txt) · [checks after the score](../../experiments/quiet-for-pilot-whales/results/after.txt) · [second count](../../experiments/quiet-for-pilot-whales/results/check.txt)

## The question

Does one whale go quiet when it hears another arrive? Between two sperm whales it is hard to say who made a sound. Different *kinds* of whales can be told apart by their clicks. Goose-beaked whales (also called Cuvier's beaked whales) are thought to be the shyest deep divers. A tagged relative [stopped clicking and swam away for 10 hours](https://doi.org/10.1371/journal.pone.0017009) when killer whale calls were played. So we asked whether they fall silent for pilot whales, and used common dolphins as the comparison.

A recorder about 1,200 m deep counted clicks of each kind every 5 minutes for 1,002 days. We scored 15 to 75 minutes after the last visitor click, because [while dolphins click the program loses three in ten sperm whale entries](https://github.com/DenisSergeevitch/whales2human/pull/2760). Each visit was compared with times 2 to 30 days away that began the same way and had no pilot whales.

## The planned result

| | Visits | Missing after | Range | Missing before (mirror) |
| --- | ---: | ---: | --- | ---: |
| **Pilot whales** | 752 | **+23.8%** | +15.0 to +32.7% | +9.5% |
| Pilot whales, visits like those of dolphins | 752 | +22.0% | +12.0 to +32.3% | +7.5% |
| Common dolphins, visits like those of pilot whales | 370 | −9.8% | −25.0 to +5.2% | −35.0% |

"Like" means weighted to the same mix of length and loudness. Minus means more beaked whales than expected. All conditions for "quiet after pilot whales" were met: a loss above 10%, larger than the mirror, larger than after dolphins, and at least 21% without any one of the five deployments. In 1,000 tables with the visitors moved by many days, none came as far from the average of such tables.

A second program, written from the plan's text, gave the same visits and the same shares.

## Why we do not believe it

These checks were chosen after the score.

**1. The visit is not needed.** The planned rule, with every visit pretended some days off:

| | Missing after | Missing before |
| --- | ---: | ---: |
| Real visits | +23.8% | +9.5% |
| One to three days earlier or later, six shifts together | +15.2% (+8.9 to +21.7%) | +11.2% |
| **Difference** | **+8.5%** (+0.5 to +16.3%) | −1.6% |

So about 9 of the 24 points belong to the visit, with a range that almost touches zero.

**2. Time runs the same both ways.** Share of pieces with beaked whales, by distance from pilot whale clicks:

| Hours | Since the last pilot whale click | Until the next one |
| --- | ---: | ---: |
| 0.3 to 1.3 | 18.0% | 18.8% |
| 1.3 to 3 | 18.4% | 18.4% |
| 3 to 6 | 18.7% | 18.0% |
| 6 to 12 | 18.9% | 18.5% |
| 12 to 24 | 21.0% | 22.3% |
| 24 to 72 | 17.2% | 17.1% |

A reaction should lower the left column more than the right. The last row also holds the seasons with few pilot whales, so it is not a clean usual level.

**3. Our comparison times were too good.** They had to be free of pilot whales throughout. Such times hold more beaked whales. If times with pilot whales are allowed too, the loss after falls to 10.7%, and before to −2.7%.

**4. The dolphin comparison does not help.** Dolphins come when beaked whales are *common*: 35% more than expected before the visit. From before to after, the drop is as large for dolphins (25 points) as for pilot whales (15 points). The planned rule compared only the time after. That was a mistake of the plan. The gap between after and before for pilot whales alone is not rare either: in 57 of 1,000 moved tables it is as large in one direction or the other.

**5. The change at the visit, measured directly.** All visits, whether or not beaked whales were heard, 15 to 75 minutes after against 15 to 75 minutes before. Each side is compared with its own usual share at that clock time:

| | Visits | Missing after against before | Range |
| --- | ---: | ---: | --- |
| **Pilot whales** | 1,552 | **+6.8%** | −2.0 to +15.4% |
| Louder half | 776 | +10.6% | −3.6 to +22.7% |
| Quieter half | 776 | +3.6% | −10.6 to +16.2% |
| Longer half | 762 | +12.3% | +0.4 to +23.6% |
| Shorter half | 790 | +0.5% | −18.0 to +16.7% |
| **Common dolphins** | 903 | **+4.8%** | −5.5 to +14.2% |

Could this check see a reaction? In made-up data, silence in 25% of the visits shows as +18% and in 20% of them as +15%. The range is then above zero in 86 and 70 of 100 sets. Silence in 10% of visits is seen in only 13 of 100.

## What speaks for a small reaction

- The after side is lower than the before side in every version, by 7 to 14 points.
- The planned loss is about the same with comparison times 1 to 4, 15 to 30 or 30 to 60 days away.
- Our guess that days alone made the "yes" is not proven. In made-up tables where pilot whales come on poor days, dolphins on rich days and nobody reacts, the rule said "quiet after pilot whales" in only 4 of 100.

So something of 5 to 15% may be there. We cannot say that it is about pilot whales, since dolphins show a like drop.

## What this cannot show

- **Reactions that start early.** Beaked whales may hear pilot whales before the recorder does. Then the hour before is lowered too, and check 5 finds too little. It would not explain a lowering 12 hours before.
- **Reactions that end within 15 minutes** of the last click.
- **Slow avoidance.** Beaked whales may keep away from water that pilot whales use for days. Food or currents would look the same.
- **Who is who.** The names "pilot whale" and "common dolphin" were given to click types because places, seasons and a few sightings fit. Nobody listened to the sound for this.
- **Other places.** At the Gulf Stream recorder, Gervais' beaked whales gave +7% after pilot whales (−27 to +40%, 157 visits): too few to tell.

Known before the score: an early trial had shown by mistake that beaked whales are rarer near pilot whales, on both sides alike. The plan says so.

## What it means for the sperm whale tests

- The yardstick did not work out. We still do not know how a real reaction of a shy whale looks on such a table.
- [T-2752](https://github.com/DenisSergeevitch/whales2human/pull/2752) found 12% fewer pieces with sperm whales after pilot whales in the Gulf, and called it not shown. Ours is of the same size at the visit itself. Neither says that whales react.
- **For any such test:** compare after with before for *both* visitors, and score the same visits pretended one to three days off. A plain mirror and a second visitor were not enough here.

**Next test.** Two or more recorders a few kilometres apart, or tags on beaked whales while pilot whales are tracked. Both would show whether the whales fall silent, leave, or were never near.

## Sources

Clicks: Rebecca E. Cohen, Kaitlin E. Frasier, Simone Baumann-Pickering and John A. Hildebrand 2023, [Zenodo 10017459](https://zenodo.org/records/10017459) (copy of [Dryad D1WS32](https://doi.org/10.6076/D1WS32)), CC0. Methods: [Cohen and others 2022](https://doi.org/10.1371/journal.pone.0264988). Their [study of 2023](https://doi.org/10.3354/meps14396) describes how these kinds part by place, season and hour. Checksums: [inputs.sha256](../../experiments/quiet-for-pilot-whales/inputs.sha256).

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd experiments/quiet-for-pilot-whales; T=folder_with_the_csv_files
python3 -I quiet.py $T score      # one minute or two
python3 -I after.py $T            # checks chosen after the score
python3 -I check.py $T            # second count
```
