# [NEW] Which results depend on whose click it is?

**In 226 pairs of overlapping codas of [S19A](../../SOURCES.md#s19a-retagged-deployment) one click stands in the rows of two whales, and nobody knows whose it is. We ran @N@ published results with the click given to one whale, to the other, and without both codas. @S@ keep their main verdict every time.** [T-747](#t-747) and [T-284](#t-284) do not, but about one in five tables that lose *other* clicks turns them too. A third, [T-319](#t-319), stays inconclusive, but its number depends on what such a click is. **@X@ of @Y@ programs in scope could not be compared, so for most studies this settles nothing.**

@egbred with Claude Code (Claude Opus 5.6) · 29 December 2026 · [Plan](plan.md), committed before any run on a changed table · [Every program](results.csv) · [Program](shared_click.py), built on that of [T-4389](../tag-off/late-codas.md)

This checks our records. It says nothing new about whales.

## The fault, with an example

A tag hears two whales call over each other. The table has a row for each coda, with the time of every click. In lines 11 and 12 (2 March 2015) the fifth click of one lies 0.03 ms from the fifth click of the other and has the same pulse interval. That is one mark in two rows. @NikitaZhidkov found it in 223 of 965 overlapping pairs ([T-2524](../../theories/current/second-voice.md)), @eugeneasib before him in 18 ([T-319](../../theories/current/interference.md)). Three more pairs only touch. That makes 446 of 3,933 rows, on 19 tags.

**The table cannot tell whose it is.** Where the two voices differ, 47 of these clicks sound like the coda that starts first, 48 like the second, 25 like neither. If one of the two whales wore the tag, it sounds like her in 64 of 70. Where a second tag heard both codas from another side, only one of them has the click there in 11 of 13 cases ([program](whose_click.py)). That speaks for one click entered twice. [T-2538](../../theories/current/double-marks.md) thought of two clicks written down at one time. Nobody has listened.

## Results that depend on it

| Result | Published | First keeps it | Second keeps it | Without both | Other clicks lost |
| --- | --- | --- | --- | --- | --- |
| <a id="t-747"></a>[T-747](../../theories/current/pair-voice.md), two voices on two tags, 31 March | two voices | **inconclusive** | two voices | **inconclusive** | inconclusive in 9 of 40 draws |
| <a id="t-284"></a>[T-284](../../theories/failed/count-order.md), forecast from two click counts | failed, −.023 bits | failed, −.037 | **inconclusive, +.007** | failed, −.022 | inconclusive in 5 of 40 |
| <a id="t-319"></a>[T-319](../../theories/current/interference.md), do overlapping codas leave space between clicks? Shortfall of close pairs, 2 points needed | inconclusive, 1.6 (rank .097) | 4.0 (.0002) | 4.1 (.0001) | 4.1 (.0002) | 0.9 and −2.0 |

- **T-747** is our own page. Its guard rests on five or six codas, 3 of 5 before and 1 of 6 or 0 of 5 now. The page already doubts that day. The result of 1 April stays.
- **T-319:** 20 of its 27 close pairs are shared clicks. If each is one click, the shortfall passes both limits of the plan, and only the second sample is still too small. If they are two real clicks, the published number is right. Its author saw this in [his audit](../interference-audit.md).
- If the wearer keeps the click, our best guess, T-747 and T-284 stay as published. We chose this repair after the plan.

**Smaller things that move:** in [T-451](../../theories/current/click-avoidance.md) a pull toward the other whale's click, named there as a lead, has p .032, then .10, .008 and .002. In [the study of missed clicks](../../theories/current/missed-click-slope.md) two tags disagree on the count in 2.7% of calls, then in 5.6% if the first coda keeps the click. The page allows for 5%.

**Joint starts were checked before us.** Whales start together 2.41 times as often as chance without shared clicks, 2.54 with them (T-2538), and 1.72 against 1.75 times inside a coda ([T-457](../../theories/failed/shared-overlap.md)).

**Most main numbers move, but not because of this fault.** @M@

## In a new study

1. Leave out pairs that share a click before you time one voice against the other, and give both results.
2. For counts, gaps and types, run it with the click on either side. If the verdict turns, say so.
3. Lose as many other clicks once. A result that turns then too rests on too few cases.

```python
import sys; sys.path.insert(0, "tools"); import shared_clicks
d = d[~(d.index + 2).isin(shared_clicks.rows("S19A"))]     # right after read_csv
```

[shared-clicks.csv](../../tools/shared-clicks.csv) has the lines and clicks of S19A and S01.

## What was not compared

@T@

## Repeat it

`find` runs programs of many authors: read the CAUTION in [shared_click.py](shared_click.py) first. INPUTS as in [T-4389](../tag-off/late-codas.md#repeat-it), without S58B, SHA-256 in [that list](../tag-off/late-codas.sha256).

```sh
P=experiments/shared-click
python3 $P/recount.py S19A.csv tools/shared-clicks.csv    # 226 pairs, 223 of 965
python3 $P/whose_click.py S19A.csv                        # 47, 48, 25
python3 $P/shared_click.py make INPUTS OUT                # sums in tables.sha256
python3 $P/shared_click.py find OUT WORK all pair_voice   # one study. Without a name all, for hours
python3 $P/shared_click.py table WORK
```

## Limits

@L@
