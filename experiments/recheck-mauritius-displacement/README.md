# The matching optical displacement did not beat both neighbors

[T-2856 follow-up, #3081](https://github.com/DenisSergeevitch/whales2human/pull/3081) · @SeiOkami with OpenAI Codex · 25 December 2026 · [Frozen plan](https://github.com/SeiOkami/whales2human/blob/f081f3c5025a816f47995e31a8e179ef6799a7dc/experiments/recheck-mauritius-displacement/plan.md)

Across 178 click pairs of the same released animal, the equal-weight mean cosine between acoustic and manual displacement was **0.012** against **0.052** for the preceding manual displacement and **−0.006** for the following one. Higher values mean the directions are more alike. The match fell short of the preceding comparison in both files. Both files cleared the planned coverage requirement, so the prediction is unsupported on this table.

## What was compared

This reuses the [S130 optical table](../../SOURCES.md#s130-mauritius-sparring) from one encounter off Mauritius on 4 May 2023. [#2856](../../theories/current/optical-times.md) recovered the acoustic directions and their display scaling. [#3011](https://github.com/DenisSergeevitch/whales2human/pull/3011) and [#2948](../../theories/failed/two-heads-in-view.md) asked whether earlier optical bearings could identify the emitter of a click. Here the animal's published identity is held fixed. The target is the direction of the manual displacement between two retained marks, 50–600 ms apart on the receiver clock. The comparison uses manual displacements from the preceding and following nonoverlapping pairs of the same named animal in the same scene. This gives ordinary movement and camera drift a chance to explain agreement. It uses the table's display coordinates directly, with no fitted calibration.

| File and scene | Scored | Matching | Preceding | Following | Reversed matching |
| --- | ---: | ---: | ---: | ---: | ---: |
| 081356 scene 3 | 55 | −0.058 | 0.042 | −0.197 | 0.058 |
| 081356 scene 4 | 54 | −0.053 | −0.021 | −0.122 | 0.053 |
| 085452 scene 8 | 43 | −0.074 | 0.193 | 0.029 | 0.074 |
| 085452 scene 9 | 26 | 0.231 | −0.007 | 0.266 | −0.231 |
| 081356 | 109 | −0.056 | 0.011 | −0.159 | 0.056 |
| 085452 | 69 | 0.079 | 0.093 | 0.148 | −0.079 |
| All scenes | 178 | 0.012 | 0.052 | −0.006 | −0.012 |

Each mean weights animals equally within scene and weights scenes equally within the stated file or set. The matching cosine was positive on 80 of 178 pairs and negative on 98. Against the preceding pair it won 78, tied 3 and lost 97. Against the following pair it won 95, tied 3 and lost 80. Scene 8 lost to both comparisons, even while scene 9 gained 0.238 over the preceding one. Excluding any one scene moves the preceding margin between −0.133 and +0.035, and the following margin between −0.023 and +0.057. The most influential deletion for the preceding margin is scene 9, whose removal leaves −0.133. Restricting the comparisons to 111 centers whose two control durations were each within a factor of two of the center duration gives 0.027 against 0.214 and 0.050. This diagnostic retains no center for Ali in scene 4.

## Coverage and limits

| Scene | Strict named rows | Disjoint pairs | Gap failures | Boundary | Unusable neighbor | Distant neighbor | Zero direction | Scored Ali / Daren |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 145 | 72 | 2 | 4 | 2 | 0 | 9 | 34 / 21 |
| 4 | 136 | 67 | 2 | 4 | 4 | 0 | 3 | 8 / 46 |
| 8 | 113 | 56 | 2 | 3 | 3 | 2 | 3 | 31 / 12 |
| 9 | 77 | 38 | 3 | 2 | 4 | 0 | 3 | 4 / 22 |
| All | 471 | 233 | 9 | 13 | 13 | 2 | 18 | 77 / 101 |

The 1,672-row table contains 637 strict named rows, of which 166 are outside the four pair scenes. The 085315 session supplies 870 rows and no strict named mark. No primary-scene optical timestamp was duplicated within an animal and no primary optical row lacked an acoustic display coordinate. Five strict named rows were unpaired terminals. The scored pair durations were 63–576 ms and the control midpoint separations were 126–1,044 ms, rounded to milliseconds. Controls may reappear in adjacent comparisons, and all four scenes share the encounter. Scene deletion measures sensitivity within that encounter only.

The table is selected at clicks. Acoustic localization and video contributed to the released track assignments and selection, so agreement could be selective even within a fixed name. The result concerns the released projection and the specified time scale. [Click-conditioned coverage](../../theories/current/mauritius-optical-coverage.md), unknown camera registration and unknown propagation leave physical movement and reception unresolved. A distinct check needs synchronized video positions sampled independently of clicks, a calibrated camera-to-array mapping and a separate recording with an independently localized direct arrival.

## Replay

Supply the [released optical CSV](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/01_data/ground_truth_optical/localization_optical_dataset.csv) with the SHA-256 pinned in the plan. There are no manual steps after providing the file. Use Python 3.11 or later from the repository root.

```sh
python -I experiments/recheck-mauritius-displacement/score.py /path/to/localization_optical_dataset.csv
python -I experiments/recheck-mauritius-displacement/check.py /path/to/localization_optical_dataset.csv
```

The first command prints JSON with group exclusions, scores, matched wins and losses, timings, deletion tests and the result. The second uses separately written input parsing, pairing, exact rational differences and high-precision cosines to verify all 178 decisions, summaries and the `unsupported` result. OpenAI Codex wrote both calculations. A complete case comparison and the individual losses can also be written locally with `--private-cases`; keep it outside the repository submission. No source rows or coordinates are distributed.
