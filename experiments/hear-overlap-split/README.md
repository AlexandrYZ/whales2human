# hear-overlap-split

Splitting interleaved codas on the [S62R](../../SOURCES.md#s62r-remote-codas) remote recordings. Result page: [theories/failed/overlap-split.md](../../theories/failed/overlap-split.md). Plan: [plan.md](plan.md).

Inputs: the 33 first-sheet XLS files and 33 WAV files of S62R in one folder (`*.xls` and `wav/*.WAV`). `split.py` checks all 66 against [paired-opening.sha256](../paired-opening.sha256) and stops on any mismatch. No source data is in the repository.

```sh
python3 -I experiments/hear-overlap-split/split.py <S62R folder>          # plan: (A) splitting, (B) audio
python3 -I experiments/hear-overlap-split/split.py <S62R folder> --wide   # dated note 1: 348-pair reading
python3 -I experiments/hear-overlap-split/recount.py <S62R folder>        # separately written recount of (A) and (B)
python3 -I experiments/hear-overlap-split/posthoc.py <S62R folder>        # post hoc: duplicate rows, echo-like pairs
python3 -I experiments/hear-overlap-split/stereo027.py <S62R folder>      # post hoc: channel delay on CETI22-027
python3 -I experiments/hear-overlap-split/posthoc_review.py <S62R folder> # post hoc after review: wider grid, exclusions, size-matched chance
```

Expected output: [score.txt](score.txt). Key lines: `(A) test recall R1 - R0 = -0.0108  95% group bootstrap [-0.0276, +0.0121]` → FAIL; `(B) share difference +0.7957  95% group bootstrap [+0.6422, +0.8490]` → PASS. Run time is a few minutes, mostly band-pass filtering of the WAVs. No manual step.
