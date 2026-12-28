# Replay the missing-copy audit on sw15_100a/b

[Question and result](../../theories/current/missing-copy-clock.md) · [Plan](plan.md) · [Output by S19A line](result.txt) · [Parent count, part I](../cause-logged-listener/output-review-posthoc.txt)

Run from the root with Python 3.12 and SciPy (tested with 3.12.13, SciPy 1.18.1, NumPy 2.5.5). Keep the original data outside the repository. No manual classification. In the shell example, DATA is an existing external directory. [S06](../../SOURCES.md#s06-depth-and-posture) needs only two v2 files. The [S19A](../../SOURCES.md#s19a-retagged-deployment) download is the pinned CSV. The [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) supplement is read as text.

```sh
mkdir -p "$DATA/S06"
base=https://elsevier.digitalcommonsdata.com/public-files/datasets/msvscjgtfp/files
curl -fsSL "$base/141fb6c6-4764-43b6-bcc4-3dc6b68ce10c/file_downloaded" -o "$DATA/S06/sw15_100aprh10.mat"
curl -fsSL "$base/a877ae86-bd37-4646-88f6-29ead14f2e7e/file_downloaded" -o "$DATA/S06/sw15_100bprh10.mat"
curl -fsSL https://raw.githubusercontent.com/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv -o "$DATA/retag.csv"
p=experiments/missing-copy-clock
curl -fsSL https://raw.githubusercontent.com/TiagoAMarques/SpermWhaleCueRates/f35af43d1978877a95bf832dc5c2b2725512b377/SpermWhaleCueRatesSuppPub1.Rmd -o "$DATA/source.Rmd"
url=$(sed -n '69p' "$DATA/source.Rmd" | tr -d '"\r' | sed 's/dl=0/dl=1/')
curl -fsSL --max-filesize 417146705 "$url" | python3 -I "$p/select_pair.py" "$DATA"
```

With a local clall.txt, replace the last three commands with `python3 -I "$p/select_pair.py" "$DATA" < "$DATA/clall.txt"`. This checks the entire source hash and keeps matching original lines in pair.txt (SHA-256 `8b254a42317c6517e977df828acb88cb8f25a11411685fd27f90df82408bb8b7`). Both analyses verify the extracted bytes, both sensor files and retag.csv. Keep line endings unchanged. For the masks, the checked-in [deployments](../behaviour-labels/deployments.csv) and [faults](../pressure-faults/faults.csv) have SHA-256 `a0b497060102af95b64392ffe0b38e2e4267d6804df58b6800853fcb45f6a4ee` and `2d242b05a197c5f1ded51ba5e954e2a51449c26ae0b501f3f56786501e67a9f2`.

```sh
python3 -I "$p/test_masks.py"
python3 -I "$p/audit.py" "$DATA" > "$DATA/audit.txt"
diff -u "$p/result.txt" "$DATA/audit.txt"
python3 -I "$p/check.py" "$DATA" > "$DATA/check.txt"
grep '^[0-9]' "$DATA/audit.txt" > "$DATA/windows.txt"
grep '^[0-9]' "$DATA/check.txt" | diff -u "$DATA/windows.txt" -
tail -1 "$DATA/check.txt"
```

Both diffs should be empty. Expect `stable 41 robust 25 common 27 30`. A row in the output is a source line number (header = 1), sending tag suffix with first focal line of its bout, depth-gap flag, mask pass, nominal witness, coverage class across offsets, three-point pass and two shifted full-range passes. The two programs share the byte selection. The second rebuilds the cohort with the stricter support rule directly, reads the mask tables separately and looks for empty gaps longer than two seconds. It checks each change point and either side in integer arithmetic. The first independent run rejected timestamps more precise than microseconds. The rerun uses exact ticks of 10⁻¹⁸ s to retain the decimal digits as printed. Physical precision is unknown. The primary result did not change.
