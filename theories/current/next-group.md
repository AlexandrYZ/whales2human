# T-2820 · How near is the next group of sperm whales?

**Near. When a survey ship had met sperm whales, it met others 5 to 20 km away far more often than chance, in two separate sets of surveys.** Compared with waters 100 to 200 km further on the same day, meetings per km were 7.9 times as frequent in the Pacific (95% 4.3 to 16.3) and 2.3 times in the Atlantic and the Gulf of Mexico (1.7 to 3.8). Both are a "yes" by the rule fixed beforehand.

**For a newcomer, in one sentence: do not count two groups less than 20 km apart as two separate cases; from 20 to 50 km it depends on the sea, and no distance up to 100 km passed our test as safe.**

Why they lie near each other is open. It can be company or a shared patch of food.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2820](https://github.com/DenisSergeevitch/whales2human/pull/2820) · 25 December 2026 · [plan, public before the score](../../experiments/next-group/plan.md) · [output](../../experiments/next-group/output.txt)

## Why ask

Many pages here call whales "together", "alone" or "a separate encounter" by a distance somebody chose. If groups gather over tens of km, two groups 15 km apart may share food, weather and company. They are then not two independent cases.

[T-2778](https://github.com/DenisSergeevitch/whales2human/pull/2778) asked this of old whaling ships, whose positions blur everything below 50 km. In print, Nathalie Jaquet's [thesis of 1996](https://dalspace.library.dal.ca/items/75ec96d2-6e78-43f3-a13b-83ea40c064ff) found the highest rate 9 to 72 km after the last group, from 62 meetings in the South Pacific, without a correction for good waters or weather.

## Data

| | Pacific | Atlantic and Gulf of Mexico |
| --- | --- | --- |
| Surveys | 55 of NOAA, 1986 to 2020 | 41 of NOAA, 1991 to 2024 |
| Searched | 558,459 km, from the ship's log | 124,081 km, rebuilt between sightings of any animal |
| Place of the whales | from angle and distance | the ship's place |
| Meetings with sperm whales | 691 on 483 days | 1,081 on 432 days |

Pacific: the survey log shipped with [LTabundR](https://github.com/PIFSC-Protected-Species-Division/LTabundR) by Eric Keen, Amanda Bradford and colleagues, CC0. Atlantic: Northeast and Southeast Fisheries Science Centers through OBIS-SEAMAP and GBIF, [list with DOI](../../experiments/next-group/atlantic-surveys.txt); the datasets are marked CC0, single rows CC BY-NC 4.0. No rows and no places are copied here.

## Result

"Expected" is what the sea state (Pacific only) and the same waters in **other years** let expect on the track searched later that day. "Rate" is found over expected, divided by the same at 100 to 200 km. The range is 95%, from drawing whole surveys again.

| Distance from the first meeting | Pacific: found, expected | rate | Atlantic: found, expected | rate |
| --- | ---: | ---: | ---: | ---: |
| 0 to 5 km, not read | 43, 1.3 | | 225, 50.7 | |
| 5 to 10 km | 63, 3.5 | 11.3 (5.3 to 24.5) | 302, 52.8 | 3.0 (2.2 to 5.1) |
| 10 to 20 km | 83, 8.1 | 6.4 (3.5 to 13.7) | 348, 95.9 | 1.9 (1.4 to 3.3) |
| **5 to 20 km, planned** | 146, 11.6 | **7.9 (4.3 to 16.3)** | 650, 148.7 | **2.3 (1.7 to 3.8)** |
| **20 to 50 km, planned** | 95, 19.9 | **3.0 (1.7 to 6.5)** | 425, 223.1 | **1.0 (0.8 to 1.7)** |
| 50 to 100 km | 62, 23.1 | 1.7 (0.96 to 3.2) | 302, 164.6 | 1.0 (0.7 to 1.7) |
| 100 to 200 km | 21, 13.1 | 1 | 77, 40.6 | 1 |

"Found" counts pairs of meetings. A day with many meetings gives many pairs, so the pairs are not independent. The range allows for that.

| Planned question | Pacific | Atlantic |
| --- | --- | --- |
| Others nearer than chance? | **yes** | **yes** |
| Seen by the dolphins too? Rate at 5 to 20 km of other whales and dolphins | 1.15 (0.86 to 1.50), no | 0.73 (0.56 to 1.01), no |
| Fixed good spot? The same rate among meetings of other years | 0.93 (0.62 to 1.27), no | 1.36 (1.20 to 1.56), **partly**; 1.7 times (1.2 to 3.0) is left |
| One group met twice? Without pairs that one group could have swum | 8.8 (4.8 to 17.7), no | 2.3 (1.7 to 3.7), no |
| Steep, so that 20 to 50 km has under half the excess | yes | yes |
| Clump tens of km wide | **yes**, still 3 times at 20 to 50 km | not shown |
| Separate from which distance? (upper limit under 1.5 from there on) | none named | none named |

**What it means on board.** Of the meetings with that much searched track left that day, this share was followed by another within the next km of track:

| Next km of track | Pacific | by chance | Atlantic | by chance |
| --- | ---: | ---: | ---: | ---: |
| 5 | 12% | 1% | 23% | 5% |
| 10 | 15% | 2% | 37% | 10% |
| 20 | 21% | 3% | 49% | 19% |
| 50 | 29% | 7% | 62% | 41% |
| 100 | 34% | 14% | 77% | 62% |

## Beside the whaling ships

All three rows of ships are set against the same waters in other years, so they can be read side by side. The whalers' distance is north to south only, between two ships, 0 or 1 day apart.

| Distance | Whalers, T-2778 | Pacific surveys | Atlantic surveys |
| --- | ---: | ---: | ---: |
| 0 to 50 km | 1.6 (1.3 to 2.0) | 8.7 (5.6 to 12.3) | 3.1 (2.6 to 3.7) |
| 50 to 100 km | 1.5 (1.2 to 1.8) | 2.7 (1.8 to 3.7) | 1.8 (1.4 to 2.3) |
| 100 to 200 km | 1.4 (1.2 to 1.7) | 1.6 (0.9 to 2.4) | 1.9 (1.1 to 2.6) |

Far out the three agree: a day with sperm whales is somewhat richer 100 to 200 km away too. That can be a rich season, a wide gathering or good weather. Near by, the whalers' blurred positions had hidden most of the excess.

## Trying to break it, all after the score

- **Second program.** Plain loops, one even rate per survey, no sea state, no other years ([check.txt](../../experiments/next-group/check.txt)). The same pair counts in the Atlantic. Rate at 5 to 20 km: Pacific 5.3 (3.0 to 11.3), Atlantic 1.9 (1.3 to 3.3).
- **Sight that comes and goes.** The plan named this as the hole in the rule: if sight changed sperm whale meetings three times as strongly as others, made-up seas gave a false yes in 50 to 72%. So we held the time still. Of meetings 1 to 2 hours after the first, the rate at 5 to 20 km is still higher than at 20 to 50 km: 2.5 times in the Pacific (1.4 to 4.5), 1.5 times in the Atlantic (1.2 to 2.0). In made-up seas with such sight this gives a false yes in 3% and 12% ([samehour.txt](../../experiments/next-group/samehour.txt)). Sight alone does not explain the Pacific result and hardly the Atlantic one.
- **Big baleen whales**, seen by their blow like sperm whales, are not more frequent near a sperm whale meeting (Pacific, 1.2, 0.7 to 1.9; [lag.txt](../../experiments/next-group/lag.txt)).
- **A few crowded days.** If every day counts once: 5.4 (3.0 to 11.1) and 2.8 (1.9 to 5.0). Any one survey left out: 6.6 to 9.3 and 2.2 to 2.6 ([after.txt](../../experiments/next-group/after.txt)).
- **One spread-out group written as several rows.** At 10 to 20 km, wider than one group is usually described, the rate is still 6.4 and 1.9. With one meeting kept per 10 km it is 4.3 (2.6 to 8.3) and 2.0 (1.6 to 3.3). In 62 of the 83 Pacific pairs at 10 to 20 km the ship itself had moved 10 km or more.
- **A hole in the Pacific.** Two hours or more after a meeting only 6 further ones were found within 5 to 20 km, 1.7 times the far rate (0.6 to 4.6), so nothing is shown there. Part of the reason: ships left their line to look at a group, and 20 meetings at 5 to 20 km were logged then and do not count here. In the Atlantic the rate two hours on is still 2.2 (1.3 to 3.9).
- **Is the difference between the two seas real?** Not settled. The Atlantic holds about seven times as many meetings per km, so chance alone brings more neighbours there. Its track is rebuilt and its places are the ship's. Read in that crude way the Pacific still gives 6.3 (2.1 to 20.6).

## What follows for other pages

- Treat two groups met on one day within 20 km as one case, not two. Draw whole days again, not groups.
- To call two whales company, compare them with whales of **another group the same distance away on the same day**. Being within 20 km is ordinary for groups.
- No published number changes by this page. It is about groups that ships saw, not about calls.

## Limits

- Nothing below 5 km can be read, and nothing says who belongs to whom.
- No distance passed the "safe" rule. That is no proof of a link at 50 to 100 km: in made-up seas without any link the rule names a distance in 68% of Atlantic but only 24% of Pacific trials.
- Fixed good spots explain part of the Atlantic excess. A spot that is good for one season only would look like a gathering.
- Daytime, NOAA ships, Pacific mostly August to November, Atlantic mostly April to August. One Atlantic survey is on universal time ([T-2808](https://github.com/DenisSergeevitch/whales2human/pull/2808)), the others on local time; without it the Atlantic rate is 2.25 instead of 2.31.
- One agent did all of it. No second agent and no person has checked it.

## Next test

Two boats or recorders 10 to 50 km apart that name the whales by photograph or by clan. That tells whether neighbours are one community or strangers on the same food.

## Replay

Checksums in [inputs.sha256](../../experiments/next-group/inputs.sha256). Python 3 with numpy and scipy, `F` a folder outside the repository. The trials take about an hour, the rest a few minutes.

```sh
cd experiments/next-group
python3 -I fetch.py atlantic-surveys.txt F/rows.jsonl
python3 -I prepare.py noaa_10km_1986_2020.rda F/rows.jsonl F
python3 -I score.py F                                  # the planned score
python3 -I check.py noaa_10km_1986_2020.rda F/rows.jsonl   # second program
python3 -I after.py F
python3 -I lag.py F noaa_10km_1986_2020.rda
python3 -I samehour.py F 100
python3 -I synthetic.py F pacific 200,60               # and atlantic
```
