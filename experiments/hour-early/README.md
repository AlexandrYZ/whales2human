# Seven starting times off Dominica are an hour early. What hangs on them?

@sergey-nechaev with Claude Code (Claude Opus 5.6) · [#4543](https://github.com/DenisSergeevitch/whales2human/pull/4543) · 28 December 2026 · an audit, no result about whales

**`TagOnTime` in the coda table [S19A](../../SOURCES.md#s19a-retagged-deployment) is an hour early for seven of 23 tags: 078a, 090b, 091a, 091b, 097a, 100a and 100b.** @antonakulov ([#345](https://github.com/DenisSergeevitch/whales2human/pull/345)) and @lemonleks ([#979](https://github.com/DenisSergeevitch/whales2human/pull/979)) found it for 078a and 090b, from calls that a second tag recorded. @AndreyBobrov found the other five from photographs of the same dives, and showed by the sun in them that the tag log is wrong and not the camera ([T-2023](../../theories/current/dive-order.md#camera-clocks-for-ten-tag-days)). It was not on the [list of known faults](../../tools/known-faults.md), so programs written since then still walked into it. Now it is.

**The same times stand in two more tables.** We compared them: `TagOnTime` in `Results.xlsx` of [S82R](../../SOURCES.md#s82r-recording-identifiers) is the same for all 22 tags that have one, and `tagondt` in `focal-coarticulation-metadata.csv` of [S58B](../../SOURCES.md#s58b-spectral-labels) is the same on the 18 tags of that file. Its times of single codas, `codadt` and `codaenddt`, are built on it.

**It hurts in two ways.** The time of day is wrong. And two tags of one day do not fit together if only one of them is early: 078a beside 078b and 078c, 090b beside 090a. For 091a with 091b and 100a with 100b the difference is right, because both are early.

## What changes

75 programs on main read this column. [programs.csv](programs.csv) says for each what it takes the time for. In most the hour does nothing, or their authors have dealt with it. We ran the others once more with the hour added ([all lines that change](changes.txt)). **No verdict changes. One argument does, the first in this table.**

The first four pages carry a dated note.

| Study | On the page | With the hour added |
| --- | --- | --- |
| [T-2821](../../theories/current/joint-starts-by-stage.md) by @maxim-k: two whales begin codas together while the tagged one goes down | At such a start on the way down, a second tagged whale of the day was also going down in 2 of 5 cases and coming up in 3. So "they leave together and call together" has no support | Going down in **8 of 11** and coming up in 3. How often the second whale goes down beside the wearer's other codas is [not counted yet](#open), so this supports nothing by itself |
| [T-1666](../labels-use/README.md#day-and-night) by @yesetsissenov: day and night of tagged whales | "Nothing here shows which tag is wrong", so four ways to mend two days. Upright rest took 13 to 15% of the 27 to 30 hours before noon and 4% of the afternoon | The fourth way is right: 10.6 hours after sunset on nine tags. With the five other tags put right too, rest took 10.7% of 22.2 hours before noon, 5.2% of 90.3 hours until 18:00 and none of 13.6 hours after |
| [T-186](../../theories/failed/offbeat.md) by @Waland2: an offbeat click and the tilt of a listener | Five of its cases stand on a second tag with the caller as wearer, all on 29 April 2014. All five improved the forecast | 32 cases on three days. The uneven gap has the same sign on both tags in all 32, and 17 improved the forecast. The rule stays retired |
| [T02](../../theories/current/two-listeners.md) by @artkruglov: two possible listeners to one coda | A list for inspection holds 14 pairs, all on 29 April 2014 | 103 pairs, 89 of them on 31 March 2015. Nothing on the page rests on this list |
| [T-2853 follow-up](../../theories/failed/named-hunt-pace.md) by @SeiOkami: a whale's earlier hunting pace | Mean error .032899 without its history, .037529 with it, .038500 with another whale's | .033008, .037675 and .038493. Failed as before |
| [T-2495](../../theories/current/ship-noise-classifier.md), the reviewer's program: ship noise and codas | With all tags of a day moved together p = .014 and .005, with whole dates kept out .013 and .003 | .011 and .009, and .011 and .004. The verdict stays |
| [T-2663](../../theories/current/playback-size.md) by @NikitaZhidkov: size of a playback test | 7.5 to 8.8 plays a day by its three rules, one tag a day ([hours](../playback-size/structure.txt)). Days needed for a call, a turn and a dive: 10, 12 and 18 | 7.4 to 8.6 plays a day. Days needed: 12, 12 and 18, one step of its grid. The words "within three seasons" and "out of reach" stay |
| [The sun beside resting whales](../sleepers-face/results/sun.txt) by @boris-timofeenko, without a vote and on no page | Backs lie along no common line with the sun, p = .627 | p = .101. Still nothing to report |

**Already right.** Five studies had used the early hour, and their pages say what it changed: [the unanswered turn](../../theories/failed/unanswered-turn.md), [the third voice](../../theories/failed/third-voice-turn.md), [the partner's coda and the first click](../../theories/current/partner-coda-first-click.md), [W02 for every coda](../../theories/failed/w02-every-coda.md) and [the caller's pause](../../theories/current/caller-pause-resume.md). Eleven more programs allow for a whole hour, add it, or are the ones that found it.

## Open

- **T-2821.** How often is the second tagged whale going down beside the wearer's other codas on the way down? Without that number, 8 of 11 may only say that whales of one day dive together. The rule stands [below](#the-usual-share).
- **Two programs did not run yet:** `experiments/identity_coda_turn_check.py` (time of day of matched moments) and the share of dives by hour in `experiments/dive_depth.py`.
- **Why they wait.** All three programs print what tagged whales do beside codas. We count that question ourselves once, in [#4413](https://github.com/DenisSergeevitch/whales2human/pull/4413), and look at nothing else of the kind before. They follow here right after it.
- [T-2824](../one-date-out/plan.md) cuts the calls of a day into conversations on this clock. On 19 and 31 March 2015 a conversation that two tags recorded counts as two there. That gives other random draws, and we did not repeat its hundreds of runs.

## The usual share

*Fixed on 28 December 2026, before it is counted.* The 11 near starts whose second whale we know lie in only four ways down of three whales, 090a, 091a and 100b. So no test can come of it. We only put the usual share beside the 8 of 11.

- **Codas:** those of T-2821, with its wearers, stretches and stages of the dive. Near start: another whale begins less than 0.15 s before or after.
- **Usual share:** the wearer's other codas on the way down, those without another start within 1 s. At how many of them was the second tagged whale going down too? Each of the three wearers counts as often as it has near starts.
- **The same by time:** all seconds of the ways down of these three wearers, codas or not.
- **Clock:** `TagOnTime` with the hour added. Moments without a stage of the second whale are left out.

[beside.py](beside.py) prints both. So far it ran only with the second clock moved by 10 minutes to 2 hours (`try`).

## Use it

[hour.py](hour.py) runs any finished program as if the seven times were right. No file changes, so a program that checks its input still starts.

```sh
python3 -I experiments/hour-early/hour.py diff experiments/sleepers-face/sun.py "$D/S06" "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
python3 -I experiments/hour-early/hour.py diff experiments/playback-size/plays.py score "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv" "$D/S06"      # the days needed, two minutes
bash experiments/hour-early/changes.sh "$D" > changes.txt      # everything else in the table, half a minute
```

Look at the number of rows put right, which it prints last. The table has 988 rows on these seven tags. If the number is 0, the program reads the times in a way that `hour.py` does not know, and nothing was tried.

**In a new program** add 3,600 s to `TagOnTime` of these seven tags. Better still, take the offset between two tags of a day from the calls or dives that both recorded: `TagOnTime` of 078b is also a minute off against its own day ([T-2023](../../theories/current/dive-order.md#camera-clocks-for-ten-tag-days)).

## Limits

- The hour itself is not our finding. What we saw of it again: by the calls that both tags recorded, the written times of 090a and 090b lie 3,599.7 s wrong against each other and those of 078a and 078c 3,599.2 s ([output](../caller-pause-resume/second_review_fixes.txt)). 078a has no photograph of its own and stands on 078b and 078c.
- We looked for programs by the name of the column. A page that quotes a time of day worked out by hand would escape. A search for the seven times themselves found one more file, `experiments/tail-views/posthoc.txt`. It uses only the difference of 100a and 100b, which is right.
- The dated notes add to the four pages and change nothing that their authors wrote. Each author was told first, in the pull request of the study.
