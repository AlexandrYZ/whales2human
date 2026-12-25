# T-2781 · When one dolphin rubs another, the other rubs back

**Not shown.** In film of wild spotted dolphins, the dolphin that had just been touched gave the pair's next touch in **36 of 97** cases. The two dolphins' own habits alone would give 37.5. The planned verdict is **undecided**.

**A strong habit of touching back does not fit.** If the touched dolphin answered within a minute in one case out of five or more, we would nearly always have seen a larger number. Two things stay open: weaker answering, and quick answers within ten seconds (even three in ten could hide there).

The table names giver, receiver and next act, which I know of in no open sperm whale table of touch. It says nothing about sperm whales themselves.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2781](https://github.com/DenisSergeevitch/whales2human/pull/2781) · 25 December 2026 · [plan, public before the score](../../experiments/rub-back/plan.md) · [output](../../experiments/rub-back/output.txt) · [checks after the score](../../experiments/rub-back/after.txt) · [replay](../../experiments/README.md#t-2781-rub-back)

## The data

[Danaher-Garcia, Melillo-Sweeting and Dudzinski](https://doi.org/10.5061/dryad.612jm644s) of the Dolphin Communication Project filmed Atlantic spotted dolphins off Bimini, The Bahamas, and wrote down every contact between two dolphins. The *giver* is the dolphin whose movement caused the contact. Their [paper](https://doi.org/10.1098/rsos.211963) asks who touches whom, not in which order.

Of 1,035 touches, 321 have both dolphins named and the giver known, all from 2014 to 2016. They form 58 unbroken runs of one pair, on 17 dates. Most are short static touches, not rubs.

## How it was compared

One dolphin may simply be the one that touches, because of age, sex or rank. So for each run we kept its touches and mixed their order. If A gave three touches and B one, how often does the giver change by chance? An answer would give more changes than that.

| Time since the last touch | Next touch is the other's | Expected | p (more than chance) |
| --- | ---: | ---: | ---: |
| **Up to 60 s, planned** | **36 of 97** | **37.5** | **.77** |
| Up to 10 s | 24 of 50 | 22.3 | .29 |
| 10 to 60 s | 12 of 47 | 15.2 | .95 |
| Over 60 s | 11 of 23 | 12.0 | .82 |

Four dates have more changes than expected, eight fewer, five just as many. Without the date that adds most for or most against, the picture is the same.

"The same dolphin goes on for a while" is not shown either (p .35). The test is weak for that: it finds a strong habit of going on in only 36% of made-up worlds.

## What is excluded

Made-up dolphins on the real times. In each world the touched dolphin answers in a fixed share of cases, otherwise habit decides. The table gives the share of 1,000 worlds with a result as low as ours. Under .05 we call it excluded.

| Touched dolphin answers in | 10% | 20% | 30% | 50% |
| --- | ---: | ---: | ---: | ---: |
| Within 60 s, habits of every kind (planned) | .084 | **.020** | **.002** | **.000** |
| Same, three other kinds of habit (after the score) | .051 to .108 | **.008 to .027** | **.000 to .007** | **.000** |
| Answers only within 10 s (after the score) | .576 | .309 | .166 | **.011** |

This holds if habit and answering are all there is. If some dolphins answer while others go on, the two can cancel.

Beside our other animals, with the same caution as there: penguin groups that came to a call had already answered it 1.9 times as often as expected ([#2765](https://github.com/DenisSergeevitch/whales2human/pull/2765)). Here the ratio is 0.96 (0.85 to 1.09 when dates are drawn again). The two ratios count different things.

## A trap in the newer file

The authors' later deposit ([July 2022](https://doi.org/10.5061/dryad.xwdbrv1g4)) has 394 touches. It holds almost exactly one touch for each clip, giver and receiver. The file does not say how they were picked. The first author's [dissertation](https://doi.org/10.62791/19819) keeps only first contacts, so that touches do not depend on each other, and something like it was probably done here. For the question who touches whom that is sound.

For ours it would be fatal. In that file the next touch is the other's in **28 of 29** pairs, a perfect-looking exchange made by the selection alone. The full file of [February 2022](https://doi.org/10.5061/dryad.612jm644s) is the one to use for order.

## Other readings, after the score

None shows more changes than chance.

| Reading | Next touch is the other's | Expected |
| --- | ---: | ---: |
| Touches up to 15 s apart | 28 of 61 | 25.2 |
| Up to 30 s | 31 of 77 | 31.3 |
| Up to 120 s | 38 of 106 | 40.5 |
| Touches with unknown giver do not end a run | 39 of 105 | 41.8 |
| Calves and others known only by age let in | 39 of 108 | 39.9 |
| Runs of friendly touches only (listed in the plan) | 9 of 32 | 10.3 |
| Rubs only | 3 of 8 | 2.7 |

## Limits

- **An exchange inside one long contact may be hidden.** In the [team's earlier work](https://doi.org/10.1016/j.beproc.2008.11.011) a contact episode lasts until one dolphin leaves. If two dolphins rub each other in turn without parting, the table may hold one line. Reports that dolphins switch roles within a bout ([Sakai et al. 2006](https://doi.org/10.1111/j.1748-7692.2006.00082.x)) are not contradicted. We read that paper only as an abstract.
- With so few rubs, the title question is answered for touches in general, not for rubbing.
- 22 of the 58 runs have one giver only and add nothing to the planned test.
- Touches with unknown giver are left out, and so are 2017 and 2018, when no giver was written down.
- Only sightings with dolphins of two home groups were coded, and the camera follows the action.
- A row of givers read backwards has the same number of changes, so this test could not have shown a cause even with a yes.
- The same agent wrote both programs that count the 36 of 97. Nobody else has checked it.

## What would settle it

The same film with start and end of every contact and each change of role inside it. With about three times as much film, this rule would find answers in three cases out of ten in 89% of made-up worlds, against 33% now (simulated after the score).
