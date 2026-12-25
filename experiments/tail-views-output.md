# Output of tail_views.py (2026-12-25)

Program as committed with the plan in `5ce382dd1`. Inputs: S01
`sperm-whale-dialogues.csv` SHA-256 `1856c8bf…`, S19A retagged CSV
`17b37605…` (both checked by the program). Per-row listings (`--details`)
are not reproduced; the discordant rows are named below.

## Held dates, scored once after the plan commit

```text
$ python3 -I experiments/tail_views.py --s01 "$D/S01/sperm-whale-dialogues.csv" --s19a "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" --dates held
rows on held dates: 679
recording pairs with a candidate: 15; accepted clock offsets: 3
linked call pairs: 77
date          pairs  same_n       T       H       I  T_only  H_only  copied      NF       F      Nr      Fh      Nh
2015-04-01       70      67       1       1       1       1       1      30      62       1       0       0       1
2016-05-12        7       7       0       0       0       0       0       3       0       0       0       0       0
all              77      74       1       1       1       1       1      33      62       1       0       0       1
matched-click jitter (max |dev| per pair): median 0.14 ms; pairs under 0.1 ms: 33; under 1 us (marks identical to the export precision): 0
P1 tail-count disagreements 1 vs head-count 1 of 77: (T-H)/N = +0.0000, cluster-bootstrap 95% upper +0.0000 over 8 excerpt pairs; sign test tail-only 1 vs head-only 1, one-sided p = 0.7500
P2 far ends earlier 1 vs near ends earlier 0 of 62: (F-Nr)/NF = +0.0161, cluster-bootstrap 95% upper +0.0333; one-sided sign p = 0.5000
verdict: NO VERDICT (sample below the frozen minimum)
coverage in accepted file pairs (rows; a row can sit in several pairs):
   other linked                         80
   other nothing on the other tag       67
  wearer linked                         74
  wearer nothing on the other tag       20
```

Accepted clock offsets (file pair, offset s, support, best other bin,
candidates): `sw091a002–sw091b001` 2000.2, 31, 9, 1183;
`sw091a003–sw091b002` 2000.2, 46, 11, 1331; `sw133a004–sw133b003` 7555.6, 7,
2, 24. No file pair of 2015-04-10 (100a/b) passed.

Discordant held rows (S01 line numbers, A = lexically first tag):

| Rows | Clicks A / B | What differs | Near view |
| --- | --- | --- | --- |
| 2719 / 2789 | 4 / 5 | B has one more click after the last shared click (tail) | B, so the far view ends earlier |
| 2714 / 2784 | 5 / 6 | B has one more click before the first shared click (head) | A, so the far view starts earlier |
| 2653 / 2744 | 5 / 6 | one extra interior click on B | B |

Sensitivity `--tol 0.010`: identical lines from `linked call pairs: 77`
through the verdict.

## Development dates (exploratory, chose the linking constants)

```text
$ python3 -I experiments/tail_views.py ... --dates dev
rows on dev dates: 1310
recording pairs with a candidate: 41; accepted clock offsets: 8
linked call pairs: 377
date          pairs  same_n       T       H       I  T_only  H_only  copied      NF       F      Nr      Fh      Nh
2014-04-29       94      93       1       0       0       1       0      48      38       0       1       0       0
2015-03-19       27      24       2       1       0       2       1       5      10       0       1       1       0
2015-03-31      256     248       1       2       5       1       2     110     102       0       1       0       0
all             377     365       4       3       5       4       3     163     150       0       3       1       0
matched-click jitter (max |dev| per pair): median 0.12 ms; pairs under 0.1 ms: 163; under 1 us (marks identical to the export precision): 0
P1 tail-count disagreements 4 vs head-count 3 of 377: (T-H)/N = +0.0027, cluster-bootstrap 95% upper +0.0131 over 35 excerpt pairs; sign test tail-only 4 vs head-only 3, one-sided p = 0.5000
P2 far ends earlier 0 vs near ends earlier 3 of 150: (F-Nr)/NF = -0.0200, cluster-bootstrap 95% upper -0.0057; one-sided sign p = 1.0000
verdict: PASS (faint-tail rival ruled out at the frozen bounds)
coverage in accepted file pairs (rows; a row can sit in several pairs):
   other linked                         528
   other nothing on the other tag       148
   other overlapping row, not linked    8
  wearer linked                         243
  wearer nothing on the other tag       111
```

This development line was seen while choosing the constants and is not
evidence for the held test.

## Post hoc after review: independent recount (2026-12-25)

Separately written with pandas and numpy, same plan rules, run after the
reviewer asked for it. The exact bounds and the count of rows outside
accepted file pairs are new and were not in the plan.

```text
$ python3 -I experiments/tail_views_recount.py "$D/S01/sperm-whale-dialogues.csv" "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
held rows 679
accepted file pairs [('sw091a002', 'sw091b001'), ('sw091a003', 'sw091b002'), ('sw133a004', 'sw133b003')]
{'F': 1, 'H': 1, 'Honly': 1, 'N': 77, 'NF': 62, 'NF_sw091a/sw091b': 62, 'N_2015-04-01': 70, 'N_2016-05-12': 7, 'Nr': 0, 'T': 1, 'Tonly': 1}
sign p1 0.7500  p2 0.5000
exact one-sided 95% upper: far-ends-first share 1/62 <= 0.0742; tail-differs share 1/77 <= 0.0601
verdict: NO VERDICT (sample below the frozen minimum)
held rows outside every accepted file pair: 438 by tag: {'sw091b': 60, 'sw100a': 47, 'sw100b': 173, 'sw133a': 7, 'sw133b': 151}
held wearer-credited rows outside: 59
```

The planned cluster bootstrap is degenerate with so few discordant calls.
That covers 0.000 and 0.033 above, and the development "PASS" line with an
upper bound of −0.0057. The exact bound of 0.074 exceeds the planned 0.05.
