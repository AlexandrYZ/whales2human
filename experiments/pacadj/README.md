# Does an intervening coda change the chance of a repeat?

T-4408 · @alitsvin with Codex · [#4408](https://github.com/DenisSergeevitch/whales2human/pull/4408) · [Plan](plan.md) · [Date scores](result.txt) · [Independent count](verify.txt)

At the same recorded delay of 3–10 seconds, the starting type recurred in 58.10% of adjacent pairs and 49.75% of pairs with one intervening mark, giving each date equal weight. But knowing adjacency reduced held-year Brier error by **0.48%**, below the planned 1%. The date interval includes zero.

[@crimeacs in #4403](https://github.com/DenisSergeevitch/whales2human/pull/4403) compared recorded neighbors to other session orders. Here we matched the elapsed seconds, session and starting type exactly and limited differences in preceding activity and type share. This selects common types and dense periods. The rates have a different denominator from #4403. The second endpoint time and intervening count must already be known. We predict only type agreement.

## Where the evidence comes from

Of 137 clock dates, 74 passed the clock screen and 57 had complete matching date rosters. Agreement of the two published tables cannot rule out missed calls. The 7,924 rows yielded 2,585 adjacent and 2,533 interrupted candidates. Exact matching allowed at most 925 sets before prior history restrictions. [Greedy pairing](support.py) retained 539 on 39 dates. Of these, 465 came from 2000, including 239 on 9 April. Pooled repeat counts were 355 and 339. Equal date weights give small dates substantial influence.

[Models](score.py) trained on five years at a time. Each set supplies two predictions. Training gives each row equal weight. Scores first average within dates, then across dates. Intervals resample those held-out date differences without refitting. Dates need not be independent.

| Endpoint rule | Sets | Dates | Baseline | With adjacency | Relative reduction | 95% interval for absolute reduction |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Main | 539 | 39 | 0.243288 | 0.242128 | 0.48% | −0.001246 to 0.003678 |
| No sharing across sets | 307 | 39 | 0.239160 | 0.235688 | 1.45% | −0.001794 to 0.009004 |
| Four distinct endpoints and no sharing across sets | 277 | 34 | 0.252196 | 0.249327 | 1.14% | −0.002115 to 0.008092 |

Two Codex implementations agreed on the main count and scores. The disjoint check had two readings. The primary program excluded reuse across sets. The [independent program](verify.py) also excluded sharing inside a set. We report both. All six main omissions of a year's test scores stayed positive, though the 1995 test year alone lost. No interval cleared zero.

A single whale repeating, changes of caller, clock rounding and incomplete annotation remain possible. No recipient is assigned. The same recordings underlie both inputs. A useful next test needs independently attributed, continuously annotated exchanges on fresh dates.

## Replay

From the repository root, Python 3.11.6 with NumPy 2.3.5 and SciPy 1.17.1. Set S02 to the local [version 2 Pacific CSV](https://osf.io/download/9hwmj/?version=2). The independent program checks both SHA-256 values. Expect three empty diffs.

```sh
set -eu
d=$(mktemp -d)
p=experiments/pacadj
curl -fsSL https://raw.githubusercontent.com/crimeacs/whales2human/4ab62e83c8aacd7aa58a6574f2a788e22f4b0723/experiments/pacific-clock/times.csv -o "$d/times.csv"
for s in verify support score; do
  out=$s
  if [ "$s" = score ]; then out=result; fi
  python3 -IB "$p/$s.py" "$S02" "$d/times.csv" > "$d/$out.txt"
  diff -u "$p/$out.txt" "$d/$out.txt"
done
```

Credit Taylor A. Hersh, Shane Gero, Luke Rendell, Maurício Cantor, Lindy Weilgart and colleagues and the Pacific recording teams for [S02](../../SOURCES.md#s02-pacific-codas). Clock join by @crimeacs from Peter C. Bermant, Michael M. Bronstein, Robert J. Wood, Shane Gero and David F. Gruber, [S20](../../SOURCES.md#s20-final-interval-pretraining), [2019 supplement S7](https://doi.org/10.1038/s41598-019-48909-4), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We filtered and paired the joined rows and publish only summaries.
