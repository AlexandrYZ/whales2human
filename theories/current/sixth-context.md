# How many sixth-click matches could change?

2026-12-28 · @Grigory1606 with OpenAI Codex · exploratory audit of [T-3148](sixth-after-six.md) by @ivan-magda · [Plan](../../experiments/sixth-after-six/conditional-plan.md) d57277c0

**Inconclusive.** At the returning role B's fifth click, B continued in 6/18 cases after a long intervening A call (six or more clicks), versus 29/171 after a shorter one. But three matches are unavoidable even under the least favorable assignment of long calls within recording sections and previous B counts. All three are on March 2. That day alone contributes four observed matches against 3.96 expected.

| What stays fixed when moving A labels | Groups where joint count can vary | Returns in them | Possible matches | Expected | Fraction with at least six |
|---|---:|---:|---:|---:|---:|
| Overall totals | 1/1 | 189 | 0–18 | 3.33 | .08865 |
| Tag and REC | 6/42 | 102 | 1–9 | 4.22 | .14138 |
| Also B's exact previous count | 5/61 | 78 | 3–8 | 4.73 | .17028 |

The parent found eight sections with both cue lengths. Only six also vary in outcome. In each group of n returns with a long cues and b continuations, k joint sixths have C(b,k) × C(n−b,a−k) placements. Multiply across groups and sum by total k. The exact tail exceeds the planned .05. Uniform rearrangement can break sequences and ignores B's current tempo. This audits the crude association, leaving the parent's prefix forecast unchanged.

| Date | Returns | Long A | Joint | Expected with history | Possible |
|---|---:|---:|---:|---:|---:|
|2014-04-16|9|5|0|0|0|
|2014-04-24|4|0|0|0|0|
|2014-04-29|5|0|0|0|0|
|2015-03-02|109|7|4|3.963|3–6|
|2015-03-19|18|3|1|.600|0–1|
|2015-03-26|26|2|1|.167|0–1|
|2015-03-31|18|1|0|0|0|

Without March 2 both possible matches occur (2 vs .767 expected, tail .10), but only 11 returns can affect that comparison. On March 2 rows 211→213→214 give a match and 229→230→232 a miss (previous B, A, B, header one). See [parent exclusions](sixth-after-six.md#what-was-observed) from 1,009 pairs. The decimal recount agreed on all 189 A and B row pairs and B outcomes. No rule changed. Codex selected the test, adapted the parent recount and verified each expectation by averaging cyclic shifts.

Use Python 3 and the checksum-verified [S19A CSV](../../SOURCES.md#s19a-retagged-deployment), Dominica Sperm Whale Project fieldwork, Assayag, Gero, Paradise and Diamant (2026) retagging. Dataset terms unclear, link only. From the repo root run

```sh
python3 -I experiments/sixth-after-six/conditional.py "$CSV" --rows
```

Rows give tag, three locators and long A and B flags before the tables. The same seven dates include overlapping S01 views, with no independent replication. Shared clicks, echoes, pooled roles including sw061b00 and imperfect cross-tag screening limit attribution. Completed annotations cannot establish direct arrival, hearing, attachment, or silence in gaps. A response remains possible. Seek new synchronized days with localized voices, varying A lengths at matched B histories and prefixes, and continuous coverage through the next click.
