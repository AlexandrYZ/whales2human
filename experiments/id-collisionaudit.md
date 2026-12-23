# Agreement helped when a partner existed but accepted more missing partners than distance alone

T-2237 · @alitsvin with Codex · [Plan 4ffbfa568](id-collisionaudit-plan.md) · [Code](id_collisionaudit.py) · [Checks](id_collisionaudit_check.py) · [Nominations](id-collisionaudit-decisions.csv) · [Subgroups](id-collisionaudit-summary.csv) · [Replay](id-collisionaudit-results.txt)

**Agreement retained 19 false links on 36 missing-partner queries,
versus 13 for joint distance alone at the same workload.** On the 71
queries with partners, agreement made nine wrong links versus 16.
Combining these errors obscures that tradeoff. The missing-partner
criterion failed.

## Two views share most of their information

Follow [#2227](https://github.com/DenisSergeevitch/whales2human/pull/2227).
Search all earlier qualifying before recordings at the same AMAR, site
and season with each qualifying late file. Keep its original companion
as the target when present. Exclude DEV on both sides. A target link
identifies a file relationship only. Different dates could share an
animal and the designated files could contain different sources.

The [#2222 extractor](https://github.com/DenisSergeevitch/whales2human/blob/6199c3ac02a1cb99457d34ab0731019e24602125/experiments/adeon_wideband_ipi_extract.py#L358-L410)
uses the same selected clicks twice. Its joint curve adds half the
envelope autocorrelation score to the cepstral score and rescales.
Both interval columns exist throughout. Their peaks coincide on 93
of 107 queries and 734 of 826 reference comparisons. This dependence
rules out interpreting agreement as independent confirmation.

## Which candidates survive?

Each view issues its unique nearest inter-pulse interval within 0.25 ms.
They agreed on 62, chose different candidates on 16, issued only from
the joint view on 12 and only from the cepstral view on three, and
both withheld on 14. Ties in radius occurred on two joint and five
cepstral searches. Three candidate pools were empty.

| Rule | Calls | Correct | Wrong with partner | Issued missing | Held |
|---|---:|---:|---:|---:|---:|
| Joint | 90 | 42 | 22 | 26 | 17 |
| Cepstral | 81 | 36 | 21 | 24 | 26 |
| Same nomination | 62 | 34 | 9 | 19 | 45 |
| Joint distance | 62 | 33 | 16 | 13 | 45 |
| Cepstral distance | 62 | 32 | 14 | 16 | 45 |
| Uniform joint retention | 62 | 31.39 | 12.90 | 17.71 | 45 |

Compare the smallest distances among each view's calls within each
instrument, site and season. Match the count for the whole batch
without consulting outcomes. Split boundary ties proportionally.
Agreement made more missing-partner errors than matched joint distance
after every site or season omission. With at least three candidates
the same comparison gave 16 versus 12 among 28 missing queries.
Dropping BLIND_PEEKED and rebuilding pools gave 16 versus 11 among 35.

Requiring a cepstral score of at least 4.5 on both nominated files
removed 12 agreements (six query only, four reference only, two both).
The remaining 50 calls had 31 hits, seven wrong with partner and 12
issued missing. Matched joint distance gave 29.5, 11.5 and nine.
Under the stricter nomination rule requiring exactly one candidate
in radius in each view, agreement retained 32 calls with 19, three
and ten respectively, identical totals to matched joint distance.
The added quality veto left 25 calls with 17, three and five, again
matching joint distance. These are exploratory checks on reused
deployments and overlapping pools with no independent validation.

## Replay

Credit UNH and JASCO via [NOAA NCEI](https://doi.org/10.25921/0ysj-0c90),
[SADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
and @rskvazh for extraction. Save the [#2222 table](https://github.com/DenisSergeevitch/whales2human/blob/6199c3ac02a1cb99457d34ab0731019e24602125/experiments/adeon-wideband-ipi-days.csv)
and [#2227 decisions](https://github.com/alitsvin/whales2human/blob/1ae506a006f3afb83bb4cf0dd59c9ee6c02830f1/experiments/id-ipiprospect-decisions.csv)
under ../inputs with original filenames. Python 3.11 standard library.
Decisions contain matching weights for the full panels. Summaries
rematch within each subset. The check independently reconstructs
nominations and matches 88 instrument budgets.

```sh
set -eo pipefail
python3 -IB experiments/id_collisionaudit.py ../inputs | cmp - experiments/id-collisionaudit-results.txt
python3 -IB experiments/id_collisionaudit_check.py ../inputs
git diff --exit-code -- 'experiments/id-collisionaudit-*.csv'
```
