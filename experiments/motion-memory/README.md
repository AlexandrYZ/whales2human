# T-2877 audit and reproduction

Rychen and colleagues, ETH Zurich, [S09 WhaleSonic](../../SOURCES.md#s09-whalesonic), CC BY 4.0. The seven-channel detector in [protocol.py](protocol.py) adapts @gulldan's [T-2686](https://github.com/DenisSergeevitch/whales2human/pull/2686) to retain all aligned cuts and both delays. No third-party tracks or identities enter the calculation. The snapshot was chosen after seeing outcomes.

## Quick audit

Run `python3 -I check.py` here with Python 3.11 or later. This checks the published numbers, file keys and the presence and timing of the late segments. It does not read audio.

* [files.csv](files.csv) lists 119 files in processing order with SHA-256 from the archive's SHA256SUMS.txt. The ten entries with geometry 0 lacked delay tables in the frozen run. Their candidate trains enter the screen but do not enter the matched set. Replaying the historical analysis discards geometry newly extracted for those files.
* [margins.csv](margins.csv) names each pair by FLAC and two zero-based train indices within its extraction. The key is pair plus axis. The array is A or B. Axis 0 is receiver 2 minus 1, axis 1 is 3 minus 1 within that array. Epoch is the Unix time in seconds of the minute centre. Add mid_s for the fitted crossing or control centre, then decision_s for the chosen short decision. The 174 unresolved decisions were eligible for late evidence. Only 144 received it. There are 724 distinct pairs across 75 files and 141 updated pairs across 46 files.
* [crossings.csv](crossings.csv) contains both tracks for each fitted comparison and all accepted late segments, including unused matches. Branch 0 means train i and branch 1 means j. Phase track gives the full source train. Numeric phases identify 30-second windows starting 30, 60 or 90 seconds after the comparison centre. Each click has its own source file, zero-based train and click indices, corrected arrival time (epoch plus offset_s) and delays d0_ms and d1_ms. Times use archive clock corrections. The earlier template uses relative times from -24 inclusive to -1 exclusive. The short continuation uses times greater than 1 through the chosen decision, capped at 24.
* [windows.csv](windows.csv) includes empty bins. Applied means the decision was unresolved and at least one branch contributed. Count distinct comparisons, not votes.
* [curves.csv](curves.csv) gives the two source segments for each separate training or testing link, with the bin start measured from the last earlier click. dt_s is the mean horizon of selected later clicks. File and train identifiers are local to this extraction.

## Rebuild from sound

Use a fresh cache and results directory outside the repository. The archive inputs are BottomHydrophones/bottom_hydrophones.yaml and the listed files under BottomHydrophones/flac. Set CACHE, RESULTS, META and FLAC_DIR in your shell. Run the extraction in batches if storage is limited. Each call checks the input digests. Replay needs all 119 extracted arrays. The detector stores only derived data in the persistent cache.

```sh
while IFS=, read -r file digest geometry; do
    [ "$file" = file ] && continue
    python3 -I -B extract.py "$CACHE" "$META" "$FLAC_DIR/$file" || exit 1
done < files.csv
python3 -I -B replay.py "$CACHE" "$RESULTS"
for name in curves margins windows crossings; do
    diff -q "$name.csv" "$RESULTS/$name.csv"
done
```

Tested on CPU, Python 3.13.5, NumPy 2.5.5, SciPy 1.18.1, PyTorch 2.16.0, SoundFile 0.14.0, PyYAML 6.0.5. Floating-point results may differ on other builds. [extract.py](extract.py) and protocol.py detect and align the clicks. [replay.py](replay.py) selects pairs, refits the three risk models, computes candidate links and trains both curve networks on the other dates. It reads no published scores. It reports 2,297 trains, 2,287 with delays, 2,085 candidate pairs, 1,209 tested axes, 174 unresolved decisions and 1,249 curve links with 4,636 views.

For this revision we reran selection and training from the frozen 119 sets of acoustic features and their available geometry. Every original score and flag matched at the published precision. We also repeated extraction from nine raw recordings in 2023 (UTC file starts on 26 November at 11:30, 11:40 and 12:20, 27 November at 21:40 and 21:50, 21 December at 12:00 and 28 December at 17:10, 17:40 and 18:00). All nine feature archives and the three available delay tables matched byte for byte. None of these nine files supplied a fitted crossing. We did not re-extract the other 110 files. All 119 digests are archive references.
