# Recorded output: S62R end-click level margin

Printed output of the four commands in the [result](s62r-end-level-results.md), run 2026-12-23 on the hash-checked S62R inputs. The per-group table, the list of 36 crowded rows and the 57 rows at or below the floor are given in full by the scorer and are abbreviated here.

## Frozen scorer (`s62r_end_level.py`)

```
kept rows 1099, dropped duplicates 85, bad order 0; max clicks per kept row 10
EXCLUSIONS
  n<4: 2
  crowded end: 36  (listed by the script)
  abstain (no floor): 6 CETI23-131:0 CETI23-131:1 CETI23-131:2 CETI23-131:4 CETI23-131:5 CETI23-131:6
eligible rows 1061; by n: {4: 147, 5: 657, 6: 105, 7: 148, 9: 3, 10: 1}
PRIMARY (floor = 5th percentile of interior levels per file)
  all: rows 1055 (files 32, groups 16, drops 2382) E_end 0.0759  E_start 0.0630  trend 0.0777  below 0.0540  median M_end 9.2 dB  M_start 9.9 dB  M_end-M_start -0.5 dB
  bootstrap over 17 encounter groups: E_end 95% [0.0706, 0.0908]; E_end-E_start +0.0129 95% [-0.0045, +0.0233]
  leave-one-group-out E_end: 0.0740 (without CETI23-181..184) to 0.0806 (without CETI23-221..225)
VERDICT: FAINT TAIL RULED OUT on S62R
DESCRIPTIVE
  slowed ending: rows 64 (files 22, groups 12, drops 209) E_end 0.1035  E_start 0.0875  trend 0.1094  below 0.0625  median M_end 7.4 dB  M_start 7.6 dB
  other ending: rows 991 (files 32, groups 16, drops 2173) E_end 0.0740  E_start 0.0614  trend 0.0757  below 0.0535  median M_end 9.5 dB  M_start 10.1 dB
  n=4: rows 146 E_end 0.1024  E_start 0.1116  trend 0.0890
  n=5: rows 652 E_end 0.0603  E_start 0.0417  trend 0.0567
  n=6: rows 105 E_end 0.1219  E_start 0.1306  trend 0.1714
  n=7: rows 148 E_end 0.0772  E_start 0.0572  trend 0.0878
  n=9: rows 3 E_end 0.0000; n=10: rows 1 E_end 1.0000
SENSITIVITIES (do not change the verdict)
  S1 floor 1st percentile: E_end 0.0327  E_start 0.0235  trend 0.0370
  S1 floor minimum: E_end 0.0157  E_start 0.0102  trend 0.0190
  S2 local floor N_loc + 6 dB: E_end 0.0000  E_start 0.0000  trend 0.0000  median M_end 40.7 dB
  S3 no overlapping rows: rows 696 E_end 0.0847  E_start 0.0672  trend 0.0862
  S4 without largest group CETI23-221..225: rows 583 E_end 0.0806  E_start 0.0708  trend 0.0806
  S5 n >= 5: rows 909 E_end 0.0711  E_start 0.0542  trend 0.0759
INSTRUMENT: floor minus median local noise after the last click, per file: 29.4 (CETI23-104) to 46.2 dB (CETI23-116)
```

## Separate recount (`s62r_end_level_check.py`)

