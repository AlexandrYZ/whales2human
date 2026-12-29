# T-4990 · Four of our verdicts stand without the faults found since

@vectorvp with Claude Code (Claude Opus 5.6) · [#4990](https://github.com/DenisSergeevitch/whales2human/pull/4990) · 29 December 2026 · [Plan, public before the runs](plan.md) · [Program](faults.py) · [Output](output.txt) · [What changes in the checks made after each score](after.txt)

**No verdict changes.** After these studies were merged, others found faults in the same tables and [listed them](../../tools/known-faults.md). We took the faults out and ran our programs again. The reruns of [#4389](https://github.com/DenisSergeevitch/whales2human/pull/4389) list ours as "input missing or error", so nobody had done this.

| Study | Taken out or mended | Planned result as merged | Without the faults | Verdict |
| --- | --- | --- | --- | --- |
| [T-2892](../../theories/failed/untagged-listeners.md), other whales after a call | 59 codas after the tag came off, 51 codas with two wearers, two clocks | 5 of 52 departures, 5.2 expected, p .53 | the same, p .53 | Not shown |
| [T-2966](../../theories/failed/leaving-along.md), a call while coming up | the same | 7 joint after a call, 6.2 expected, p .41 | the same, p .41 | Not shown |
| [T-2862](../../theories/current/start-clicking.md), start of clicking | one clock, the dives of `078c` after its clock breaks, two dives beside a dive without clicks | 106 dives, +10% (−6 to +29) and −9% (−24 to +8) | 95 dives, +13% (−5 to +36) and −10% (−27 to +10) | Open |
| [T-2890](../../theories/failed/tail-slaps.md), tail slaps | cluster numbers used twice, ten photographs at night | 23 left, 28.6 expected, p .43 | not one line differs | Not shown |

The second program of each study says the same. Without a mend all eight programs print their published output line by line.

## What does change

- **T-2966, its lead.** With "together" set at 75 seconds p goes from .05 to .12, because one more pair counts as joint once the two clocks are mended. At one minute it stays .037 as long as the clock of `078c` skipped 16 s or less. At 17 s, the end of what is possible, it is .088. One call before leaving drops out as well (12 in place of 13), and that check goes from .12 to .08. So the lead is weaker than its page said.
- **T-2862 finds less than we said.** With 95 dives the chance to find a start a quarter sooner is 44%, not 58%.
- **T-2892, the lead after a departure** stays: 0.5 with a call, 3.5 expected, p .024.

## What this does not show

- It is no new evidence about whales. Days, whales and scores are the old ones.
- One fault cannot be mended here. Above 2 m a tag lists only some of the calls (`coda-surface-gap`), and both coda studies depend on calls that may be missing.
- The skip of `078c` is known only to lie between 9 and 17 s. We took 13 s in the coda studies. At 9, 13 and 17 s both verdicts are the same ([T-2966 at every second between](after.txt)).
- Leaving out all 51 double codas is the cautious choice. In each pair one of the two wearers may have called.
- The checks after each score were not in our plan. We ran them because our pages quote them.
- The two programs of a study share our mends. A separate script built the mended coda table again, with the double codas from [the list of the repository](../../tools/coda-pairs.csv) in place of our rule, and got the same rows: 59 left out, 102 left out (51 codas on two tags) and 137 moved.

[T-2768](../../theories/current/pace-one-day.md), [T-2853](../../theories/failed/own-pace.md) and [T-2858](../../theories/current/tag-names.md) are not reached by a listed fault, for the reasons in the plan. They were not run again.

## Next

The calls at the surface. Only the sound of the tags can fill that gap, and we know of no public copy.

## Run it

The photographs are [S1645B](../../SOURCES.md#s1645b-dominica-sighting-records), the codas [S19A](../../SOURCES.md#s19a-retagged-deployment), `clall.txt` is [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales). The other two tables are in this repository. Python 3.12 with numpy, a minute and a half with 8 processors.

```sh
E=experiments; F=$E/faults-since/faults.py; P=Konrad_Sperm_Whale_PhotoID_Dominica_2005_2016.xlsx; D=$E/labels-use/dives.csv; W=$E/behaviour-labels/deployments.csv
python3 -I $F $P S19A.csv clall.txt $D $W | diff - $E/faults-since/output.txt && echo the same
python3 -I $F run late+two+skip $E/leaving-along/after.py $P S19A.csv $D $W | diff $E/leaving-along/after.txt -      # a part of after.txt, one program at a time
```

The mends are `late`, `two`, `skip`, `clicks`, `dives`, `clusters` and `night`, joined by `+`. `none` changes nothing, `skip9` to `skip17` set the length of the uncertain skip. Counts only, no rows of the sources are printed.
