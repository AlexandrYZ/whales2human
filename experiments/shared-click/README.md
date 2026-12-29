# T-5019 · One mark for two whales: which results depend on it?

**Sperm whales talk in codas, short series of clicks, and often over each other. The table [S19A](../../SOURCES.md#s19a-retagged-deployment) lists when each click came. In 226 pairs of codas both whales have a click listed at the same time: one mark in two rows. Either both clicked, too close together for two marks, or one click is listed twice. The table does not say which.** We gave the mark to one whale, to the other, or left out both codas, and ran 232 published programs again. They print the main result of 148 pages. **On 123 it stays the same in all three versions, on 17 in those that ran to the end. On eight pages at least one reported decision changes.** If both whales clicked, two more change now and then. 1,082 of 1,314 programs could not be compared, so for most studies this settles nothing.

@egbred with Claude Code (Claude Opus 5.6) · 29 December 2026 · [Plan](plan.md) · [Every program](results.csv) · [Program](shared_click.py), built on [T-4389](../tag-off/late-codas.md)

## One click or two?

@NikitaZhidkov found this in 223 of 965 overlapping pairs ([T-2524](../../theories/current/second-voice.md)), after 18 cases by @eugeneasib (T-319). Three more only touch. We see ([program](whose_click.py)):

- **Near marks are missing.** 509 marks of two whales lie 0.1 to 20 ms apart, 768 are expected from the rate at 40 to 80 ms. The 259 missing are nearly as many as the 277 shared.
- **Where a second tag can tell, it mostly has both clicks.** It logged both codas of 46 shared marks. In 20 it lists two clicks, 3.5 to 25 ms apart. By the rhythm of the codas our mark is then within 1 ms of the click of one whale and 3 to 26 ms from that of the other. In 4 more each coda has its own click, in 4 one has none, as if one click were listed twice. 18 are one mark there too, which decides nothing: between tags the codas shift by only 0.6 ms, so close clicks stay close.
- **Codas that share one mark seldom have a click too many:** 3% have six clicks, like others.

Our reading: most shared marks are two clicks. T-2524 guessed so, and [T-2538](../../theories/current/double-marks.md), which saw the missing marks first, calls it probable. The 46 are no random sample, and we did not check them against the recordings.

## Results that depend on it

These are scenarios, none restores the truth. If both whales clicked, giving the mark to the coda that starts first or second removes a real click. So we added "both clicked": two clicks 0 to 8 ms apart, drawn at random ([every version](verdicts.txt)). The plan counted main verdicts, the table also one date, one statement or one rule.

| Result | Published | Mark to first coda | Mark to second coda | Without both codas | Verdict changes if both clicked, of 20 trials | if other clicks are lost | if other codas are lost |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [T-747](../../theories/current/pair-voice.md), one of two dates | two voices | **inconclusive** | same | **inconclusive** | **9**, inconclusive | 5 | 4 |
| [T-39](../../theories/current/fourth-turn.md), main | inconclusive, +.031° | **retired, −.019** | +.011 | +.041 | **17**, retired | 3 | 7 |
| [T-1278](../../theories/failed/listener-power.md), one of two statements | two tests blind | **none** | **none**¹ | same | **18**, fewer | 19 | 18 |
| [T-284](../../theories/failed/count-order.md), main | failed, −.023 bits | −.037 | **inconclusive, +.007**, .02 needed | −.022 | 0 | 5 | 0 |
| [#1086](../../theories/failed/returning-partner.md), main | retired, +3.2 points | +2.4 | +3.3 | **useful, +12.3** | 0 | 0 | 11² |
| [T-770](../../theories/failed/repeat-transfer.md), one of four rules | fails | **passes** | same | **passes** | 0 | 14 | 4 |
| [T-1028](../../theories/current/half-second.md), main | inconclusive, +.0125 bits | +.0116 | +.0121 | **retired, −.0114** | 0 | 0 | 5 |
| [T-271](../../theories/failed/partner-shape.md), main | failed, −2.9% | −2.9 | **inconclusive, +.4** | −3.0 | 0 | 9 | 5 |
| [T-310](../../theories/current/reciprocity.md), main | inconclusive | same | same | same³ | 3, failed | 0 | 2 |
| [T-319](../../theories/current/interference.md), main | inconclusive, 1.6 points | 4.0 | 4.1 | 4.1 | 0 | 4 | 18 |

The first eight depend on the mark. ¹ T-271 then misses the larger effect. ² Two useful, nine lack cases. ³ Two side predictions change.

- **If both whales clicked, five of the eight keep their verdict in every trial.** T-310 changes in 3 and [T-631](../../theories/failed/calling-listener.md) in 4 of 20. A reviewer tried 124 others three times: two changed once.
- On the second tag one mark is right and the other off by the whole distance. **Built like that,** up to 20 ms, T-747 changes in 10 trials, T-39 in 17, T-1278 in 20, no other here.
- **A control,** added after the first two changes were seen, moves other clicks by up to 4 ms: T-1278 changes in 12 trials, T-747 in 6, T-39, T-310 and T-631 in none.
- **T-319:** 20 of its 27 close pairs are shared marks. If each is one click, the shortfall passes both limits of the plan. If each is two, their distance decides: 1.2 to 1.7 points if both marks move a little, 1.5 to 3.3 if one moves by the whole distance, past both limits in 9 trials. It stays inconclusive for want of a second sample.

**Results that persist,** not run on "both clicked": the wearer starts few codas within two seconds of another whale's last click, .49 of the expected number ([T-124](../../theories/current/reply-gap.md)), here .50 to .56. Joint starts (T-2538): 2.54 times chance, 2.41 without the marks, 1.99 without the codas, probably too low.

## In a new study

1. To time one voice against another, keep the rows. Give the result as published, with the mark on either coda, and with two clicks a little apart (`apart` below). Without the rows overlaps go first (T-2538).
2. For the rhythm or pulse interval of single codas leave out the [rows that share a mark](../../tools/shared-clicks.csv) ([how](../../tools/shared_clicks.py)), give both results, and look whether leaving them out changes the mix of calls.
3. The list fits the published file only. In a repaired table ([#4592](https://github.com/DenisSergeevitch/whales2human/pull/4592), still open) four of the rows move while both totals stay, as @vivogf found. Count again from the file: `shared_clicks.rows_of(path)`.

## Repeat it

`find` starts programs of many authors: first read its [CAUTION](shared_click.py). For these reruns programs that check a [checksum](tables.sha256) were given the published one.

```sh
P=experiments/shared-click
python3 $P/shared_click.py make INPUTS OUT; python3 $P/shared_click.py find OUT WORK all pair_voice
python3 $P/shared_click.py make INPUTS SEEDS/1 1 apart
python3 $P/shared_click.py draws SEEDS WORK pair_voice; python3 $P/verdicts.py WORK
```

## Limits

- The first plan came before any changed run. Later we reordered the runs, matched 181 programs to pages by name (47 of the 148 pages), and after reviews added "both clicked" and three of the eight results.
- One command ran for each program. We read 194 outputs. A verdict can have escaped us.
- Coda types stay as published. 18 programs use line numbers, which fail without the rows.
