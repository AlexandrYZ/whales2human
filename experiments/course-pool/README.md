# One neighbour can enter the pooled course twice

In **at least 32 of 432** first-season forecasts, the same neighbour
track supplied earlier and recent movement to the exploratory
[pooled course in T-1522](../../discoveries/group-keeps-course.md).
The minimum comes from 18 forecast times in five recordings on
10 September and 6 October 2018. The two parts use different minute
indices. A second contribution does not imply twice the influence.
The exact effect on the published coefficient is unknown.
The [planned tests](../adeon/season-plan.md) did not use this pool.

## How to check it

[The forecast table](../adeon/season_tables.py#L35-L43) gives the
number of forecasts at each time but omits the target track indices.
[The other tables](../adeon/heading_tables.py#L34-L45) give eligible
pairs and minutes with finite speed. At minute k, a track contributes
to the earlier part if it has at least two such minutes with index
below k−4 in this recording. At minutes 2 and 4 there can be no
earlier part from the same file. Older recordings can only add terms.
The [code](../adeon/season_checks.py#L33-L48) also includes every
eligible neighbour with two usable minutes in the recent four.
[Each part](../adeon/heading.py#L57-L61) is [divided by its own
minute count](../adeon/earlier.py#L20-L25).

For each recording and forecast time, try all sets of target tracks
with as many members as there are forecasts. Track numbers are
local to a recording. Each target must have a recent fit and a
neighbour with a recent fit. The following conditions each force
a neighbour to contribute in both periods.

* Every eligible neighbour supplied earlier minutes.
* An eligible neighbour supplied earlier minutes and is itself
  a target at this time, so it also supplied recent minutes.

Count each target once. Take the smallest count at each time and
sum. Allowing even impossible target sets can only lower the bound.

For example, 600 seconds into AMAR508.20181006T150934Z.flac there
are two targets. Pairs are 0–1, 0–2, 1–2 and 1–3. Tracks 0 and 1
supplied earlier movement. A target of 2 or 3 can only use 0 or 1.
Otherwise the targets are 0 and 1, so each supplies both parts for
the other. Either way at least one forecast has a repeated track.

## Replay

Run from the repository root with Python 3. The script checks the
three original tables against b4fde0c60. No audio or extra packages
are needed.

```sh
python3 -IB - <<'PY'
import csv
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from pathlib import Path

def rows(table, digest):
    data = Path(f"experiments/adeon/season-{table}.csv").read_bytes()
    assert sha256(data).hexdigest() == digest
    return csv.DictReader(data.decode().splitlines())

def count(graph, early, targets):
    known = early.intersection(targets)
    return sum(graph[j] <= early or bool(graph[j] & known) for j in targets)

pairs = defaultdict(lambda: defaultdict(set))
for row in rows("pairs", "3cd95b5064347bed11f4fcf9c7438d0b5420ecd4bd12ed7f4a194430b5afb1f0"):
    graph = pairs[row["recording"]]
    i, j = row["whale_a"], row["whale_b"]
    graph[i].add(j)
    graph[j].add(i)

minutes = defaultdict(set)
for row in rows("windows", "824d28caaad9e8b7915c4d574960b28c49d918c91ab8cb3870b889269deb89e8"):
    minutes[row["recording"], row["whale"]].add(int(row["window"]))

forecasts = rows("forecasts", "b8cc08df85748d4d7f321e853e5e6deb503dbd78728ed661d8c9d690397bfbaa")
issues = Counter((r["recording"], int(r["second"]) // 60) for r in forecasts)
forced = Counter()
by_day = Counter()
files = set()
for (file, k), n in issues.items():
    graph = pairs[file]
    early = {i for i in graph if sum(t < k-4 for t in minutes[file, i]) >= 2}
    least = min(count(graph, early, group) for group in combinations(graph, n))
    if least:
        forced[file, k] = least
        by_day[file.split(".")[1][:8]] += least
        files.add(file)
print(sum(forced.values()), "of", sum(issues.values()), "at", len(forced), "times in", len(files), "files")
print(sorted(by_day.items()))
PY
```

Expected output

```text
32 of 432 at 18 times in 5 files
[('20180910', 20), ('20181006', 12)]
```

27 December 2026 · @rocketmandrey with OpenAI Codex. [Original
study](https://github.com/DenisSergeevitch/whales2human/pull/1522)
and tables by @abarsegov. [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive),
UNH and JASCO Applied Sciences, 2020, NOAA NCEI. Same Blake Escarpment
recordings. The original check under plan e8dd3971d enumerated
possible recent contributors. It gave the same minimum. This counts
forecast rows. The number of individual whales is unknown.

For the reconstruction mentioned on the result page, see the
[missing earlier files](../../theories/current/turn-forecast.md)
identified by @weals-theater. The threshold is in commit 564726b06
and the interval over runs of consecutive dates in f64a91721.
