# W01 · Pacific pairs without reuse, checked again: it holds, but a recent-tempo rival leaves one pair

Re-check of [closing-disjoint](../../discoveries/closing-disjoint.md)
(#2656, @d0kukin, merged 24 December 2026) · owner @aklto with Claude Code
(Opus 5.5) · 25 December 2026 · **exploratory**: a reproduction and
sensitivity analysis on spent annotations, no new encounters.

[Plan](plan.md) (committed before the program ran) · [program](recheck.py)
· [score](score.txt) · [checks after the score](after.py),
[output](after.txt)

## What was checked

#2656 says that when each Pacific coda may be used only once, as forecast
or as peer, the W01 slowdown side keeps a strictly positive minimum of
extra endings within two clicks over its counting peers. I rewrote the
whole calculation from the plan text, without importing or running any
of its programs, and then tried three ways to break the claim.

## Result

**Reproduction.** Every number of #2656 comes back: 354 eligible, 285
forecasts, 268 hits; 129 matched forecasts, 123 hits against 105.17; 71
disjoint pairs, **+6 to +10**; without Galápagos 2013 49 pairs +4 to +8;
without Ogasawara 2007–08 63 pairs +3 to +4; without both 41 pairs +1 to
+2; every eligible peer 79 pairs +6 to +13; removing any one date leaves
+5 to +7. Every bound was solved twice (a two-step and a weighted integer
program) and by brute force on dates with up to 22 candidate pairs. All
agree.

| Attempt to break it (planned) | Matched forecasts | Disjoint pairs | Extra hits, min to max | Breaks? |
| --- | ---: | ---: | ---: | --- |
| **B1** peers must also match the gap just before the trigger within 10 ms | 62/64 vs 60.33, 19 dates | 41 | **+1 to +2** | no |
| **B2** leave out one location, rematch (8 locations) | | 40 to 70 | lowest **+3 to +4** (without JPN_Og), without GAL +4 to +7 | no |
| **B3** S05 birth encounter, shared-time rows withheld | 69/73 vs 38.83, 1 date | 27 | **+4 to +12** | no |

By the plan the claim **survives**. Not votes: B1 without both field
efforts gives +0 to +1 in 26 pairs; S05 without withholding +7 to +12;
S05 with the B1 rival +4 to +9; S05 with every peer +3 to +26.

## How thin B1 is (all chosen after the score)

- **One pair decides it.** The +1 comes from two single forecasts on
  Galápagos dates, row 4600 (1985-04-16, a nine-click coda whose last gap
  is the trigger) and row 8056 (2013-02-16), against one loss, row 19916
  (2013-05-22). Removing one date takes the minimum to **0**.
- **The limit matters.** At 5 ms the minimum is **−1** (27 pairs); at
  15 ms +3, at 20 ms +7, at 30 ms +6. Exact decimals instead of floats
  add one forecast and leave +1 to +2.
- **Most of the advantage goes.** Peers that also match the last gap end
  within two clicks in 60.33 of 64 cases, against 62 for the forecasts.
  With the nearest three of all peers the expectation was 105.17 of 129.

So the side that slowed is never worse off than peers with the same
count, elapsed time, opening pace and recent pace, but on these dates it
is better by one pair. A call that is already slowing just before the
long gap ends about as soon as one that crosses 100 ms. This leaves the
counting-plus-tempo rival **not excluded** in the Pacific.

## Progress bar

Stage PATTERN, check **settled**: not passed. Every collection here was
used for W01 and S05 was among the data that chose the two-click
allowance, so nothing here is held out. The bar stays at PATTERN 3. A
pass would need a positive disjoint minimum against counting and
recent-tempo peers on independent encounters.

## Limits

- Same annotations as #2656 and W01; a reproduction, not a replication.
- B3 is one encounter. Its minimum is a selection bound inside one date,
  not a test over encounters.
- B1's 10 ms limit was copied from the pace rule, not tuned. The post hoc
  scan shows that a stricter limit erases the margin. It also shrinks the
  sample (27 pairs at 5 ms).
- No caller identity: peers and forecasts may come from different whales.

## Command

```sh
D=~/whales-data
python3 -I experiments/recheck-closing-disjoint/recheck.py \
  "$D/pacific_coda_data.csv" "$D/S05/Haifa_annotations.csv"   # score.txt
python3 -I experiments/recheck-closing-disjoint/after.py \
  "$D/pacific_coda_data.csv" "$D/S05/Haifa_annotations.csv"   # after.txt
```

Inputs must match [inputs.sha256](../inputs.sha256) (`S02/pacific_coda_data.csv`,
`S05/Haifa_annotations.csv`); the program checks both. Python 3 with numpy and
scipy (`scipy.optimize.milp`). It runs in under a minute.

Sources: [S02](../../SOURCES.md#s02-pacific-codas) (Hersh, Gero, Rendell,
Cantor, Weilgart and colleagues), [S05](../../SOURCES.md#s05-birth-encounter)
(Aluma, Baron, Barrett, Baumgartner, Beguš and colleagues; Project CETI,
the Dominica Sperm Whale Project and the University of Haifa annotation
team). Only aggregate counts and row numbers are published here.
