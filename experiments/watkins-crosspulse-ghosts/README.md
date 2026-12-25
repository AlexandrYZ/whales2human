# T-2952: Cross-pulse duplicate ("ghost") sources in #2762 Watkins master click tables

- **Report:** [`theories/current/watkins-crosspulse-ghosts.md`](../../theories/current/watkins-crosspulse-ghosts.md)
- **Frozen plan (committed in `838d88f20` before opening any scoring table):** [`plan.md`](plan.md)
- **Primary program (pure Python 3.10+ stdlib):** [`audit.py`](audit.py) -> expected output [`result.txt`](result.txt)
- **Independent blind recount (pure Python 3.10+ stdlib, written from `plan.md` alone):** [`recount.py`](recount.py) -> expected output [`recount.txt`](recount.txt)
- **Pinned inputs (36 SHA-256 digests + Git blob OIDs from `@ponikarovskii` PR [#2762](https://github.com/DenisSergeevitch/whales2human/pull/2762) commit `9a224fa134aab37dd9d3e5de34f42d7fa4485183`):** [`inputs.sha256`](inputs.sha256)

## How to replay

No audio is required and no third-party Python packages are required (Python 3.10+ standard library only). Keep the `#2762` click tables outside this repository in a directory `$D` containing `tapes.csv`, `clicks.csv`, `lines.csv`, and `clicks/*.csv.gz` from `ponikarovskii/whales2human` commit `9a224fa134aab37dd9d3e5de34f42d7fa4485183`:

```sh
# Example: extract the 36 pinned files from PR #2762 into an external directory $D
# (if you have fetched refs/pull/2762/head as refs/pr/2762)
python3 -I experiments/watkins-crosspulse-ghosts/audit.py "$D" \
  --role all \
  --verify-hashes experiments/watkins-crosspulse-ghosts/inputs.sha256

python3 -I experiments/watkins-crosspulse-ghosts/recount.py "$D" \
  --verify-hashes experiments/watkins-crosspulse-ghosts/inputs.sha256
```

## Expected key outputs

- `Verified SHA-256 checksums for 36 pinned input files.`
- `POOLED SCORING TRUSTED: tables_pass_asym=12/12, dates_pass_asym=5/5, med_date_g50=17.6%, dates_pass_5x_placebo=5/5, louder_share=228/1018 (22.4%), burst_overlaps=1698 -> 691 (-59.3%)`
- `OVERALL PRE-REGISTERED VERDICT: CONFIRMED`
- Exact byte-for-byte match against [`result.txt`](result.txt).

## Data terms

Derived click tables come from [S1818M](../../SOURCES.md#s1818m-watkins-master-tapes) via [#2762](https://github.com/DenisSergeevitch/whales2human/pull/2762): recordings by **William A. Watkins and colleagues**; **William A. Watkins Collection, courtesy of the New Bedford Whaling Museum and WHOI**. Non-commercial use only. No audio and no click tables are redistributed in this PR.
