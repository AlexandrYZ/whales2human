# Reproduce the within-overlap comparison

[Result](../../theories/current/s01-overlap-click-repair.md) · [Original plan](https://github.com/SeiOkami/whales2human/blob/27b51b68dc6a70aadcdc13aac70eac0ee50728ba/experiments/s01-overlap-click-repair/plan.md) · [Aggregate output](result.json).

Provide the pinned S01 dialogue CSV as DIALOGUES.csv. Source rows stay outside the checkout.

```sh
python -I experiments/s01-overlap-click-repair/score.py DIALOGUES.csv
python -I experiments/s01-overlap-click-repair/check.py DIALOGUES.csv
```

The first command reports 105 eligible overlaps and two dates meeting the comparison floor, with a primary net of −0.014652014652014652 and verdict unresolved. The second enumerates the time geometry using relative offsets and a distance matrix, independently counts each date and proximity cell, and prints `Independent date cells and contrasts agree.` Code and implementation clarifications were committed before scoring at 4976478398c70dd041b16aacf07b0480e5cc48c1.
