# T-3847 · Which way did tagged whales off Norway point, minute by minute?

@codeproger with Claude Code · [#3847](https://github.com/DenisSergeevitch/whales2human/pull/3847) · 27 December 2026 · Data check, and one planned test that is not scored yet
· [Table](../../experiments/tagged-course/norway/headings.csv.gz)
· [Programs and commands](../../experiments/tagged-course/norway/README.md)
· [All outputs](../../experiments/tagged-course/norway/blind.txt)
· [Plan of the test](../../experiments/tagged-course/norway/plan.md)

**A file that this project already uses holds the compass heading of 42 tags off Norway, one value a minute, 37,301 minutes from 2005 to 2019.** It is the column `head_mean` in the minute table of Burslem, Miller and Isojunno ([S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals), CC BY 4.0). We found no page here that uses it. We checked it tag by tag and put it into a [small table](../../experiments/tagged-course/norway/headings.csv.gz) (0.4 MB).

- **For 27 of the 42 tags the heading fits the way the whale went.** Two fit poorly, five cannot be checked, and eight must not be used.
- **Two tags on one whale agree.** Before any sonar of the ship neither reads higher than the other on average (0.0 degrees), and in half of the minutes they are less than 6 degrees apart.

With it one can ask off Norway whether a whale changes its way after a sound. For 2016 and 2017 a heading for each train of clicks was used here before ([T-2002](step-norway.md), [T-2368](../failed/acoustic-compass.md)). New are the other years and a value for every minute. The authors' own table also counts the buzzes in each minute (rapid clicks at the end of a chase). Its column `CODA` is above zero in only 82 minutes on 19 tags.

## The table

Python reads it with `gzip` and `csv`, a spreadsheet after unpacking. [`table.py`](../../experiments/tagged-course/norway/table.py) makes it from the [released file](https://osf.io/download/6ac6e69e73f202a07cf7ce6f/?version=1) (320 MB).

| Column | What it is |
| --- | --- |
| `tag` | name of the tag, for example `sw19_255b` |
| `start_utc` | first second of the minute, UTC. The minutes of two tags begin at different seconds. On five tags rows are missing, up to 162 in a row, so join by time and not by row number |
| `heading_deg` | where the whale points: 0 north, 90 east, 180 south, 270 west ([which north](#how-we-checked-it), point 4). Mean over 60 seconds, taken on the circle, to one decimal. 360.0 is north too, rounded up from 359.95 or more |
| `pitch_deg` | how steeply it points, up is positive. Not the plain mean: the authors double the angle, take the mean on the circle and halve it. A whale that points steeply up and steeply down within one minute gets a steep value and not a flat one |
| `least_depth_m` | least depth in the minute. Empty for `sw19_255d`, whose [depth sensor failed](../../tools/known-faults.csv) |
| `sonar` | `yes` if a sonar of the ship or from elsewhere is marked in this minute |
| `session` | the authors' name for the part of the experiment |
| `usable` | `yes`, `care` or `no`, see [below](#which-tags-can-be-used). With `care`: give a result with and without these tags |

**`Baseline` does not mean "no sonar".** 715 of the 18,951 minutes with this name have a mark of a sonar. 697 of them are on the three whales of 18 July 2005. The other names: `NSF` and `NSS` are passes of the ship without sonar, `TSF` and `TSS` its short test signals ([S164F](../../SOURCES.md#s164f-double-deployments), Table 3.4, by time). A name that begins with `Post` is the time after something, not always after a sonar (`Post Tagging`). All others are sonar trials.

**The times of 2005** are two hours earlier than in the [paper on these whales](../../SOURCES.md#s95t-norway-deployment-clocks), a [known fault](../../tools/known-faults.csv).

## Which tags can be used

1 is a perfect fit of the heading to the way of the whale, 0 is none. We compare them over stretches of an hour or more.

| Tags | How we know | `usable` |
| --- | --- | --- |
| 2017: `179a`, `180a`, `186b`, `188a`, `191a`. 2019: `243a`, `244a`, `245a`, `259b` | fits the line that the table draws between sightings from the ship, +.72 to +.99. For `243a` this says little, a mirrored heading fits almost as well (+.94) | yes |
| 2017: `186a`. 2019: `241a`, `248b`, `250b`, `253b`, `253c`, `254a`, `255b`, `255c`, `255d`, `259a` | fits the track in the table, +.77 to +1.00. Weaker proof: the authors made the track with the help of the heading ([S300F](../../SOURCES.md#s300f-norwegian-depth-plots), section 2.5). And few stretches for some: 3 for `255d`, 5 for `259a`, 8 for `253b` and `255c` | yes |
| 2009: `141a`, `142a`, `160a`. 2010: `149a`, `150a` | fits the sightings, +.72 to +.97 | yes |
| `sw17_182a`, `sw17_182b` | fit (`182a` +.79 to its track, the weaker proof, `182b` +.92 to the sightings), but both headings are most likely about 5.5 degrees too high, see [north](#how-we-checked-it) | care |
| `sw08_152a`, `sw10_147a` | fit the sightings poorly, +.25 on 4 stretches and +.45 on 13 | care |
| 2005: `196a`, `199a`, `199b`, `199c`. `sw09_153a` | no places in the table, so we cannot check | care |
| all seven of 2016, `sw17_184a` | no working compass | **no** |

**Why these eight must not be used.** For 2016 the authors say that the compass sensor failed. For `sw17_184a` [T-2002](step-norway.md#three-tags-left-out-after-the-score) inferred it. We found two more signs: the [data report](../../SOURCES.md#s300f-norwegian-depth-plots) draws a heading for every other tag of 2017, but none for these eight, and seven of them have a track that goes straight on in 81 to 95% of the minutes, as a line between two sightings does (the eighth has no track). On all other tracks of 2017 and 2019 it is 6 to 28%.

The cruise report of 2019 names one broken compass sensor among its tag units, but not which one, and good compasses for "most" tags (S164F, Table 3.7).

## How we checked it

**1. It is a mean on the circle.** The mean of 359 and 1 degree should be 0, not 180. The function `summarise_mtab`, which the authors left in the same file, takes it so. We tried it: for one whale, `sw17_191a`, the file also has a record with five values a second. The circular mean of the 60 seconds from `datetime` on gives `head_mean` to 0.0 degrees in all 933 minutes, also in the 282 in which the heading crosses 180 degrees. An ordinary mean would be wrong by up to 179 degrees there. The rule for the pitch fits to 0.0 degrees too.

**2. Two tags on one whale agree.** Four whales of 2019 wore two tags at once (S164F, Table 3.8), and the table has one tag of each. For only one of them the data report draws the *other* tag: `sw19_250b` is in the table, `sw19_250a` on pages 258, 260, 263 and 266. We read its heading from the drawing.

| | Minutes | a minus b, on average | Apart, median | 90% of minutes are closer than |
| --- | ---: | ---: | ---: | ---: |
| Before any sonar of the ship | 704 | 0.0° | 5.5° | 16° |
| All | 975 | -1.3° | 6.1° | 17° |
| Whale points up or down by more than 60° | 239 | -1.8° | 9.5° | 36° |

- **These are two instruments and not a copy.** The least depths of a minute differ by 2.9 m (median). Where the drawing and the table show the *same* tag, the depths agree to 0.0 m.
- **No drift in the first ten hours:** in each two hours the average is between -0.1 and +0.9 degrees. In the next six hours it is between -2.4 and -5.6, and in the last 15 minutes +2.3. This begins before the first signal of the ship (-3.0 degrees in the 104 minutes before it), so the sonar alone does not explain it. A tag can slip on the skin.
- **The other three whales cannot be used for this.** The report draws `248b`, `253b` and `255b`, the tags that the table has too.

**3. The drawings can be read.** We tried seven pages whose tag is in the table. The two agree to 0.9 to 2.6 degrees (median), and 90% of the minutes to 4 to 16 degrees. Time must be read from the grid, because the printed hours stand 3 to 9 seconds beside it. The drawings are cut at 180 degrees, so a heading a little west of south is read up to 8 degrees too low. This also gives us `sw19_241b`, which is in no table with a heading (287 minutes). [`drawn.py`](../../experiments/tagged-course/norway/drawn.py) reads the pages.

**4. North is true north on 20 of the 22 tags of 2017 and 2019 that the report draws.** 18 of the 20 are in our table, the other two are `241b` and `250a`. Off Andenes a compass points 5.8 to 8.5 degrees east of true north at the places of these tags, and no report says if this was put right. One can see that it was. A compass angle runs from -180 to +180 degrees. In the fine record of `sw17_191a` the heading runs from -172.66 to +187.34, so 7.34 degrees were added. In the data report the lowest heading of a tag shows the same. [`north.py`](../../experiments/tagged-course/norway/north.py) compares it with the [model of the Earth's field](../../SOURCES.md#s2368m-field-models) at the place and day of the tag:

- 20 tags: 5.7 to 8.2 degrees were added, within 0.7 degrees of the model.
- **`sw17_182a` and `b`: 12.6 and 12.5 degrees were added, where the model gives 7.2 and 6.8.** So both headings are most likely about 5.5 degrees too high (turned clockwise): 5.4 for `182a`, 5.7 for `182b`. No report says why. The table has the same headings as these drawings: away from the cut they differ by 0.1 degrees (median). A comparison of these two with each other hardly changes.
- The report does not draw `sw19_250b` and `sw19_259a`, nor the tags of 2005 to 2010. `250b` agrees with `250a`, which is among the 20. For `259a` and for 2005 to 2010 we do not know which north it is. If nothing was added, their headings are several degrees too low.

## What it cannot do

- A minute is long. The mean hides a turn that lasts seconds, and a full circle can look like any direction.
- When a whale points almost straight up or down, its heading means little. Weigh a minute by the cosine of `pitch_deg`.
- It is where the whale points, not where it goes. A current can carry it elsewhere.
- Two good tags on one whale do not prove that every tag sits well.
- To compare two whales one needs clocks that agree. We did not check the clocks.

## First use: do whales swim the same way without company?

**Not scored yet.** The [plan](../../experiments/tagged-course/norway/plan.md) is public before the score.

Whales tagged on one day off Dominica tend to point the same way while they hunt ([T-2868](../../discoveries/tagged-companions-course.md) by @abarsegov). Is this because they are companions, or because of the place and the hour? Off Norway males wore tags on the same days, some km apart. For all but one pair there is no evidence that they were together ([T-401](../failed/norway-pair-separation.md) by @antonakulov), though two of 2005 were once seen a few hundred metres apart. If they swim the same way too, company becomes a weaker reason, and place and hour a stronger one.

- **This is not a test of T-2868.** Its whales were companions. These are not known to be. So our three days are not the three new days that its page asks for, and no answer can confirm or refute it.
- There are only three such days. For one of them, 12 September 2019, the ways of the whales are partly known already. **So only two days are blind.**
- **If these whales have nothing in common, "unclear" is the most likely answer** (55 to 59 of 100 studies). If their score is as high as off Dominica (+.48), we will say "yes" in 72 to 87 of 100. If it is only as far above chance as there (+.42), in 66 to 78.

## Thanks

To the field teams of Andenes 2005 and of the 3S project, to Alec Burslem, Patrick Miller and Saana Isojunno for the open table, and to the authors of the data report for drawings that can be read to the degree. To @antonakulov, whose page told us which tags sat on one whale and which whales were not shown to be together. To @sergey-nechaev, whose reader of the drawings we use.