```
kept 1099 of 1184 rows
short 2, unmeasurable 0, crowded 36, eligible 1061
scored 1055, groups 16
E_end 0.0759 E_start 0.0630 trend 0.0777
bootstrap (4000 draws, numpy seed 7): E_end [0.0707, 0.0906], E_end-E_start [-0.0044, +0.0235]
leave-one-group-out max E_end 0.0806
VERDICT (recount): FAINT TAIL RULED OUT on S62R
SENSITIVITIES AND SPLITS (recount, post hoc after review)
  S1 floor 1st percentile: rows 1055 E_end 0.0327 E_start 0.0235 trend 0.0370
  S1 floor minimum: rows 1055 E_end 0.0157 E_start 0.0102 trend 0.0190
  S3 no overlapping rows: rows 696 E_end 0.0847 E_start 0.0672 trend 0.0862
  S4 without largest group (472 rows): rows 583 E_end 0.0806 E_start 0.0708 trend 0.0806
  S5 n >= 5: rows 909 E_end 0.0711 E_start 0.0542 trend 0.0759
  slowed ending: rows 64 E_end 0.1035 E_start 0.0875 trend 0.1094
  other ending: rows 991 E_end 0.0740 E_start 0.0614 trend 0.0757
  baseline: last click removed (n >= 5): rows 909 E_end 0.0775 E_start 0.0553 trend 0.0803
```

## Post hoc (`s62r_end_level_posthoc.py`, written after the verdict)

```
REAL
  as marked: rows 1055 E_end 0.0759  E_start 0.0630  trend 0.0777
  baseline: last click removed (n >= 5): rows 909 E_end 0.0775  E_start 0.0553  trend 0.0803
PLANTED FAINT TAIL (signed interior steps: n 2382, mean -0.097 dB)
  20 seeds: crossed 358 to 389 of 1055; E_end 0.1227 to 0.1393; trend 0.1555 to 0.1848; median M_end 7.0 to 7.8 dB
PLANTED AT A FIXED SHARE (point criteria only, 10 seeds each)
  share 0.05: mean E_end 0.0862  mean trend 0.0936  still 'ruled out' on point criteria in 10/10
  share 0.10: mean E_end 0.0942  mean trend 0.1039  still 'ruled out' on point criteria in 3/10
  share 0.15: mean E_end 0.1030  mean trend 0.1162  still 'ruled out' on point criteria in 0/10
  share 0.20: mean E_end 0.1107  mean trend 0.1286  still 'ruled out' on point criteria in 0/10
  share 0.30: mean E_end 0.1274  mean trend 0.1552  still 'ruled out' on point criteria in 0/10
  share 0.50: mean E_end 0.1627  mean trend 0.2166  still 'ruled out' on point criteria in 0/10
  share 1.00: mean E_end 0.2466  mean trend 0.3503  still 'ruled out' on point criteria in 0/10
```

## Post hoc after review (`s62r_end_level_review.py`)

```
R1 bootstrap over groups with scored rows
  groups 16, draws 10000: E_end 95% [0.0706, 0.0906]
R2 slowed endings
  slowed rows 64, groups 12: E_end 0.1035, trend 0.1094
  slowed E_end 95% [0.0388, 0.1650] (10000 draws)
  slowed trend 95% [0.0000, 0.1538] (10000 draws)
  slowed - other E_end +0.0296, 95% [-0.0487, +0.0891] (10000 draws)
R3 planted faint tails scored by the full frozen rule (1,000 bootstrap draws, 3 seeds)
  share 0.05: still 'ruled out' 3/3  (pass E 0.085 tr 0.096 hi 0.101 logo 0.090; pass E 0.084 tr 0.089 hi 0.095 logo 0.086; pass E 0.084 tr 0.092 hi 0.102 logo 0.091)
  share 0.10: still 'ruled out' 1/3  (fail E 0.093 tr 0.109 hi 0.109 logo 0.096; pass E 0.091 tr 0.099 hi 0.102 logo 0.094; fail E 0.097 tr 0.106 hi 0.112 logo 0.098)
  share 0.15: still 'ruled out' 0/3  (fail E 0.099 tr 0.107 hi 0.116 logo 0.105; fail E 0.104 tr 0.124 hi 0.115 logo 0.107; fail E 0.102 tr 0.115 hi 0.114 logo 0.105)
  share 0.20: still 'ruled out' 0/3  (fail E 0.111 tr 0.121 hi 0.125 logo 0.115; fail E 0.110 tr 0.126 hi 0.123 logo 0.112; fail E 0.109 tr 0.120 hi 0.123 logo 0.113)
```
