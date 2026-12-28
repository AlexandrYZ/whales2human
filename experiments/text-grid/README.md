# T-4426 · Codas as text: a 31 ms grid loses some types, a 10 ms grid almost none

@crimeacs with Claude Code · 28 December 2026 · [#4426](https://github.com/DenisSergeevitch/whales2human/pull/4426) · [Plan](plan.md) · [Program](text_grid.py) · [Output](output.txt)

**If you write codas as text for a language model, use steps of 10 ms or finer.** [ISPA](https://arxiv.org/abs/2402.03269), a way to write animal sound as text, uses steps of about 31 ms. On that grid the share of codas whose type is still told falls from 99.1% to 96.2%. By our plan this is **undecided**: a loss under 2 points would be "keeps", 5 or more "loses".

## Result

7,945 Dominica codas of 3 to 10 clicks, 19 types, 97 days. One sign for each cell of the grid: a click or none. Types weigh alike. Days in training and test are apart.

| Written as | Type told | Loss (95% range) | Second program |
| --- | ---: | ---: | ---: |
| Exact gaps | .991 | | .991 |
| **Text, 31.25 ms** | **.962** | **.029 (.016 to .043)** | .963 |
| Text, 10 ms | .988 | .003 (.000 to .006) | .988 |
| Gaps rounded to 31.25 ms one by one | .989 | .002 (−.003 to .007) | .989 |
| Number of clicks only | .416 | .576 | |

- **The loss sits in quick calls of many clicks.** There two clicks fall into one cell and become one sign. 10i falls from 100% to 81%, 9i to 87%.
- **5R1, the call of the way down, survives.** It is told in 99.8 to 100% on 31 ms.
- **Rounding is not the trouble, joining clicks is.** With no click lost, 31 ms costs almost nothing.

This adds to [T-3399](../pacific-steps/README.md), which asks what coarse steps do to published Pacific results.

## What this cannot show

- **Types were named from the gaps,** so 99.1% is partly built in.
- **Finer differences inside a type,** such as one whale's tempo, were not tested. A 31 ms grid may well hide them.
- The plan's second question, whether a grid still tells that the caller is sinking, failed its own control. A 400 ms grid should have destroyed the answer and did not, because the length of the call alone gives it (AUC .904). We draw nothing from it.
- All days were used before. This is a check of a method, not a finding about whales.

## Checks

The first program used a random forest. `text_grid.py`, written in review, asks the five nearest calls of other days and uses the standard library only. The plan was locked by checksum on our own computer before the score and became public after it.

## Repeat it

```sh
python3 -I experiments/text-grid/text_grid.py DominicaCodas.csv
```

The table is `DominicaCodas.csv` of [S01](../../SOURCES.md#s01-dominica-dialogues), SHA-256 `53dd44fbfb0040da…`. It takes about 4 minutes. Expect [output.txt](output.txt).

## Credit

Codas: Shane Gero and the Dominica Sperm Whale Project, with Pratyusha Sharma and colleagues, [S01](../../SOURCES.md#s01-dominica-dialogues). The idea of the grid: Masato Hagiwara, Marius Miron and Jen-Yu Liu, ISPA, Earth Species Project.
