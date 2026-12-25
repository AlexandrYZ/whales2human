# Reply or silence

[Result](../../theories/failed/reply-or-silence.md) · @danissimov · [#2825](https://github.com/DenisSergeevitch/whales2human/pull/2825)

Does the tag wearer start a call within 5 s more often after another whale's call that ended as its opening predicted? Not found: 100 of 215 after the less surprising endings, 91 of 211 after the more surprising ones.

[Plan with amendment A](plan.md), frozen in `4b01a8934` and `576f89193` before any outcome.

## Repeat it

Python 3.11 or newer, standard library only. Reads the [S19A retagged table](../../SOURCES.md#s19a-retagged-deployment), SHA-256 `17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856`. `reply.py` uses the reader and the ridge of [coda-boundary/score.py](../coda-boundary/score.py).

```sh
T=/path/to/dswp-2014-2016-retagged-maor-2025.csv
out="$(mktemp -d)"
python3 -I experiments/reply-or-silence/test_reply.py           # 9 synthetic tests
python3 -I experiments/reply-or-silence/reply.py "$T" --power   # results/power.txt, about 5 min
python3 -I experiments/reply-or-silence/reply.py "$T" --out "$out"   # results/score.txt, VERDICT FAIL
python3 -I experiments/reply-or-silence/check.py "$T" "$out/cases.csv"   # results/check.txt
```

`check.py` imports nothing from the scorer. It rebuilds the 495 cases, their outcomes and cues and compares each with the scorer's case file. The case file has one row per call and stays private.

| File | What it is |
| --- | --- |
| [plan.md](plan.md) | Rules, decision and amendment A, all before scoring. |
| [reply.py](reply.py) | Cases, expectation, forecasts, both decision rules, planted effects. |
| [check.py](check.py) | Second count. |
| [test_reply.py](test_reply.py) | Synthetic tests of the case rules, the expectation and the decisions. |
| [results/](results/) | Printed output of the three runs. |
