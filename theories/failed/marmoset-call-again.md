# T-2843 · Our "same call again" rule sees nothing in marmosets either, and they do answer each other

**We ran the rule of [T-2637](same-call-again.md) on small monkeys that call in turns. It said *no* there too.** In ten caged pairs of marmosets, silence instead of an answer changed how often a caller gave the same kind of call again by **−1.6 points** (95% interval −4.0 to +0.8). A true gap of 10 points would have been found there in 95% of trials.

**So the *no* for sperm whales does not tell us whether they wait for an answer.** An animal that does take turns gives the same picture. By the plan this is the outcome "the rule sees nothing in an animal that takes turns". Our own prediction, at least 5 points more repeats after silence, failed.

**One reason is that "answered" mostly means coincidence.** The rule calls a pair answered when anybody calls between two calls of one animal. In the cage that is so in 4,168 pairs, and still in 3,809 when the mate's calls are moved to other times. In the wild it is 218 against 194, and in the whale table 615 against 642. A reaction to real answers alone would be thinned out. *(Found after the score.)*

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2843](https://github.com/DenisSergeevitch/whales2human/pull/2843) · 25 December 2026 · check of our own test · [plan, public before the score](https://github.com/NikitaZhidkov/whales2human/blob/3071adec07fa9c2a48572ae394e680841cd41e91/experiments/marmoset-call-again/plan.md)

## Why ask

T-2637 asked: after a call that nobody answered, does a sperm whale give the same type again more often, or less often? It found 81% against 80%. Such a *no* weighs something only if the rule can say *yes* where animals do wait for each other. Marmosets answer each other's calls within seconds.

The paper behind our wild table reports that marmosets without a reply gave the same call again in 96 of 140 cases and another one in 44 ([Abreu and others 2026](https://doi.org/10.1038/s41598-026-60403-2)). It does not say how often they do so after a reply. We found no published comparison, after a short search.

## Result

A *pair* is two calls in a row of one animal, at most 30 s apart. It is *answered* if another animal starts a call in between.

| | Wild, one animal followed | **Cage, both callers known** | Sperm whales, T-2637 |
| --- | ---: | ---: | ---: |
| Pairs | 596 on 33 dates | 15,471 from 10 pairs of animals | 1,183 on 14 dates |
| Same kind again, unanswered | 230 of 378 (61%) | 5,936 of 11,303 (53%) | 459 of 568 (81%) |
| Same kind again, answered | 131 of 218 (60%) | 2,676 of 4,168 (64%) | 492 of 615 (80%) |
| **Difference, other things evened out** | **−1.8** (−9.0 to +5.4) | **−1.6** (−4.0 to +0.8) | +0.9 (−6.6 to +8.4) |
| p against the others' calls moved in time | .47 | .48 | .40 |
| The same, one call earlier / one call later | +3.8 / +7.8 | −1.1 / +1.1 | +0.3 / −1.6 |
| Planned verdict | *no* | ***no*, inside 5 points** | *no* |

**The cage carries this result.** The wild table was too small from the start: it finds a true gap of 10 points in only a fifth of trials. Its *no* speaks against 10 points and leaves smaller gaps open.

**Do these animals answer at all?** Yes *(checked after the score)*. Within 1 s after a caged marmoset's call the mate called 1,741 times, against 1,030 with the mate's calls moved in time. In the wild it is 158 against 58.

**Where do 53% and 64% come from?** From the length of the silence, not from the answer. Calls that follow within 1.5 s are often of another kind (36% the same), and hardly anybody can answer in so short a time. Next to pairs with equally long silence the gap is −1.3. With the mate's calls moved in time the same plain gap appears: −5.9 instead of −6.4.

## What stays open

| Question | What we have |
| --- | --- |
| **Only quick answers**, within 1 s, count | Cage: −1.6 (−6.5 to +3.3), 1,468 such pairs, 865 by chance. So two in five are real. If callers reacted to those alone, a gap of about 16 points for them would still fit |
| **The wild phee**, the long call for animals far apart, the clearest case of waiting | +6.6 (−5.5 to +18.6), 285 pairs. Open. In the cage most calls are trills, and trills there often get no answer |
| **The wild twitter** | The same again in 8 of 61 after silence and in 21 of 46 after an answer, −31 points (−54 to −9), p = .03. One of ten such parts of the two tables, so a lead at most |
| **Does the kind of the answer matter?** | Cage: no more than chance gives. Wild: after an answer of the same kind +9.9 (−1.0 to +20.8), p = .06. Open |

These four rows were chosen after the score.

## Checks

**Planned**

- *Unknown voices.* In the wild most answers (185 of 218) come from animals the observer could not name. We count them as another animal, because the caller sat 2 m from the observer and was known. Without them only 33 answered pairs are left: −7.1 points (−28.2 to +14.0), "not told from shared phases".
- *One animal or group.* Without the animal with the most pairs −2.6, without its group −4.7, both undecided. Every named animal and not only the followed one: −1.6, *no*.
- *The three settings in the cage:* +0.2, −2.5 and −3.0, each *no*. Counting calls from other cages as answers: +1.3 (−1.2 to +3.9), p = .03, "not told from shared phases".
- *Thinned to the size of T-2637.* Random parts of the cage with 1,183 pairs say *no* in 70% of 200 draws, *undecided* in 23%, *yes* in 4% (in a separate run of this step 74, 22 and 2%). Fourteen wild dates say *undecided* in 93%. There was no difference to lose, so this does not show how small a table would still see one.

**After the score**

- A second program without shared code, reading the files on its own, counts the same pairs and repeats. Like with like: −1.3 points in the cage, p = .14.
- With a gap of 10 points planted into the real caged calls the planned rule finds it in all of 40 trials, in both directions. In the wild it misses +10 points every time and finds −10 in 39 of 40.
- Leaving out any one of the ten caged pairs gives −2.2 to −0.8.

**False yes, measured before the score.** Made-up marmosets without any link gave a *yes* in up to 10% of wild trials and up to 13% of caged ones, both in the strongest mood we tried, usually far less. The plain rule of T-2637, without the bar of 5 points that we added for the cage, would have said *yes* there in up to 59%: a caller who changes more in company looks like one who minds the silence. T-2637 named this weakness too.

## What it means for the whales

- **T-2637 stands as counted, but says less than it seems to.** Its *no* is about any other whale's coda in between. It cannot be read as "sperm whales do not care about an answer".
- **It is no evidence that whales do wait.** The rule is silent on this, in both directions.
- Other pages that ask whether an answer changes the next call should first count how many "answers" chance alone would give.

## Limits

- Marmosets are not whales. A rule that sees nothing in marmosets could still work elsewhere.
- Only the kind of call is compared. A marmoset may call again louder, longer or sooner. We did not test that.
- We know that these animals answer. That they *wait* for an answer is taken from other work ([Miller and Wang 2006](https://doi.org/10.1007/s00359-005-0043-z), read as an extract).
- The wild recordings were kept because marmosets could be heard well in them. The caged recordings were joined end to end by their authors, at places not marked. Ten pairs of animals are few.
- **The program stopped in its last step**, the thinning, after all verdicts were printed: a small part of the table can come from one pair of animals only. We mended that line, ran this step alone and then the whole score once more. The first 154 lines, with every verdict, came out the same.
- A third table named for this test, [one captive family](https://zenodo.org/records/24306069), was too small (519 calls). The caged table took its place before any score.

**Next decisive test.** Calls played back or withheld by an experimenter, so that answers are real and not coincidence. For whales: the same rule with only those answers that come more often than chance.

## Data and replay

Abreu, Schiel, Souto and Pika 2026, [figshare 30061930](https://doi.org/10.6084/m9.figshare.30061930), CC BY 4.0. Landman and others 2020, [OSF PSWQD](https://doi.org/10.17605/OSF.IO/PSWQD), MIT. Whales: [S19A](../../SOURCES.md#s19a-retagged-deployment). SHA-256 in the plan. No source rows are in this repository.

`DATA` holds `marmoset-hallmarks-2026/Data_Hallmarks.xlsx` and `marmoset-pairs-osf-pswqd/annotations.zip`. `TABLE` is the table of T-2637. Python 3.11+, NumPy, and SciPy for `check.py`.

```sh
python3 -I experiments/marmoset-call-again/marmosets.py --test
python3 -I experiments/marmoset-call-again/marmosets.py DATA --census
python3 -I experiments/marmoset-call-again/marmosets.py DATA --trials wild 400
python3 -I experiments/marmoset-call-again/marmosets.py DATA --trials cage 100
python3 -I experiments/marmoset-call-again/marmosets.py DATA --score
python3 -I experiments/marmoset-call-again/marmosets.py DATA --thin
python3 -I experiments/marmoset-call-again/check.py DATA
python3 -I experiments/marmoset-call-again/posthoc.py DATA
python3 -I experiments/marmoset-call-again/posthoc2.py DATA
python3 -I experiments/marmoset-call-again/quick.py DATA
python3 -I experiments/marmoset-call-again/whales.py TABLE
```

Outputs lie beside the programs: [score](../../experiments/marmoset-call-again/score-output.txt), [thinned](../../experiments/marmoset-call-again/thin-output.txt), [second count](../../experiments/marmoset-call-again/check-output.txt), [checks](../../experiments/marmoset-call-again/posthoc-output.txt), [silence and answers](../../experiments/marmoset-call-again/posthoc2-output.txt), [quick answers](../../experiments/marmoset-call-again/quick-output.txt), [whales](../../experiments/marmoset-call-again/whales-output.txt), [trials](../../experiments/marmoset-call-again/trials-output.txt).
