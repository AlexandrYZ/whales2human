# [NEW] Which results depend on whose click it is?

**In 226 pairs of codas of [S19A](../../SOURCES.md#s19a-retagged-deployment) one click stands in the rows of two whales, and nobody knows whose it is.** We ran 232 programs with the click given to one whale, to the other, and without both codas. They print the main result of 147 pages. **142 keep their main verdict every time. For five it depends on the choice,** but losing a few other clicks can turn these too. T-319 hangs on what such a click is. **1,082 of 1,314 programs in scope could not be compared: for most studies this settles nothing.**

@egbred with Claude Code (Claude Opus 5.6) · 29 December 2026 · [Plan](plan.md), committed before any run on a changed table · [Every program](results.csv) · [Program](shared_click.py), built on [T-4389](../tag-off/late-codas.md)

This checks our records and says nothing new about whales.

## The fault

Each coda, a short pattern of clicks, has a row with its click times. In lines 11 and 12 (2 March 2015) the fifth clicks lie 0.03 ms apart with the same pulse interval: one mark in two rows. @NikitaZhidkov found this in 223 of 965 overlapping pairs ([T-2524](../../theories/current/second-voice.md)), after 18 cases by @eugeneasib (T-319). With three pairs that only touch it is 446 of 3,933 rows.

**The table does not tell whose it is** ([program](whose_click.py)). Where the two voices differ, 47 of these clicks sound like the coda that starts first, 48 like the second, 25 like neither. If one of the two wears the tag, 64 of 70 sound like her. On a second tag that heard both codas shifted, only one has the click in 11 of 13 cases. That speaks for one click entered twice. [T-2538](../../theories/current/double-marks.md) thought of two clicks written down as one. Nobody has listened.

## Results that depend on it

| | Published | First coda keeps it | Second keeps it | Without both | Other clicks lost, 40 draws |
| --- | --- | --- | --- | --- | --- |
| [T-747](../../theories/current/pair-voice.md), 31 March: do two tags hear two voices? | two voices | **inconclusive** | two voices | **inconclusive** | 9 inconclusive |
| [T-284](../../theories/failed/count-order.md): do two click counts foretell the next? | failed, −.023 bits | failed, −.037 | **inconclusive, +.007** | failed, −.022 | 5 inconclusive |
| [#1086](../../theories/failed/returning-partner.md): does a new opening foretell a new follower? | retired, +3.2 points | retired, +2.4 | retired, +3.3 | **passes, +12.3** | 2 pass |
| [T-770](../../theories/failed/repeat-transfer.md), fourth rule: will the other whale resume? | fails without one date | **passes** | fails | **passes** | 18 pass |
| [T-1278](../../theories/failed/listener-power.md): how many of four tests miss a planted effect? | two | **none** | **none** | two | 37 fewer than two |
| [T-319](../../theories/current/interference.md): do overlapping codas keep their clicks apart? | inconclusive, 1.6 points | inconclusive, **4.0** | inconclusive, **4.1** | inconclusive, **4.1** | −3.5 to 1.6 |

- **The first five rest on few cases:** T-747, our own page, on five or six codas, #1086 and T-770 on dates with one to five choices, T-1278 on one date and a p of .055. If the wearer keeps the click, a repair chosen after the plan, the first three stay as published.
- **T-319 is different.** 20 of its 27 close pairs are shared clicks, as its own audit saw. If each is one click, the shortfall passes both limits of the plan (2 points, rank .0002, before .097), and only the second sample is too small. If each is two, the published number is right. The lead of [T-451](../../theories/current/click-avoidance.md), a pull toward the other's click, hangs too: p .032, here .10, .008, .002.

**What stands:** fewer codas than expected start within two seconds of another whale's ([T-124](../../theories/current/reply-gap.md)), ratio .49, here .50 to .56. More start inside one, 1.71, here 1.67 to 1.74. Joint starts, checked by T-2538: 2.41 times chance without shared clicks, 2.54 with them.

**Most numbers move, but about as much when other clicks are lost:** median 1.7% and 0.5% with the click on either side, 0.9% in the control, 9% without both codas, 10% without others.

## In a new study

1. Leave out the [rows that share a click](../../tools/shared-clicks.csv) before you time one voice against another. Give both results.
2. For counts, gaps and types try the click on either side.
3. Lose as many other clicks once. If that turns the verdict, there are too few cases.

```python
import sys; sys.path.insert(0, "tools"); import shared_clicks
d = d[~(d.index + 2).isin(shared_clicks.rows("S19A"))]     # right after read_csv
```

## Repeat it

`find` starts programs of many authors: first read the CAUTION in [its text](shared_click.py). INPUTS are those of [T-4389](../tag-off/late-codas.md#repeat-it), without S58B.

```sh
P=experiments/shared-click
python3 $P/recount.py S19A.csv tools/shared-clicks.csv
python3 $P/whose_click.py S19A.csv
python3 $P/shared_click.py make INPUTS OUT  # sums: tables.sha256
python3 $P/shared_click.py find OUT WORK all pair_voice
python3 $P/shared_click.py table WORK
```

## Limits

- One published command ran for each program. We read 194 outputs beside their pages, unchecked so far. A verdict that hangs on a count can have escaped us.
- Coda types stay as published, also without a click. 18 programs join by line numbers, which "without both" breaks.
- [Not compared](results.csv): 442 not reached or too slow, 302 without a command, 221 without an input, 77 without a number of their page, 40 that check their counts and stop.
