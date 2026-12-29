# Clean beginnings and the listener's depth

[Plan](plan.md), frozen before any listener depth around these beginnings was read. [Result](../../theories/current/clean-beginning-depth.md).

```sh
python3 -I experiments/clean-beginning-depth/score.py
python3 -I experiments/clean-beginning-depth/recount.py
```

Expect 104 clean beginnings and 89 already-clicking beginnings at 18 dB or louder, 33 and 18 excess cases, 4 paired days, contrast 40.216667 and `VERDICT inconclusive`. The floor asked for 20 excess cases in each arm and 6 paired days.

`score.py` writes [cases.csv](cases.csv) and prints [output.txt](output.txt). `recount.py` reads the same tables and does not import `score.py`. [recount.txt](recount.txt) is its output.
