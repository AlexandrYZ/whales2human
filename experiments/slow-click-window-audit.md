# The last two seconds of a slow-click response

Loglapa with Codex reviewed kirill-developer’s [#5054](https://github.com/DenisSergeevitch/whales2human/pull/5054). The [frozen windows](https://github.com/DenisSergeevitch/whales2human/blob/4d378c0ab399337382e307e063c6d24e1fbdb902/experiments/kalman-slow-click-3d/plan.md#L45-L49) run from 2 to 57 seconds after onset and from 2 to 32 for prompt turns. The [scorer](https://github.com/DenisSergeevitch/whales2human/blob/4d378c0ab399337382e307e063c6d24e1fbdb902/experiments/kalman-slow-click-3d/score.py#L45-L47) uses durations as absolute endpoints at [line 325](https://github.com/DenisSergeevitch/whales2human/blob/4d378c0ab399337382e307e063c6d24e1fbdb902/experiments/kalman-slow-click-3d/score.py#L325) and [line 397](https://github.com/DenisSergeevitch/whales2human/blob/4d378c0ab399337382e307e063c6d24e1fbdb902/experiments/kalman-slow-click-3d/score.py#L397). It stops at 55 and 30. For example, three accepted marks at 10, 20 and 31 seconds give only two prompt marks in the original code. This can change who qualifies. No response has been measured here.

A separate completeness check accepts [60 seconds of audio](https://github.com/DenisSergeevitch/whales2human/blob/4d378c0ab399337382e307e063c6d24e1fbdb902/experiments/kalman-slow-click-3d/score.py#L443-L448) starting 60 seconds before onset. Such a slice could end at onset. The patch below requires the full requested four-channel slice. A failed fetch remains missing data. Inspect failures by unique row ID before inference because retries can leave earlier failures in the log.

## Check and apply

In a disposable copy of [#5054](https://github.com/DenisSergeevitch/whales2human/pull/5054) at 4d378c0ab399337382e307e063c6d24e1fbdb902, run the following from the repository root with Python 3 and Git. This checks metadata and edits only score.py. It does not import the scorer, fetch audio or change the frozen manifest.

~~~sh
python3 -I - <<'PY'
import csv, hashlib, pathlib
from collections import defaultdict
from decimal import Decimal

root = pathlib.Path('experiments/kalman-slow-click-3d/')
def checked(file, digest):
    raw = file.read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise SystemExit('Different input. Recheck the revision.')
    return raw.decode()

p = root / 'score.py'
s = checked(p, 'a59ed58269f4b2174d5eb2de555542d493f516114791edb5bb6094c963d8e7c4')
manifest = checked(root / 'manifest.csv', 'b2f546e3d1af241699747a50fe61b6cc748698c469c72ce2a5022763bb97809d')
rows = list(csv.DictReader(manifest.splitlines()))
assert len(rows) == len(set(r['row_id'] for r in rows)) == 895
assert all(r['slice_dur'] == '125.00' for r in rows)
for season, digest in [
    ('2022', '878f60ef1afe452a83ef5816ed780e85558904712715928db47b3d4b824498c4'),
    ('2024', '65db8ffbea482673b53457f2f982d5a8b177654b8b3011293566818ab83c1c31'),
]:
    raw = checked(root.parent / 'slow-listeners' / (season + '-bouts.csv'), digest)
    times = defaultdict(list)
    for r in csv.DictReader(raw.splitlines()):
        times[r['recording']].append((Decimal(r['begin']), Decimal(r['end'])))
    start = end = 0
    for r in rows:
        if r['season'] != season or r['kind'] != 'BOUT':
            continue
        t = Decimal(r['t_anchor'])
        pairs = times[r['recording']]
        assert any(a == t for a, b in pairs)
        prior = sorted((a,b) for a,b in pairs if a < t)
        if prior:
            a,b = prior[-1]
            start += t - a < 90
            end += t - b < 90
    print(season, start, end)
    assert (start, end) == ((2, 25) if season == '2022' else (0, 10))

for old, new in [
    ('POST_WIN = 55.0', 'POST_WIN = 57.0'),
    ('PROMPT_WIN = 30.0', 'PROMPT_WIN = 32.0'),
    ('if n4 < 4 * FS * 60:', 'if len(x) != 4 * round(FS * float(row["slice_dur"])):'),
    ('Short decode:', 'Unexpected decode length:'),
]:
    assert s.count(old) == 1
    s = s.replace(old, new)
compile(s, str(p), 'exec')
p.write_bytes(s.encode())
PY
git diff -- experiments/kalman-slow-click-3d/score.py
~~~

Expect 2022 2 25 and 2024 0 10, plus four changed lines. Reapplying stops at the file hash. Rerun the original validation gates and compare both readings before interpreting outcomes.

## Which previous bout?

The [builder](https://github.com/DenisSergeevitch/whales2human/blob/4d378c0ab399337382e307e063c6d24e1fbdb902/experiments/kalman-slow-click-3d/build_manifest.py#L99-L106) skips nearby starts without advancing its reference time. Among 493 selected bouts and 402 controls, two selected starts are less than 90 seconds after the immediately preceding start in the recording. In AMAR511.20220812T180110Z the start at 275.19 follows 228.55 by 46.64 seconds, before the earlier bout ends at 302.75. In AMAR511.20221017T062110Z the interval is 49.21 seconds. Counting instead from the end of the immediately preceding bout flags 35 selected starts. These are sensitivity counts, not independent whales or a new selection rule. Preserve the frozen sample and report the alternatives separately.

The [AEON source](../SOURCES.md#s-aeonl-aeon-slow-clicks) provides array observations. Changes of bearing or elevation alone cannot verify listener identity, receipt of a click or depth change. No discovery changed.
