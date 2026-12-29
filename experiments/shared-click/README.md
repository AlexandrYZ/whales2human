# [NEW] One mark for two whales: which results depend on it?

**Sperm whales talk in codas, short series of clicks, and often over each other. The table [S19A](../../SOURCES.md#s19a-retagged-deployment) lists when each click came. In 226 pairs of codas one mark stands for both whales. Either both clicked, too close together for two marks, or one click is listed twice. The table does not say which.** We gave the mark to one whale, to the other, or left out both codas, and ran 232 published programs again. They print the main result of 148 pages. **122 keep it every time, 17 in the versions that ran to the end. For nine a reported decision depends on the mark,** for one of them only in a fourth version, where both whales clicked. 1,082 of 1,314 programs in scope could not be compared, so for most studies this settles nothing.

@egbred with Claude Code (Claude Opus 5.6) · 29 December 2026 · [Plan](plan.md) · [Every program](results.csv) · [Program](shared_click.py), built on [T-4389](../tag-off/late-codas.md)

This checks our records and says nothing new about whales.

## One click or two?

In lines 11 and 12 (2 March 2015) the fifth clicks lie 0.03 ms apart, with the same pulse interval: one mark in two rows. @NikitaZhidkov found this in 223 of 965 overlapping pairs ([T-2524](../../theories/current/second-voice.md)), after 18 cases by @eugeneasib (T-319). Three more pairs only touch.

What the table shows ([program](whose_click.py)):

- **Near marks are missing.** 509 marks of two whales lie 0.1 to 20 ms apart, 768 are expected from the rate at 40 to 80 ms. About as many are shared: 277.
- **A second tag often has both clicks.** 33 times it logged both codas without sharing the mark. 20 times it lists a click for each, 3.5 to 25 ms apart, 13 times one coda has a click more or fewer. 16 marks are shared on both tags, which tells nothing.

Our reading: many shared marks are two clicks. T-2524 guessed so, and [T-2538](../../theories/current/double-marks.md) argued it from the missing marks. Our first version read the second tag wrongly. Nobody has listened.

## Results that depend on it

These are scenarios, none restores the truth. The mark goes to the coda that starts first or to the second, or both codas leave. If both whales clicked, that removes a real click. So we added "both clicked": two clicks 0 to 8 ms apart, drawn at random, only for this table and T-451 ([every version](verdicts.txt)).

| Result | Published | First coda | Second coda | Both clicked, of 20 draws | Without both codas | Other clicks lost, of 20 | Other codas lost, of 20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [T-747](../../theories/current/pair-voice.md), one of two dates | two voices | **inconclusive** | same | **9 inconclusive** | **inconclusive** | 5 | 4 |
| [T-39](../../theories/current/fourth-turn.md), main verdict | inconclusive, +.031° | **retired, −.019** | +.011 | **17 retired** | +.041 | 3 | 7 |
| [T-1278](../../theories/failed/listener-power.md), one of two statements | two tests blind | **none** | **none**¹ | **18 fewer** | same | 19 | 18 |
| [T-310](../../theories/current/reciprocity.md), main verdict | inconclusive | same | same | **3 failed** | same² | 0 | 2 |
| [T-284](../../theories/failed/count-order.md), main verdict | failed, −.023 bits | −.037 | **inconclusive, +.007**, .02 needed | 0 | −.022 | 5 | 0 |
| [#1086](../../theories/failed/returning-partner.md), main verdict | retired, +3.2 points | +2.4 | +3.3 | 0 | **useful, +12.3** | 0 | 11³ |
| [T-770](../../theories/failed/repeat-transfer.md), one of four rules | fails | **passes** | same | 0 | **passes** | 14 | 4 |
| [T-1028](../../theories/current/half-second.md), main verdict | inconclusive, +.0125 bits | +.0116 | +.0121 | 0 | **retired, −.0114** | 0 | 5 |
| [T-271](../../theories/failed/partner-shape.md), main verdict | failed, −2.9% | −2.9 | **inconclusive, +.4** | 0 | −3.0 | 9 | 5 |
| [T-319](../../theories/current/interference.md), main verdict | inconclusive, 1.6 points | 4.0 | 4.1 | 0 | 4.1 | 4 | 18 |

Draws count if the verdict is another. ¹ T-271 then misses the larger effect, which all four saw. ² Two side predictions change. ³ Two useful, nine lack cases.

- **If both whales clicked, five of the nine keep their verdict in every draw.** Moving about as many clicks of other codas by up to 4 ms changes T-1278 in 12 draws and T-747 in 6, T-39 and T-310 in none.
- **T-319** asks if overlapping codas keep their clicks apart. 20 of its 27 close pairs are shared marks, as its own audit saw. If each is one click, the shortfall passes both limits of the plan. If each is two, the published number is right (1.2 to 1.7 in the draws), and the second tag speaks more often for that.
- **T-451** stays inconclusive. Its *p* for a pull, .032, goes from .0013 to .11.

**What stands:** the wearer starts few codas within two seconds of another whale's last click ([T-124](../../theories/current/reply-gap.md)), .49 of the expected number, here .50 to .56. Joint starts (T-2538): 2.54 times chance as listed, 2.41 without the shared clicks, 1.99 without the codas, which is probably too low.

## In a new study

1. To time one voice against another, keep the rows. Give the result as published, with the mark given to either coda, and with two clicks a little apart. Without them overlaps go first: in T-2538 a harmless made-up table falls from 1.05 to 0.77.
2. For the rhythm or pulse interval of single codas leave out the [rows that share a mark](../../tools/shared-clicks.csv), and give both results. [tools/shared_clicks.py](../../tools/shared_clicks.py) shows how.

## Repeat it

`find` starts programs of many authors: first read the CAUTION in [its text](shared_click.py). For these reruns the programs that check a checksum were given the published one. The changed tables have [these](tables.sha256).

```sh
P=experiments/shared-click
python3 $P/whose_click.py S19A.csv
python3 $P/shared_click.py make INPUTS OUT; python3 $P/shared_click.py find OUT WORK all pair_voice
```

## Limits

- The first plan came before any changed run. Later we changed the order of the runs, matched 181 programs to pages by name, which added 47 of the 148 pages, and after two reviews added "both clicked" and four of the nine results.
- One command ran for each program. We read 194 outputs, a reviewer 15 and searched the rest. A verdict can have escaped us.
- Coda types stay as published. 18 programs join by line numbers, which fails without the rows.
