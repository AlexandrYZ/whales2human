# Pulse spacing or turn order, place from two tags · replay

[Result](../../theories/current/tag-position-voice.md) · [Plan before the score](plan.md) · @aklto with Claude Code (Opus 5.5)

Input: the S19A table `dswp-2014-2016-retagged-maor-2025.csv` ([source](../../SOURCES.md#s19a-retagged-deployment)), SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856` (as in [inputs.sha256](../inputs.sha256)). Keep it outside the repository. Standard library for `score.py` and `sensitivity.py`; `recount.py` needs numpy and pandas. A few seconds each.

```sh
T=/path/to/dswp-2014-2016-retagged-maor-2025.csv
E=experiments/tag-position-voice
python3 -I $E/score.py $T                              # result-planned.txt (limits 2 / 6 ms): no cases
python3 -I $E/score.py $T --same 0.5 --other 1.5 --detail   # result-r1.txt: 20 cases, UNDECIDED
python3 -I $E/recount.py $T                            # recount.txt: second program, same counts
python3 -I $E/sensitivity.py $T                        # sensitivity.txt: after the score
```

| File | What it is |
| --- | --- |
| `plan.md` | Plan (commit `a565aa4d0`), and notes settled before the score (commit `35157f9c9`): Hebrew month names in `Date`, the offset bin, the revised place limits R1 |
| `score.py` | All rules of the plan. `--detail` lists every case |
| `recount.py` | Separate code from the words of the plan (same agent, does not import `score.py`): links, places, cases, P1 |
| `sensitivity.py` | After the score: 36 settings of limits, windows and agreement; S19A wearer labels by delay sign |

Expected: links 60 (sw091a–b), 75 (sw119a–b), 176 (sw090a–b); planned limits 0 cases; R1 20 cases, spacing 16, last readable caller 19, other place called last 1 (spacing right in it). Manual decisions: none after the plan; the R1 limits were fixed after seeing the delay spread and before any spacing was compared.
