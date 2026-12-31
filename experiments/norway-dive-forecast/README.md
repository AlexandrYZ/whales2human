# T-4475 · Norwegian dive forecast

[Question and results](../../theories/current/norway-entry.md) ·
[First plan](plan.md) · [Floating-point note](boundary.md) ·
[Matched-control follow-up](support-plan.md) · [Timing follow-up](availability-plan.md) · [Coverage bound](coverage-plan.md)

Use Python 3.12 with NumPy (tested with 3.12.16 and 2.3.5). Obtain only
[experiment_clean.RData v1](https://osf.io/download/6ac6e69e73f202a07cf7ce6f/?version=1)
from [S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals) and store
it outside the checkout. The plan records bytes, digest, credit and terms.
The scripts verify the archive and pinned Python helpers before reading
the primitive tables. They never run R. No manual matching.

From the repo root, after reviewing the dependencies, run the following
with the archive in the parent directory. Do not use Python's -O option.

```sh
set -eu
d=experiments/norway-dive-forecast
src=../experiment_clean.RData
tmp=$(mktemp -d)
env -i PATH="$PATH" OPENBLAS_NUM_THREADS=1 python3 -IB "$d/guards.py"
for task in score support check availability coverage
do
    want=$task
    if [ "$task" = score ]; then want=initial; fi
    env -i PATH="$PATH" OPENBLAS_NUM_THREADS=1 python3 -IB "$d/$task.py" "$src" > "$tmp/$task.txt"
    diff -u "$d/$want.txt" "$tmp/$task.txt"
done
```

The guards should print a pass line. The five comparisons should produce no
differences with the tested versions. Keep scratch output outside the checkout.

| Program | Expected check |
| --- | --- |
| [guards.py](guards.py) | Invented inputs only. UTC chains, onset and horizon boundaries, past spacing, feature timing and excluded outcomes. |
| [score.py](score.py) | [initial.txt](initial.txt). Parent counts, 27 blocks, 12/18 entry and an inconclusive decision. The alternate arithmetic is a sensitivity check. |
| [support.py](support.py) | [support.txt](support.txt). Entry adjustments drop from six in four blocks to four in three with the extra history condition. |
| [check.py](check.py) | [check.txt](check.txt). Rebuild features via [#4475](../before-dive/reference.py), compute losses with rational arithmetic and compare records within 1e-12. Covers 2,508 repeated records, excluding alternate arithmetic. |
| [availability.py](availability.py) | [availability.txt](availability.txt). Count completed codas from seconds and recount via independently selected minute records. At issue, 17/18 entry and 6/6 paired minutes have a completed row. |
| [coverage.py](coverage.py) | [coverage.txt](coverage.txt). Even granting both unmatched recorder IDs a usable pair, at most six groups qualify under the unchanged rule. |

Both implementations use the [primitive reader](../tagged-course/norway/table.py).
The reference also reads [known faults](../../tools/known-faults.csv).
If a dependency changes, inspect the change against upstream
`26537f3b42a6ae776be4d55dd05fb5488e3223e5` before rerunning.

In the output, `scored` counts target minutes, `groups` counts their
blocks and `mintrain` counts the smallest number of groups contributing
to a fitted correction. `paired` counts targets eligible for the conditional
correction. G and C are loss reductions on paired marks and matched unmarked
minutes respectively. Positive G−C favors the mark. The deployment grouping
is for reproduction only. See the [original parent](../before-dive/forecast-plan.md)
and [related PR](https://github.com/DenisSergeevitch/whales2human/pull/5141).
