# T-5118 · Competing clicks and false complete readings

[Question and decision rule](plan.md) · [Plan as committed](https://github.com/eugeneasib/whales2human/blob/b7f63c3f182665f9aee0727fe05909b981b74a10/experiments/rhythm-delay/plan.md) · [Discussion](https://github.com/DenisSergeevitch/whales2human/pull/5118)

@eugeneasib with OpenAI Codex, 30 December 2026. A synthetic extension of [S4955M](../../SOURCES.md#s4955m) and [T-4955](../../theories/current/rhythm-read.md) by the same author under the [project MIT license](../../LICENSE). No external datasets or manual labels. The generator and fixed calibration are shared with prior work. D2 adds free span estimation and conditional uniqueness.

## Reproduce

Use Python 3.12.14 with NumPy 2.3.5 and SciPy 1.16.3. The tested platform was Windows x64. Keep assertions enabled. Use a clean working copy for regenerated outputs. From the repository root run

```sh
cd experiments/rhythm-delay
python -B study.py dev
python -B score.py dev
python -B recount.py dev.npz > dev-independent.txt
python -B verify.py dev
python -B study.py test
python -B score.py test
python -B recount.py test.npz > test-independent.txt
python -B verify.py test
```

Use UTF-8 for output redirection. The reader sets single-threaded numerical kernels and uses up to five joined worker processes. Local NPZ files hold synthetic decisions and reference times. Keep them out of the repository. Development writes a digest list of the signal code and plan, checked before and after the main run. No parameters are fitted. The same six streams serve every cell of a background. Test keys are disjoint from development and the earlier exploratory pilot.

## Checks and outputs

- [Study](study.py) compares extrema against exhaustive enumeration on six artificial endpoint arrays, including ties and the limits of the search. It compares all 257 projection graphs. On development, each removal is reconstructed and one shuffled batch of 30 per background is also read one window at a time.
- [Scenes](scenes.py) checks that the translated competitor changes only its timing. [Reader](estimate.py) enumerates distinct assignments. [Second implementation](cross_reader.py) uses a sparse graph, a different endpoint maximum and peak counts on disjoint windows. Both process the same shuffled signals. Expect zero differences across 12,960 development and 540,000 test windows. A mismatch stops the run.
- [Scoring](score.py) reports the lag contrast, paired percentile interval, influence of single backgrounds and full pilot diagnostics. [Scalar recount](recount.py) reconstructs the deletion table. [Verification](verify.py) independently regenerates the target clocks, checks 360 rows of 21 fields each, and recomputes the primary four decisions per background and interval using integer resampling weights. There is no independent biological sample.
- `test-omissions.txt` uses one row per duration, lag, family and missing position. A delay of −1 means the competitor is absent. Zero means simultaneous onsets. Plus and minus count forward and reverse false labels, both counts backgrounds with both false. Added and lost compare individual opportunities with the competitor absent. Near and accurate concern the reported missing time and nominal span in the plan. The last ten fields repeat the complete-pair and control counts for that cell.
- `test-pairs.txt` reports both correct, only forward correct, only reverse correct, any wrong reading, and both refused. Gains and losses compare both-correct pairs with the competitor absent. Background and endpoints are shared controls across the two families. Swaps pool both directions. Issued, correct and accurate count individual complete windows. Unilateral counts backgrounds with exactly one label. Skew subtracts reverse issuances from forward. Order errors include equality mismatches. The six e columns give the gap comparisons. The joint table uses R for refusal, C for correct, W for wrong, forward first. The last column lists every missed diagnostic.
- `test-changes.txt` compares false reports on identical windows across source conditions. Added and lost count trajectories between refusal and issuance. Both and neither complete the table. Switched is a subset of both where the label changed. The 8 to 4 contrast is included directly.

Keep all refusals in the denominator of coverage. Each family and lag has 500 paired backgrounds and 1,000 opportunities per deletion position. Windows sharing a background remain dependent across all conditions.
