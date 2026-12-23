# A second waveform helps review a frozen timing decision

[Plan](id-weakrecover-plan.md) · [calls and refusals](id-weakrecover-calls.csv) · [dates and omissions](id-weakrecover-counts.txt)

On the reused [#1631](id-lagtag.md) transfer data, a cross-receiver
waveform margin kept **119 correct calls of 120** against 108 with
a timing margin. Correlation at the chosen delay alone kept **120/120**.
There is no observed gain from subtracting the strongest competing lag.

| Rule | Correct | Outsider calls | Wrong represented | Correct lost to review |
|---|---:|---:|---:|---:|
| Original timing gate |216|24|4|0|
| Timing gap |108|12|0|108|
| Waveform margin |119|1|0|97|
| Winner correlation |120|0|0|96|
| Margin at −500 ms |105|12|3|111|
| Margin at +500 ms |104|14|2|112|

The initial gate refused 66/286 represented and 98/122 outside marks.
Keeping half the calls rounded down within each file dropped another
124. The margin retained 41.6% of represented marks correctly, with
99.2% precision and one outsider call in 122 (0.82%). It passed the
planned thresholds, including the comparison to timing and both shifts
after every date omission. On Oct 30, Oct 31 and Nov 5, 2019, respectively,
margin and timing hits were 19 vs 17 of 20, 45 vs 42 of 45 and 55 vs 49
of 55. None of the 244 selected lag centers lay within 20 ms of a rival.

The input comes from five file pairs in 19 blocks. Repeated tracks,
offline directional clustering and timing-selected events limit
generalization. The budget needs a batch of calls. An outsider means
a local automatic track absent from the early links. The score can
simply favor a strong common transient on both instruments. It does
not verify animals or guarantee rejection of a novel source.

## Replay

Follow [#1600](id-twoarrays-replay.md) for the NOAA ADEON BLE FLACs,
credit UNH and JASCO via [NOAA](https://doi.org/10.25921/0ysj-0c90).
Use the committed tracks and manifest. Hashes of both files are verified
for each used pair. With NumPy 2.3.5, SciPy 1.17.1 and SoundFile 0.13.1 run

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 -IB experiments/id_weakrecover.py ../inputs/dual-audio > experiments/id-weakrecover-counts.txt
```

The script also regenerates the CSV. Blank call and score fields are
initial refusals. Timing gap is in seconds. I separately checked all
408 calls including refusals and each issued timing gap against integer
sample differences from [the #1631 windows](id-lagtag-windows.jsonl).
