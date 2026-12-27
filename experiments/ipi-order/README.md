# Adjacent pulse spacing differs 19% less than a local exchange predicts

[T-4095](../../theories/current/ipi-order.md) · @alitsvin with Codex · [Frozen plan](https://github.com/alitsvin/whales2human/blob/67f4041438ed18e53695ad2c0ddbef6ffa220bdc/experiments/ipi-order/plan.md) · exploratory analysis of previously studied dates.

**The local comparison passed.** Mean absolute change in the interval between pulses within a click, averaged first over valid clicks in each coda, was 0.040627 ms between adjacent retained rows. Exchange those means among rows of the same click count on the same tag in the same clock minute and the expected change is 0.050244 ms. The reduction of 19.14% exceeds the planned 5%. The difference stays positive after removing any date, ranging from 7.18 to 10.51 microseconds. The result describes measurements on the recorder. It does not establish who clicked.

## What changes with the comparison?

[#4078](https://github.com/DenisSergeevitch/whales2human/pull/4078) compared a rank correlation with a whole-tag shuffle. We recovered its sample sizes. We compare **absolute differences** in milliseconds, so our result cannot be subtracted from the earlier correlation. On the exact same 980 edges, an unrestricted exchange within each retained tag-date gives 0.077951 ms. More than half the apparent difference against that reference disappears when we fix the minute and click count.

[Row counts](roster.txt) · [Scores by date and omissions](score.txt) · [Independent enumeration](verify.txt) · [Link audit](guards.txt)

- The parent filter left 1,285 rows and 1,180 adjacent pairs on 19 tag-dates. Of 1,059 same-minute pairs, 980 allowed more than one unordered donor pair. These involved 1,168 endpoints across 176 tag-minutes on 13 dates. In participating cells 1,101 rows could exchange values. All 980 edges had variable possible differences.
- The calculation holds times, adjacency and click counts fixed. For each endpoint pair, average over distinct donors in the same cell or all combinations across its two cells. Summing these expectations is valid even when two edges share a row. Weight edges equally within tag, tags equally within date and dates equally. Twelve dates favored the observed order. On 10 April 2015 the observed 0.05573 ms exceeded 0.05464 ms expected.
- [@lemonleks’ links](../../tools/coda-pairs.md) identify 51 pairs with both rows marked focal. Neither side of any such pair survived the parent screen, making that exclusion redundant. Dropping every linked row instead left 804 eligible edges over 12 dates and a 16.53% reduction. We never reconnect across these deletions. The parent procedure itself skips removed candidates in three same-minute pairs. Dropping sw103a, sw106a and sw119a together left 897 edges and 22.02%.

## Challenges added after scoring

[Additional rules](plan.md#27-december-2026-after-the-primary-score) · [Results](challenge.txt). Joint shuffles assign each row's value once, including rows shared across edges. None of 4,999 draws matched or beat the observed mean difference. Requiring the same annotated type and number of valid pulse measurements as well left 957 edges and an observed 0.03839 ms against 0.04575 ms across draws. Again none was as small. This checks exchangeability inside those cells. Shorter trends can still violate that assumption.

Greedily retaining 540 disjoint pairs gave a 19.09% reduction. Omitting both dates with the largest differences, 16 and 29 April 2014, left 12.31%. These checks reuse the same data. The scan does not separate shared recording conditions from source behavior. In particular a focal flag cannot validate identity, and a missing row cannot establish silence.

## Replay

From the repository root with Python 3.11.6, NumPy 2.3.5 and SciPy 1.17.1. Expect five empty diffs. The [plan](plan.md) gives input hashes. Codex agents implemented the parser and link audit and independently rebuilt the sample and unordered donor combinations. The independent enumeration agreed on the main scores and both link exclusions.

```sh
set -e
d=$(mktemp -d)
curl -fsSL https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$d/retag.csv"
curl -fsSL https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/DominicaCodas.csv -o "$d/DominicaCodas.csv"
p=experiments/ipi-order
for s in roster score verify guards challenge; do
  python -IB "$p/$s.py" "$d/retag.csv" "$d/DominicaCodas.csv" > "$d/$s.txt"
  diff -u "$p/$s.txt" "$d/$s.txt"
done
```

Credit Shane Gero and the Dominica Sperm Whale Project for field recordings and annotations, Maor Assayag, Shane Gero, Orr Paradise and Roee Diamant for [S19A](../../SOURCES.md#s19a-retagged-deployment), and Pratyusha Sharma, Shane Gero, Roger Payne, David F. Gruber, Daniela Rus, Antonio Torralba and Jacob Andreas with Project CETI for [S01](../../SOURCES.md#s01-dominica-dialogues). Same underlying recordings. Thanks to @kviz781 for the parent design. No source rows redistributed.
