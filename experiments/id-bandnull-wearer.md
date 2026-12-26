# Only three of nine mixed blocks have joined stereo on the 061b side

**Zero of nine have a documented stereo counterpart on 061c in this inventory.** Of 1,148 safe openings on 061b within the estimated 061c span, 115 have a published S07 join. The nine mixed REC values account for 1,117 openings. In three of those blocks, 99 openings join to 061b stereo with both Focal values represented. The remaining six have no joined openings.

| REC | Joined Focal 0 | Joined Focal 1 |
|---|---:|---:|
| sw061b001_3872 |16|20|
| sw061b001_7071 |21|11|
| sw061b001_7223 |19|12|

The coarse REC string sw061b00 alone pools 833 safe rows. We retain the literal grouping in [#3054](https://github.com/DenisSergeevitch/whales2human/pull/3054). Mixed annotations within a REC do not imply simultaneous calls or distinct emitters. Counts precede waveform screening and reuse one deployment.

[The #914 join](https://github.com/DenisSergeevitch/whales2human/blob/134c8a46e5189ab56f957459d065f6b47d9ef5fd/theories/current/stereo-caller-label.md#L115-L120) and [#2946](https://github.com/DenisSergeevitch/whales2human/pull/2946) infer S19A lines 2–219 on sw061b for stereo clips 1204–1422 except 1390, which stays unassigned. Both hydrophones belong to one device. The [061c coda gap](https://github.com/DenisSergeevitch/whales2human/blob/134c8a46e5189ab56f957459d065f6b47d9ef5fd/theories/current/listener-map.md#L63) remains. [#2858](https://github.com/DenisSergeevitch/whales2human/pull/2858) supports probable wearer and clock alignment. Neither identifies the emitter. Paired 061c waveforms with verified timing and independent emission evidence are missing. No S429C or audio search was run.

[Plan](id-bandnull-wearer-plan.md) · [Code](id_bandnull_wearer.py) · [All REC rows](id-bandnull-wearer.csv). Use Python 3, local Git object 134c8a46e for deployment bounds and the DSWP [S19A table from Assayag et al.](https://github.com/MaorAssayag/coda-sequences-relations-and-prediction/blob/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv). Keep the 60 s attachment trims, −3832 s clock shift and ±5 s safety margin.

```sh
python3 -IB experiments/id_bandnull_wearer.py /path/to/dswp-2014-2016-retagged-maor-2025.csv
git diff --exit-code -- experiments/id-bandnull-wearer.csv
```
