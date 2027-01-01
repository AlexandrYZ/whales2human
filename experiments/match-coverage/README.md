# T-5436 · Missing returns and a fixed timing score

[Plan](plan.md) · [Result](../../theories/failed/match-coverage.md) ·
[All output](result.txt) · [Independent check](check.txt) ·
[#5436](https://github.com/DenisSergeevitch/whales2human/pull/5436)

Use Python 3.11 or later, standard library only (tested with 3.14.0).
From the repository root, save the original researchers'
[S01 dialogue CSV](../../SOURCES.md#s01-dominica-dialogues) outside
the checkout. The program checks its SHA-256 before reading.

```sh
curl -fLsS https://raw.githubusercontent.com/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv -o ../sperm-whale-dialogues.csv
python -I experiments/match-coverage/analyze.py ../sperm-whale-dialogues.csv
python -I experiments/match-coverage/check.py ../sperm-whale-dialogues.csv
```

There are no manual assignments. Expect 1,256 issued decisions, 598
scores sharing 397 targets, and 658 unresolved. The program reproduces
history MSE 0.53126503 versus 0.53285994 with match. It tests 593
admissible one-start insertions, three of which change the gain's sign.
Minimum and maximum gains are -0.0098458482 and +0.0013890586.
`SIGN NOT ROBUST` refers only to that fixed score under synthetic
outcome changes. The failed biological prediction is not rescued.

`check.py` reconstructs decisions with decimal-to-nanosecond source
times using T-380's separate implementation, fits by Cholesky instead
of the scorer's elimination, and merges full start lists independently.
It then compares every forecast and the bounds/extrema. Expect
`CHECK OK`, with maximum prediction difference below 1e-7. This checks
calculation on identical recordings, not independent biological evidence.

`result.txt` includes the unchanged decision fingerprint, a prediction
fingerprint rounded to seven decimal places, all dated losses and
outer bounds, all three positive synthetic cases and both extremes.
Row locators count the CSV header as line 1. Times ending `_ns` are
nanoseconds on the named REC clock. `match` means A and P have equal
shape, not a source identity. `base` and `full` are mean squared natural
log-second errors. `gain` is base minus full; positive favors adding
match. Date deletions and the first-forecast-per-target subset keep
the original full-sample out-of-date fits fixed. They are not refits.
All inserted calls are hypothetical three-click calls (20 ms gaps),
disjoint from recorded same-role spans. No audio was inspected.
