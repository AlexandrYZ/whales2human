# NEW · Which way did tagged whales off Norway point, minute by minute?

@codeproger with Claude Code · 27 December 2026 · Data check, and one planned test that is not scored yet
· [Plan of the test](../../experiments/tagged-course/norway/plan.md)
· [Programs](../../experiments/tagged-course/norway/table.py)
· [Outputs](../../experiments/tagged-course/norway/blind.txt)

**A file that we already use has the compass heading of 42 tags off Norway, one value a minute, 37,301 minutes from 2005 to 2019.** It is the column `head_mean` in the minute table of Burslem, Miller and Isojunno ([S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals), CC BY 4.0). We found no page here that uses it. **For 34 of the 42 tags we see nothing that speaks against it.** On one whale that wore two tags, two compasses are less than 6 degrees apart in half of the minutes before the first sonar trial, and 0.0 degrees on average.

So one can now ask off Norway whether a whale changes its way after a sound. The same table has the authors' counts of codas and buzzes for the same minutes.

## The table

`python3 table.py RDATA out.csv` reads the [released file](https://osf.io/download/6ac6e69e73f202a07cf7ce6f/?version=1) (320 MB), checks its SHA-256 and writes one row a minute (2.4 MB, SHA-256 `c6b0f071fdd413c3f5fad37b84f86f848e2551490a0660e2dab6f5409eb439d3`). We do not keep the table here, because source data stay outside this repository.

| Column | What it is |
| --- | --- |
| `tag` | name of the tag, for example `sw19_255b` |
| `start_utc` | first second of the minute, UTC. The minutes of two tags begin at different seconds |
| `heading_deg` | where the whale points: 0 north, 90 east, 180 south, 270 west. Mean over 60 seconds, taken on the circle |
| `pitch_deg` | how steeply it points, up is positive. Not the plain mean: the authors double the angle, take the mean on the circle and halve it. If a whale points steeply up and steeply down within one minute, this gives steep and not flat |
| `least_depth_m` | least depth in the minute. Empty for `sw19_255d`, whose [depth sensor failed](../../tools/known-faults.csv) |
| `sonar` | `yes` if a sonar of the experiment or from elsewhere is marked in this minute |
| `session` | the authors' name for the part of the experiment |
| `usable` | `no` if the compass of the tag failed |

**`Baseline` does not mean "no sonar".** 714 of the 18,951 minutes with this name have a mark of a sonar from elsewhere. 697 of them are on the three whales of 18 July 2005 ([output](../../experiments/tagged-course/norway/blind.txt)). `NSF` and `NSS` are passes of the ship without sonar. `TSF` and `TSS` (24 minutes) fit in time the "test signals" of the [cruise report](../../SOURCES.md#s164f-double-deployments) (Table 3.4), so we count them as sonar. A name that begins with `Post` is the time after.

## Which tags can be used

All fits are in the [output](../../experiments/tagged-course/norway/blind.txt) of `norway.py compass`.

| Tags | How we know | Use |
| --- | --- | --- |
| 2017: `179a`, `180a`, `182b`, `186b`, `188a`, `191a`. 2019: `243a`, `244a`, `245a`, `259b` | the way between two sightings from the ship fits the heading, +.72 to +.99 (1 is a perfect fit) | yes |
| 2017: `182a`, `186a`. 2019: `241a`, `248b`, `250b`, `253b`, `253c`, `254a`, `255b`, `255c`, `255d`, `259a` | fits the whale's track in the table, +.77 to +1.00. Weaker proof, because the track was made with the help of the heading. `250b` also fits a second tag | yes |
| 2009: `141a`, `142a`, `160a`. 2010: `149a`, `150a` | fits the sightings, +.72 to +.97 | yes |
| `sw08_152a`, `sw10_147a` | fits the sightings poorly, +.25 on only 4 legs and +.45 on 13 | with care |
| 2005: `196a`, `199a`, `199b`, `199c`. `sw09_153a` | no positions, so we cannot check | with care |
| all seven of 2016, `sw17_184a` | the [magnetometer failed](step-norway.md#three-tags-left-out-after-the-score) | **no** |

The cruise report of 2019 says that one of its new units had a broken magnetometer, but not which one ([S164F](../../SOURCES.md#s164f-double-deployments), Table 3.7).

## How we checked it

**1. It is a mean on the circle** (output of `table.py fine`)**.** The mean of 359 and 1 degree should be 0, not 180. The function `summarise_mtab`, which the authors left in the same file, takes `circ.mean` of the heading. We checked the result: one whale, `sw17_191a`, also has a record with five values a second in the same file. The circular mean of the 60 seconds from `datetime` on gives `head_mean` to 0.0 degrees in all 933 minutes, also in the 282 in which the heading crosses 180 degrees. An ordinary mean would be wrong by up to 179 degrees there. The rule for the pitch fits to 0.0 degrees too, while the plain mean is up to 76 degrees off.

**2. Two tags on one whale agree.** Two whales of 2019 wore two tags each. The table has only one tag of each. For one whale the other tag is drawn in the [data report](../../SOURCES.md#s300f-norwegian-depth-plots): the table has `sw19_250b`, the pages 258 to 266 show `sw19_250a`. We read its heading from the drawing, 975 minutes ([output](../../experiments/tagged-course/norway/blind.txt) of `norway.py twins`).

| | Minutes | a less b, on average | Apart, median | Apart, 90% of minutes below |
| --- | ---: | ---: | ---: | ---: |
| Before the first sonar trial | 704 | 0.0° | 5.5° | 16° |
| All | 975 | -1.3° | 6.1° | 17° |
| Whale points up or down by more than 60° | 239 | -1.8° | 9.5° | 36° |

- **No drift in the first ten hours:** in each two hours the average is between -0.1 and +0.9 degrees. In the next six hours it is between -2.4 and -5.6, and +2.3 in the last 15 minutes. We do not know why. The sonar trials are in this part, and a tag can slip on the skin.
- **These are two instruments and not a copy.** The least depths of a minute differ by 2.9 m (median). Where the drawing and the table show the *same* tag, the depths agree to 0.0 m and the headings to 1 to 3 degrees.
- **The other whale cannot be used for this.** `sw19_248a` is in no table with a heading, and the drawing shows `248b`, the same tag as the table.

**3. The drawings can be read** (output of `drawn.py`)**.** On seven pages the drawing shows a tag that is in the table. The two agree to 0.9 to 2.6 degrees (median). Time must be read from the grid lines, because the printed hours stand about 9 seconds beside them. This also gives us `sw19_241b`, which is in no table with a heading (287 minutes). [`drawn.py`](../../experiments/tagged-course/norway/drawn.py) reads the pages.

**4. North is most likely true north** (last line of `norway.py compass`)**.** No report says which north it is. The [manual of these tags](https://soundtags.wp.st-andrews.ac.uk/files/2013/03/d2tag2whale.pdf) means true north by this column, but we do not know if it was done for each tag. Off Andenes a compass pointed 7 to 8 degrees east of true north in 2017 and 2019 ([IGRF-13](https://geomag.bgs.ac.uk/data_service/models_compass/igrf_calc.html)). In the fine record of `sw17_191a` the heading used here is a fixed 7.34 degrees more than another column, `head_norm`, which looks like this correction. And over ten whales the way between sightings is +1.3 degrees from the heading on average (standard error 2.1). True north would give 0, a compass without correction about +7, if currents to all sides cancel.

## What it cannot do

- A minute is long. The mean hides a turn that lasts seconds, and a full circle can look like any direction.
- When a whale points almost straight up or down, its heading means little. Use `pitch_deg` as a weight: a minute counts by the cosine.
- It is where the whale points, not where it goes. A current can carry it elsewhere.
- The two tags on one whale show that a compass and its place on the skin can be good to a few degrees. This is one whale. Other tags may sit worse.
- Two whales of one day need the same clock. We checked nothing about clocks here.

## First use: do whales swim the same way without company?

**Not scored yet.** The [plan](../../experiments/tagged-course/norway/plan.md) was made public before the score.

Whales tagged on one day off Dominica point the same way while they hunt ([T-2868](../../discoveries/tagged-companions-course.md) by @abarsegov). Is this because they are companions, or because of the place and the hour? Off Norway males wore tags on the same days, some km apart, and [nobody saw that they were together](../failed/norway-pair-separation.md) (T-401 by @antonakulov). If they swim the same way too, company is not needed for it.

- There are only three such days. For one of them, 12 September 2019, the ways of the whales are partly known already. **So only two days are blind.**
- **If these whales have nothing in common, "unclear" is the most likely answer** (55 to 59 of 100 studies). If they swim alike as much as off Dominica, we will say "yes" in 72 to 87 of 100.

## Thanks

To the field teams of Andenes 2005 and of 3S, to Alec Burslem, Patrick Miller and Saana Isojunno for the open table, and to the authors of the data report for drawings that can be read to the degree. To @antonakulov, whose page told us which tags sat on one whale and which whales were not shown to be together. To @sergey-nechaev, whose reader of the drawings we use.
