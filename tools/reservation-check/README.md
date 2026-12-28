# Check proposed recording windows before inspecting outcomes

A local, read-only screen for public requests to leave a question unscored.
The [snapshot](registry.json) records six notices from five PRs on
28 December 2026. **A hit means check the question with the owner.** The
same file can support unrelated work. No match grants access or establishes
independence. A public draft does not itself reserve anything.

The [encounter register](../encounter-register.md) checks local splits and
previously used views. The [blinded pilot](../blinded-pilot.md) describes a
steward's private inventory. This tool adds an earlier check across public
plans, including plans on other branches. Keep using both existing controls.
No audio, listener states, post-call counts or private records are needed.

## Run locally

From the repository root with Python 3.11 or later, standard library only.
Keep your planned windows outside Git. Do not copy private identifiers to
an issue or PR.

```sh
python3 -I -B tools/reservation-check/test_check.py
python3 -I -B tools/reservation-check/check.py "$WINDOWS" --adeon experiments/adeon-coupling-files.csv
```

The tests expect 11 passes in this repository. A standalone copy skips one
manifest test. The command accepts a UTF-8 CSV with the exact header below.
These two proposed windows use the already public file keys and centres in
[the T-4384 discussion](https://github.com/DenisSergeevitch/whales2human/pull/4384#issuecomment-8138487932)
with ten seconds on either side. They exercise aliases without reading either
study's measures.

```csv
source,recorder,recording,start_s,end_s,pad_s
SADEON,BLE2018-384,20181129T114618Z,440.6,460.6,0
SADEON,AMAR384,AMAR384.20191016T004618Z.flac,215.3,235.3,0
```

Expected with the pinned manifest: `REVIEW: 4223`. The two files were
`dev` and `shared` for T-1545, neither in that earlier held list.
Without `--adeon`, the broader review returns `REVIEW: 1545, 4223`.
The warning comes from a recorder scope, not from testing those seconds.
Only notice IDs are printed. Do not publish even those if a match could
reveal a private batch.

- Exit 1 means review every matched ID in the registry against the latest
  draft and discussion before reading relevant outcomes. An unrelated
  question may pass manual review. Exit 2 stops the entire batch on a bad
  input, unknown alias or mismatched manifest. Exit 0 means no listed match.
- Use the keys in `sources` and `recorders` or their listed aliases.
  Device aliases are local to an archive. A serial used in two archives
  need not represent the same recording. For an unknown device, omit
  both recorder and recording and screen its entire source. Tag and Gulf
  Rockhopper checks cover their whole source families, regardless of
  device and filename. For example, `S06,,,,,0` returns `4413`.
- For AMAR use the UTC filename stamp or basename. Give decimal seconds
  from file start with up to six decimal places, start included and end
  excluded. Give a nonnegative uncertainty on each side in `pad_s`.
  Leave both endpoints blank if coverage is unknown. This widens review
  to the file or deployment. Include all views, controls, preprocessing
  context and neighbouring files reached by padding as separate rows.
  The tool does not discover those links, infer clock corrections or
  match excerpts across different filenames.
- The archive-wide checks intentionally produce extra warnings. A time
  range only narrows a rule with explicit dates or a file interval.
  Dates include the nominal file-start day and every UTC day touched by
  the padded interval. Exact file matches use its stamp even across midnight.

## What was checked

- [T-4413](https://github.com/DenisSergeevitch/whales2human/pull/4413).
  Screen [S19A](../../SOURCES.md#s19a-retagged-deployment),
  [S06](../../SOURCES.md#s06-depth-and-posture) and possible overlapping
  views for depth after a call. The plan reports prior exposure.

  **How much overlap is known?** The [T-4413 plan](https://github.com/sergey-nechaev/whales2human/blob/9abf1910f210af93c35711a89c2be8082bb95335/experiments/who-turns/plan.md#L39-L44)
  joins labels and depth on 23 deployments across 14 dates. These are
  linked views. A shared coda heard by two tags is one event. Animals
  recur, so 14 dates do not establish 14 independent groups. Preserve
  [the prior exposure](https://github.com/sergey-nechaev/whales2human/blob/9abf1910f210af93c35711a89c2be8082bb95335/experiments/who-turns/plan.md#L33-L35)
  when interpreting these results.

  Also flag [S07](../../SOURCES.md#s07-wham-clips) because of
  [218 inferred matches on sw061b](https://github.com/DenisSergeevitch/whales2human/pull/3828),
  [S1821W](../../SOURCES.md#s1821w-wear-estimates) and
  [S3858N](../../SOURCES.md#s3858n-forward-axes-in-tag-coordinates)
  because they derive from S06, and
  [S566C](../../SOURCES.md#s566c-regular-clicks) because its regular
  clicks are aligned to S06. An alias here routes the **whole source**
  to manual review. It does not assert identical recordings across
  archives or match individual windows. Check the original deployment,
  date and time support of every proposed excerpt with the steward.

- [T-4480](https://github.com/DenisSergeevitch/whales2human/pull/4480).
  Two warnings for [SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings).
  The conditional second count has a separate hold on 73 further encounters.
  Check its status even after the first result is public.
- [T-4223](https://github.com/DenisSergeevitch/whales2human/pull/4223).
  The [request](https://github.com/DenisSergeevitch/whales2human/pull/4384#issuecomment-8138487932)
  covers BLE2018-384, BLE2018-508 and BLE2019-705 for clicks after a coda
  from its direction. Also review BLE2017-501 conservatively because that
  key appears in the parent [recorder list](https://github.com/sergey-nechaev/whales2human/blob/45f431d0c55f375c5a98d6522b89cede19755161/experiments/caller-hunts/rows.csv).
  Only recorder and recording columns were checked.
- [T-1863](https://github.com/DenisSergeevitch/whales2human/pull/1863#issuecomment-7987549311).
  Relative timing between whales at Northeast Channel on
  [S-AEON](../../SOURCES.md#s-aeon-aeon-recordings).
  The 13 inclusive date ranges merge consecutive dates marked `held`
  (545) or `spent` (148) in the [date split](https://github.com/yesetsissenov/whales2human/blob/4f9901a7d06b8ab3c4fff234c4c811eb5809803c/experiments/aeon-coupling-dates.csv).
  No implication that spent dates are fresh. The tests verify a digest
  of the expanded days. Course and pace alone are outside this request.
- [T-1545](../../experiments/adeon-coupling.md) still specifies a timing
  restriction after merge. The optional [manifest](../../experiments/adeon-coupling-files.csv)
  narrows this check to the 549 distinct held files. Only the sorted
  basename projection for `split=held` is hash checked. Deployment aliases
  are from [T-2986](../whale-minutes.md) for
  [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
  and S-AEON. The source ledger retains the original research credits.

## Maintain the snapshot

Each notice links its owner, question and pinned public plan. Check live
PRs and [data coordination](https://github.com/DenisSergeevitch/whales2human/issues/1062)
as well. The snapshot is partial and never polls GitHub.

Use `--registry PATH` for a local copy. Give each notice a unique ID.
Omit `recorders` to cover the source. Otherwise use canonical devices and,
optionally, inclusive ISO date ranges in `days`. For a known window set one
recorder, `"file": "20200101T010000Z"` and
`"window_s": ["5.1", "9"]`. Keep sensitive mappings with the steward.

An earliest scoring time, closed PR or expired calendar date never releases
a notice. Preserve the row and replace `release: null` only after a human
verifies a public release for that exact scope. Supply a permalink to a
comment or review on the same upstream PR. The checker validates its form
only. A release still leaves used observations spent for that question.
