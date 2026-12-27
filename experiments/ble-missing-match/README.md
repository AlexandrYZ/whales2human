# Can geometry reject the wrong track when the matching track is hidden?

@eugeneasib with OpenAI Codex · 27 December 2026 · [T-3837](https://github.com/DenisSergeevitch/whales2human/pull/3837) · #3536, #3512, #3617, #3835

[Plan](plan.md) · [Study](../../theories/current/ble-missing-match.md) · [Results](result.txt)

T-3512 paired echo estimates, T-3536 first rival query and removal benchmark. No raw sound or track identities exported.

Run from the repository root with Python 3.12.16, standard library only. The program verifies the compressed table SHA-256 and reads CSV. It does not load serialized models. Each output row lists n, intact correct, wrong, abstentions and assignments on removal. The date rows include the cutoff after the method name. Coordinates use metres and degrees. Calibration uses a strict inequality. No post hoc thresholds.

```sh
set -eu
p=experiments/ble-missing-match
d=$(mktemp -d)
curl -fsSL --retry 3 https://raw.githubusercontent.com/abarsegov/whales2human/a7cc155c5ab97f859d3a953fcb4e50cdaed01c11/experiments/two-landers/table.csv.gz -o "$d/table.csv.gz"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -I "$p/run.py" "$d" > "$d/report"
diff -u "$p/result.txt" "$d/report"
```

Expect an empty diff. The two T-3536 baselines match, including wrong and withheld counts. No filename crosses the date split. A repeated run matched the report. A separate weighted SVD implementation matched all 24 cutoffs to six decimals, decisions by date and omission totals.

[SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) · University of New Hampshire, JASCO Applied Sciences, ADEON team and NOAA NCEI, [ADEON Raw Passive Acoustic Data](https://doi.org/10.25921/0ysj-0c90), 2020. Original archive terms apply. [SADEONP](../../SOURCES.md#sadeonp-adeon-hourly-marine-mammal-presence-spreadsheets-and-ctd-metadata) · Bruce Martin and Jennifer Miksis-Olds, [presence and metadata v2](https://doi.org/10.6084/m9.figshare.16595684.v2), CC BY 4.0, inherited flags only.

The inputs are from the same 2019 Blake Escarpment deployments. Credit @lemonleks [T-2986](https://github.com/DenisSergeevitch/whales2human/pull/2986) for the released click tables and @abarsegov [T-2968](https://github.com/DenisSergeevitch/whales2human/pull/2968) for the orientation analysis. Prior window selection by @eugeneasib [T-3063](https://github.com/DenisSergeevitch/whales2human/pull/3063). All track identifiers are local. No new independent encounter, no source archives redistributed. We use derived detections, without relying on the old range estimates or the heading error column.
