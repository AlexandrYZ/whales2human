# Third tagged whale after a companion coda

[Plan](plan.md) · [Result](../../theories/failed/third-listener-depth.md) · [Score](output.txt) · [Recount](recount-output.txt) · [Post-hoc counts](posthoc-output.txt)

Keep the S19A CSV and the nine S06 `prh10.mat` files outside the checkout. The programs check the hashes in the plan. Python 3.12 with NumPy and SciPy.

```sh
python3 -I experiments/third-listener-depth/score.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06"
python3 -I experiments/third-listener-depth/recount.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06"
python3 -I experiments/third-listener-depth/posthoc.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06"
```

Expect 1,084 wearer Focal coda entries (679 distinct codas; 061b's 405 codas are counted once for each of its two listeners), 16 double-credited, 246 scored cues, primary −12.351068, shift p 0.8500 and verdict `failed`. The recount prints the same counts. The post-hoc program does not change that verdict. No source rows are included.
