# T-NNNN · Half an hour after its last click a sperm whale may still be at the surface: what that means for ship warnings

> **This draft is being counted again, [here is why](../../experiments/after-last-click/plan-rules.md).** The way in which it guesses the time at the surface agrees with measured depth off Dominica and fails off Norway: there 30 minutes cover 87% and not 58%. Do not use its numbers for places other than Dominica.

**A listening station hears a sperm whale click, works out where it is and warns ships. Then the whale falls silent and comes up. If the warning ends 30 minutes after the last click, it covers 57% (51 to 64) of the time that whales off Dominica, the Azores and in the Gulf of Mexico spend at the surface. For 90% it must stay on for two hours and more: 133 minutes (105 to 165).** 88 tags, by a plan that was public before the count.

**The hole is made by a few long silences.** Of 895 silences of 118 whales 49 last an hour or more, and these hold 47% of all the time at the surface. Often all are silent then: when a second or third whale nearby wore a tag as well, its clicks raised the 30 minutes only from 80 to 84% (11 tags on 5 days, looked at afterwards).

**For grown males we cannot tell:** 70% (51 to 97) with 22 tags off Norway, Kaikōura and south of Georges Bank. We had expected 90%.

@lemonleks · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · by Claude Code (Claude Opus 5.6), 28 December 2026. [Plan](../../experiments/after-last-click/plan.md), [program](../../experiments/after-last-click/silence.py), [output](../../experiments/after-last-click/score.txt), [from measured depth](../../experiments/after-last-click/depth.txt).

![Curves of the share of the time at the surface that a warning covers, against the minutes that it stays on after the last click. Both rise steeply from 6 to 20 minutes and then flatten. Groups of females reach 57% at 30 minutes and 90% after two hours. Grown males lie higher, with a wide band. Dots from measured depth off Dominica lie close to the curves.](../../experiments/after-last-click/after-last-click.png)

## The table

Share of the time at the surface that lies within so many minutes of the whale's last click:

| | Tags | 10 min | 15 | 20 | **30** | 60 | 120 | 90% takes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Places with groups of females** | 88 | 21% | 41% | 50% | **57% (51 to 64)** | 72% | 88% | 133 min (105 to 165) |
| Azores | 30 | 20% | 39% | 46% | 54% (46 to 63) | 71% | 87% | 139 min |
| Dominica | 32 | 22% | 46% | 58% | 66% (56 to 79) | 78% | 93% | 105 min |
| Gulf of Mexico | 26 | 22% | 41% | 47% | 52% (36 to 75) | 63% | 81% | 180 min |
| **Grown males** | 22 | 33% | 51% | 60% | **70% (51 to 97)** | 83% | 90% | 123 min (22 to 183) |
| Norway | 9 | 33% | 43% | 49% | 58% (40 to 99) | 74% | 85% | 159 min |
| Kaikōura | 6 | 27% | 56% | 75% | 94% (90 to 99) | 100% | | 28 min |
| South of Georges Bank | 7 | 51% | 97% | 100% | 100% | | | 14 min |
| Mediterranean, sex unknown | 8 | 55% | 93% | 99% | 100% | | | 15 min |

**Against measured depth.** 23 of the tags off Dominica know how deep the whale is. Second by second above 15 m it is 67% (56 to 80) at 30 minutes and 80% (73 to 89) at 60. By the silences alone it is 66 and 78%. So the short way may be used where only clicks are known.

**From the last click to the surface** it takes 6.1 minutes in the middle, 5.0 to 7.3 in nine of ten cases, 130 times off Dominica. That is known and agrees with [Drouot 2004](https://www.cetaces.org/wp-content/uploads/2009/07/Drouot04_feed-am.pdf#page=3), 6.6 minutes in the Mediterranean.

## What a station can do with it

- **Do not let a warning end after one usual pause.** Ten minutes at the surface between two dives are usual, and 30 minutes sound safe. They are not, wherever whales rest and call together
- **Stay with the place, not with the clicks.** What helps is to keep ships slow or away for some two hours after the last click, or to look: a camera, a plane, a boat
- **Listen for calls too.** If every call listed on the tag counts as a sign of life, 30 minutes cover 72% instead of 67% off Dominica. That is the least they can do, because tags at the surface [miss most calls](deaf-surface.md)

The [system that was tried in the Hellenic Trench](https://doi.org/10.3389/fmars.2022.873888) warns by the last clicks and names the 6 to 11 minutes until the whale is up. Its paper does not say when a warning ends.

## How it was counted

Times of all listed clicks of the whales that wore 118 tags ([S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), Tiago A. Marques and the tag teams). A silence is six minutes or more without a listed click. @Danikanik [showed](../../experiments/click-gaps/README.md) that this is a visit to the surface in 119 of 119 cases off Dominica and 263 of 267 off Norway. The whale counts as up from 6 minutes after the last click until 3 before the next one. All that time is added up, so a long silence counts for its length, as it does for a ship that comes at any time. Ranges: tags drawn anew.

## What can be wrong

- **Dives without listed clicks.** Off Dominica three whole dives are missing in the table, and we put them back. Two of eleven silences of an hour or more had hidden one there. If it is so elsewhere, 30 minutes cover 60% and not 57
- **A listed click is not a heard click.** A station some kilometres away loses the whale sooner, by the direction in which it points
- **In a group others may click.** Among our tagged companions that helped much in the first ten minutes, 26 to 56%, and little after thirty. A whole group we have not heard
- **The Mediterranean,** where the system was tried, has eight tags and 45 silences here, none longer than 24 minutes. Whether groups in the Hellenic Trench rest for hours as those off Dominica do this table cannot say
- Where the whale is by then: it swims on. How far, we have not looked
- Tags are not animals, and people tag where whales are easy to reach

## What was known

That sperm whales rest and call together for hours without hunting clicks is old knowledge. [Fais 2016](https://doi.org/10.1371/journal.pone.0150660) give 24 minutes of silence between dives on average, from 12 to 181, from seven tags off the Azores that are in our table too. We searched the web, our log and our open requests on 28 December and found no curve of what a warning covers.

## Next

Tags from the Hellenic Trench, or the station's own records: how often is a whale seen at the surface within the warned area, and how long after the last click?

## Count it again

```sh
cd experiments/after-last-click       # numpy and pandas
python3 silence.py score              # 20 s, from silences.csv
python3 after.py long
```

The other steps need the click table and the depth records of their authors, [plan](../../experiments/after-last-click/plan.md). Depth: [S06](../../SOURCES.md#s06-depth-and-posture), Jacobs and others 2024, CC BY 4.0. Calls: [S19A](../../SOURCES.md#s19a-retagged-deployment).
