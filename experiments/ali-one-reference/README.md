# T-2949 · Does an Ali-only reference separate his clicks from Daren’s on another recording?

[Report](../../theories/failed/ali-one-reference.md) · [Plan](plan.md) · [Code](check.py) · [Output](result.txt)

Python 3.12, NumPy 2.3.5. From the repository root use [the CIAN release](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/), [data dictionary](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/02_notebooks/README.md) and [manifest](inputs.sha256). The program verifies all input SHA-256 digests.

```sh
d=$(mktemp -d)
base=https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/
tr -d '\r' < experiments/ali-one-reference/inputs.sha256 | while read -r digest file
do
    mkdir -p "$d/$(dirname "$file")" || exit 1
    curl -fsSL --retry 3 "$base$file" -o "$d/$file" || exit 1
done || exit 1
python3 -I experiments/ali-one-reference/check.py "$d"
```

The two original 256 kHz WAVs total about 494 MB. The script reads four-millisecond windows from the original PCM. It reports primary H1 (column 1), H2 (column 4) and H0 (column 0). Reference medians and RMS distances use the same scale within each comparison. The 3 dB subset is taken after pairing. Expect 73 primary pairs and equal-scene accuracy .52597. Scenes with no pairs contribute no score.

[S130](../../SOURCES.md#s130-mauritius-sparring) · Lara Berkenbaum, Hervé Glotin, François Sarano, Walter M. X. Zimmer, Véronique Sarano, Olivier Adam and Pascale Giraudet, [2026 preprint v1](https://arxiv.org/abs/2609.12593v1). Fieldwork and video credited to Longitude 181, Un Océan De Vie and Label Bleu Productions. The authors supplied the tracks and audiovisual validation. @Shalimov04 pinned the tables in T-2545. No separate reuse terms identified. No raw inputs redistributed.
