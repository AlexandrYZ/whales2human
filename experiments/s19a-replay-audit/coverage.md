# What ran and what failed

[Study results and replay](README.md) · [File ledger](screen.csv) · [Attempt ledger](attempts.csv)

These historical logs describe a local execution screen. They are **not**
1,128 independent scientific tests. Stage one had 38 files (19 paired
scorers and checkers) among 1,383 added experiment Python files. Of the
rest, 144 contained a direct S19A token and 1,201 did not. Indirect reads
can be missed. Stage two combines the 144 with 984 older entries marked
“does not run here” by [#4592](https://github.com/DenisSergeevitch/whales2human/pull/4592).
Of the older entries 303 had a direct reference. Others were in the wider
candidate set. The two revisions are identified in the [plan](plan.md).

| File group | S19A opened, exit 0 | Other exit 0 | Help only | Failed or limited | Skipped |
|---|---:|---:|---:|---:|---:|
| 7432, IDs 0–143 | 58 | 2 | 10 | 52 | 22 |
| c311, IDs 144–1127 | 3 | 0 | 3 | 978 | 0 |

All 1,128 compiled. 14 helpers lacked a CLI and eight files had prior
coverage in #4576, #4604 or #4910. The remaining 1,106 had 2,100
attempt records including retries and alternative tables. Join by id.
The ledger omits local paths, command arguments, error text and data.
An opening was observed by a Python audit hook or known from a targeted
command. This can miss native reads and includes integrity checks.
The screen retains successful attempts ahead of failures. The attempts
table preserves failures even when recovered. Negative return codes can
indicate resource limits. The failure categories reflect local runs,
including missing inputs, dependencies, blocked writes, networking or
subprocesses, command arguments, timeouts and input assertions.

Among 61 successful S19A opens, full repair yielded 14 identical outputs,
21 different and 26 without paired outputs. The S01 clock yielded the
same counts. For clicks alone the counts were 29, 22 and 10. Comparison
uses captured stdout and top-level output file digests. Even one changed
hash counts. These totals cannot tell how many decisions changed.
An empty variant cell means no recorded comparison. No inference follows
from a failed command. Early runs had incomplete inputs. Later retries
used additional inputs and dependencies, temporary copies with revised
data hashes, and in selected cases rebuilt links or revised count checks.
The local environment and its sequence of retries are not recreated by
replay.sh. Only the research tables named in that script are its targets.

## Additional observations retained from the screen

These are diagnostic observations from individual programs, outside the
five-table replay. Consult each source at its listed revision before
interpreting it. Some comparisons used original auxiliary manifests and
may retain old row references. The targeted replays in the main report
take precedence over provisional attempts.

| Program or ID | Original to full repair |
|---|---|
| first-turn-time (28) | Other marks 2,353 to 2,369. Still 57 selected calls across 11 dates, 16 acts after vs 25 before. Ratio 0.65 (0.27 to 1.55). |
| magnetic-twist (51) | 456 used in both. Reversible cases 87 to 88, nominal fraction 0.505388 to 0.507935. Both sensitivity ranges span 0.5. |
| overlap-background (64) | Temporary count assertions adjusted to the new sample. Cells 20 to 21, bouts 17 to 18, T 84 to 95, C 34 to 36. Advantage false in both. Adjusted assertions do not independently verify sample sizes. |
| paired-cue-credit-pace (67) | Stable improvement criterion missed in both. |
| surface-to-search (109) | Zero linked B dives in both. |
| third-listener-depth (119) | Leaving out 31 March gives +1.668 to +1.822. Leaving out 19 March gives −22.879 to −22.724. Direction still depends on date. |
| approach_independent.py (151) | Selecting the 27 S04 sheets listed in the pinned manifest restored the run. All four outputs have the same 827 lines. |
| descent-coordination/inputs.py (315) | Original hash accepted. Changed table rejected. Integrity check only. |
| next_role_april.py (758) | On sw103a only evidence.s22Sha256 changed in the final JSON. |

The #4340 branch is reported in [#5066](https://github.com/DenisSergeevitch/whales2human/pull/5066).
No raw audio, source rows or claims about a silent listener are included.
