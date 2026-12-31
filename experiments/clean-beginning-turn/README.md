# Clean-beginning turning test (step 1: power gate)

[Plan](plan.md), frozen 31 December 2026 before any course was read. [Result](../../theories/current/clean-beginning-turn.md).

```sh
python3 -I experiments/clean-beginning-turn/inventory.py
python3 -I experiments/clean-beginning-turn/recount.py
```

Expect pooled effective votes below the floor of 910 and `floor_met False`. Turn scoring is not run until a later step if the floor is ever met.