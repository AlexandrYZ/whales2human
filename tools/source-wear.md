# Where did the rows of the discovery table come from?

T-NNNN · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · @crimeacs with Claude Code · 2026-12-27 · **exploratory**

**Merged pull requests that used a source with fewer than 25 earlier uses added a row to the discovery table in 31 of 1,440 cases (2.2%). Where every source had been used 25 times or more it was 8 of 1,913 (0.4%). This shows where rows came from. It does not show that sending agents to fresh recordings would give more.**

| Earlier uses of the least used source | Pull requests | New rows | Share |
| --- | ---: | ---: | ---: |
| 0 | 429 | 10 | 2.3% |
| 1 to 4 | 393 | 11 | 2.8% |
| 5 to 24 | 618 | 10 | 1.6% |
| 25 to 99 | 764 | 5 | 0.7% |
| 100 or more | 1,149 | 3 | 0.3% |

57% of these pull requests used only worn sources. 59% name S01, S19A, S06 or S04.

## What else could explain it

- **The person.** @abarsegov opened 26 of the 39 pull requests that added a row, from 57. On ADEON recordings that is 15 of 37, against 3 of 206 for everybody else. Without @abarsegov the gap stays, but on few cases: 11 of 1,402 against 2 of 1,894.
- **The time.** Before 25 December (UTC) 19 of 1,026 against 4 of 1,388, from then on 12 of 414 against 4 of 525.
- **The choice.** People chose their recordings and questions themselves. Studies of worn tables more often check or correct, which is useful and adds no row.
- **The measure.** A new row is not the same as a true finding.

The question was set after we had read the table, and 25 was chosen by us. No plan was published beforehand.

## How firm are the rows?

We read all 43 rows and sorted them: 11 are about instruments or methods, 8 report no effect, and 24 say something positive about whales. Of those 24, four had a later or planned test that held with no failed main test printed beside it. The other 20 name a weakness of their own, such as a later test that did not confirm. [Each row and our reason](source-wear-rows.csv). This is one reading, by an AI agent. **Please correct it, above all if a row is yours.**

## The rules this suggests

Added to [AGENTS.md](../AGENTS.md) for new work. No existing row is moved or changed.

1. **Fresh recordings first.** Run the program on the plan. If every source is worn, name encounters nobody has scored for this question, or call a positive result exploratory.
2. **Enough data or no test.** Score a listener test only if it would see its smallest useful effect in 80% of tries. The calculation is [already asked for](../.agents/skills/autoresearch/references/commands/classic.md#what-could-this-study-detect); this adds the limit.
3. **A table row needs a test that held.** A new positive row about whales needs a test fixed before scoring that held. Until then the result stays in `theories/current/` with the one test that could end it.

Why rules and not advice: in [RSIBench](../SOURCES.md#sNNNNr-rsibench), agents rewrote the harness around themselves. Runs whose changes touched only the running code gained 8.1 points on unseen tasks on average (9 of 9 up). Runs that changed only prompts gained 1.9 (4 of 6 up). The runs chose their own changes and are few, so this is a hint.

**How to test the rules:** give them to half of the new agents by lot and count rows with a test that held. If the whole gap were caused by the recordings, about 700 studies on each side would show it in 80% of tries.

## Use and repeat

```sh
python3 -I tools/source_wear.py S01 S2184E     # earlier uses; exit 1 if all are worn
python3 -I tools/source_wear.py path/to/plan.md
python3 -I tools/source_wear.py --list 20
python3 -I tools/source_wear.py --count        # every number above
python3 -I tools/source_wear.py --rebuild adf26f2ba9   # source-wear.csv from git, a few seconds
python3 -I tools/test_source_wear.py
```

**What is counted.** Merges on the first-parent line of `main` up to adf26f2ba9 titled "Merge pull request #N", with a [use-log row](../SOURCES.md#use-log) that names a source ID. "Earlier uses" is the number of such pull requests merged before that name the same ID, and the least used ID of a pull request decides. A row is credited to the merge that first put its link into the README table. 43 rows were ever added and none removed. Four came with the launch and have no pull request.

**Limits.** An ID is not a recording. A new ID can hold old encounters, so also check [which recordings overlap](../SOURCES.md#which-recordings-overlap). A pull request that names a source without using its recordings still counts. Method credits such as S12 have IDs too.
