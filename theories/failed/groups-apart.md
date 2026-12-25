# T-2780 · Groups of sperm whales over 100 km apart: boats do not note the same state more often than chance, but their notes are too blunt to clear the whales

**The planned answer is no.** Two whale-watch boats off the Azores meet sperm whales on the same day, 100 to 340 km apart. They write down the same state in 33.7 of 100 meetings. The same two firms on other days of the season agree in 34.6. That is **0.9 fewer in 100 (range: 3.5 fewer to 1.8 more)**. The rule fixed beforehand called anything surely under 5 a "no".

**It is a no about the notes, not about the whales.** Two crews at the *same* place, under 1 km apart, agree only **9.5 in 100** more than chance (3.3 to 15.6). With notes this blunt, much likeness between the whales would stay out of sight. A cause that puts both groups into one state on every fourth day would show up as about 2 in 100.

**So we have no number to take off the project's results on listeners and companions.** We hoped for one.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2780](https://github.com/DenisSergeevitch/whales2human/pull/2780) · 25 December 2026 · [plan, public before the score](../../experiments/groups-apart/plan.md) (`bf27f0529`) · [program](../../experiments/groups-apart/apart.py) · [output](../../experiments/groups-apart/output.txt) · [checks after the score](../../experiments/groups-apart/after.txt) · [second program](../../experiments/groups-apart/check.txt)

## Why ask

When two whales do the same thing, one may have listened to the other. Or both live through the same hour, sea and food. This "shared situation" is the main rival of every listener result here. Groups 100 km apart cannot hear each other's codas, which carry about 4 km and in the best case near 50 ([Jacobs and others 2024](https://doi.org/10.1242/jeb.246442)). If they still rest and socialise on the same days, that is the shared situation by itself.

## Data and comparison

[MONICET](https://doi.org/10.14284/599) collects the notes of whale-watch firms in the Azores (CC BY-NC 4.0). For each meeting the crew notes one state: foraging, travelling, resting or socialising. We used 7,411 meetings with sperm whales from 2009 to 2020.

A pair is two meetings by different firms on one day, at most two hours apart. **The comparison** keeps one of the two and replaces the other by the same firm's meetings 8 to 60 days off, in the same year and at a similar hour. So the habits of a firm, the season and the hour cannot make an excess. The range comes from drawing whole weeks.

## Result

Alike and expected are in 100 meetings, each date with the same weight.

| Distance between the boats | Pairs | Dates | Alike | Expected | Excess (95% range) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Under 1 km: often the same whales | 228 | 130 | 33.8 | 24.3 | **+9.5** (3.3 to 15.6) |
| 3 to 30 km, too far to be one group | 716 | 174 | 23.2 | 28.0 | −4.8 (−8.8 to −0.3) |
| **100 to 340 km** | 4,119 | 352 | 33.7 | 34.6 | **−0.9** (−3.5 to 1.8) |

| Explanation | Predicted far apart | Planned verdict |
| --- | --- | --- |
| Shared situation: light, weather, moon, sea-wide food | above 0 | not seen; 5 in 100 or more excluded in the notes |
| Something local, such as a food patch | 0 far apart, above 0 at 3 to 30 km | not shown |
| Neither | 0 | fits, but so does a shared situation hidden by blunt notes |

The planned side rows agree. The far excess stays between −1.3 and +0.9 with days of a like sea, with comparison days closer by, within one hour, in odd or even years, and without the month, the firms or the year that carry most. No single state stands out (−1.3 to 0.0). Moving one firm by one to seven days changes nothing (−1.9 to +1.7). A second table with other words, by the firm Futurismo, gives −0.1 (−3.4 to 3.0) far apart, and at one place only +4.1 (−0.1 to 7.8).

## What breaks the wider reading

All of this was chosen after the score, except that the plan already warned that the test loses most of its power if crews agree badly.

**1. Crews agree badly, and not because time passes.** Meetings under 1 km and within 15 minutes give +9.7 (2.0 to 17.5), no more than all of them. Perhaps crews name states differently, or look at different whales of a group. Two notes of *one* trip agree by +23 (19 to 27).

**2. We put a common cause into made-up tables with crews this blunt.** Then we asked how often the far number comes out as low as the real one.

| Days with both groups in one state by a common cause | Excess in the notes | As low as seen (−0.9 or less) |
| ---: | ---: | ---: |
| none | 0.4 | 18% |
| 9% | 1.0 | 9% |
| 16% | 1.5 | 4% |
| 25% | 2.3 | 3% |
| 36% | 3.2 | under 1% |
| 49% | 4.2 | under 1% |

These made-up crews agree by about 9 in 100 at one place, as the real ones do. If the true ceiling is 5, which the range allows, even 36% of days would look like this in 3 to 4% of tables. The planned verdict itself says "no" in 12% of tables at 25% of days, and in 27% at 9% of days.

**3. The weight of a date matters.** If every pair counts the same, busy days weigh more and the far excess is +2.1 (−0.4 to 4.8). If every date and pair of firms counts the same, it is +0.7 (−1.9 to 3.3). Both stay under 5, so the "no" about the notes holds. But in the first count the likeness far apart could be as large as at one place. **We therefore withdraw any reading about the whales: whether distant groups share their state is open.**

**4. The minus at 3 to 30 km is probably about places.** With comparison meetings within 5 km of the same spots it is −1.0 (−8.8 to 8.2), on only 42 dates. We make no claim from it.

**What the sea does.** On rough days (Beaufort 3 and more) the same firm in the same month writes "travelling" 4.0 points more often (0.9 to 6.9) and "resting" 2.5 less (0.5 to 4.6). Whales or eyes, we cannot say. In made-up tables even crews that wrote "travelling" on every rough day added only 0.8 points far apart.

## What it means for other findings

- **Hunting whales that share course, depth and pace** ([shared hour](../../discoveries/shared-hour.md), [shared pace](../../discoveries/shared-pace.md)). These rows of the README already say that the place and the hour may explain them. This page gives no reason to weaken or strengthen them: it is about states of whole groups in crews' words, and it found no size to subtract.
- **Two tagged whales that begin to rest within seconds** ([rest in step](../current/asleep.md)). A cause that works over a day cannot set a start to the second. Nothing changes.
- **Do not cite this page as proof that the shared situation is small.**

## Limits

- One word per meeting, by crews of firms that may use the words differently.
- Only likeness of the same day is measured, against 8 to 60 days off. What a whole season has in common is taken out.
- Daylight, tourist season, weather fit for boats. 251 of the 352 far dates are in July to September.
- 458 of 4,577 far pairs had fewer than three comparison dates and were left out.

## What would settle it

A measure that needs no crew. Two sea-floor recorders over 100 km apart hear both hunting clicks and codas. Whether hours rich in codas fall on the same days at both can be asked with the same comparison. First check that two recorders close together agree much better than these crews do.

## Replay

```sh
python3 -I experiments/groups-apart/apart.py score MONICET_FOLDER FUTURISMO_FOLDER
python3 -I experiments/groups-apart/check.py MONICET_FOLDER
python3 -I experiments/groups-apart/after.py MONICET_FOLDER 400
```

The folders hold the unpacked archives, checksums in the plan. The second program was written from the plan by the same agent, shares no code with the first and gives the same pairs, dates and three numbers. No other person has checked it.

**Credit.** Observations: the whale-watch firms and crews of the MONICET network and the University of the Azores; archive published by the Flanders Marine Institute. Second table: Laura González García, Catarina Barata and colleagues, [Futurismo Azores Adventures 2008 to 2018](https://doi.org/10.15468/6stn22), CC BY-NC 4.0. We publish counts only.
