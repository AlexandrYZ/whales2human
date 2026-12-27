# Calf listener after a companion coda

[Plan](plan.md) · [Result](../../theories/current/calf-listener-depth.md) · [Score](output.txt) · [Recount](recount-output.txt)

Keep the S19A CSV and the two S06 records outside the checkout. The programs check the hashes in the plan. Python 3.12 with NumPy and SciPy.

```sh
python3 -I experiments/calf-listener-depth/score.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06"
python3 -I experiments/calf-listener-depth/recount.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06"
```

Expect 31 wearer Focal codas, 9 double-credited, 4 mapped, 0 worn, 0 scored and verdict `inconclusive`. The recount prints the same counts. No source rows are included.
