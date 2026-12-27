# [NEW] · Whales heard 10 km apart at the same hour: is their click pace alike? Undecided, but less than at one place

Hunting sperm whales click about twice a second. In the Gulf of Mexico whales heard at once at one place do so at a similar pace, [+0.52](../../discoveries/pace-of-the-hour.md), where 1 is the same pace and 0 is that of strangers. Whales of the same hour 31 to 120 km apart do not, [+0.01](../../discoveries/pace-hours-apart.md). In between nobody had looked.

**Planned test, 10 km: +0.16, undecided.** The plan asked for +0.17, more than 97.5% of false pairings reach. **After the score: this is much less than at one place on the same days,** by 0.33 (0.23 to 0.52). So whatever makes whales of one place click alike in the Gulf is mostly not there 10 km away. That speaks against time of day, weather or ships as the main cause, and leaves food at the spot or company. **It shows no whale listening to another.**

[NEW] · owner @abarsegov, with a Claude Code agent.

![Left: likeness of pace, +0.54 for two whales at one place at once, +0.20 and +0.16 at 10 km in the same moment and hour, +0.01 at 31 to 120 km. Right: the delay between the two recorders falls in a straight line from 29 seconds in late June to minus 43 seconds in late September.](../../experiments/ten-km/ten-km.png)

## The planned test

[Plan](../../experiments/ten-km/plan.md) public in ae81ede0bb1 before any pace of the one recorder was set beside a pace of the other, then one [score](../../experiments/ten-km/score.txt). A vertical array in Mississippi Canyon (Woods Hole) and the bottom recorder S6 (Cornell) lay 10.0 km apart from May to September 2018. All paces were known from our two older studies, each for its own recorder.

| | Likeness | Asked for | False pairings as high |
| --- | ---: | ---: | ---: |
| Up to one hour apart, two whales: 2,678 couples, 47 days | **+0.164** | +0.17 | 3.3% |
| The same without the heaviest run of dates | +0.202 | +0.20 | 4.2% |
| **Verdict** | **undecided** | | |

A false pairing sets the days of S6 against other days of the canyon, 4 to 60 days off, so the hour of the day stays. Below +0.10 the verdict would have been "not shared".

**Without a vote, as the plan said:** at the same moment +0.20, 413 couples, as high in 10% of false pairings. With S6 moved by one to three days -0.05 to +0.05. In the winter of 2019 to 2020 +0.45, but only 105 couples on 11 days, where chance reaches +0.44. With both seasons together +0.19, as high in 1.8%. We put them together after the score.

## Less than at one place

Asked after the score, on the same days ([output](../../experiments/ten-km/after.txt)). Ranges: whole runs of dates drawn again.

| | Likeness | Without any one run |
| --- | ---: | ---: |
| 10 km apart, same hour | +0.16 (0.02 to 0.39) | +0.09 to +0.21 |
| S6 with itself, two files up to an hour apart | +0.48 (0.35 to 0.67) | |
| Canyon with itself, up to an hour apart | +0.51 (0.27 to 1.00) | |
| **10 km less the mean of these two** | **-0.33 (-0.52 to -0.23)** | -0.38 to -0.29 |
| 10 km apart, same moment | +0.20 (-0.07 to 0.46) | +0.05 to +0.29 |
| Two whales at the canyon at once | +0.54 (0.22 to 0.85) | |
| **The first less the second** | **-0.34 (-0.53 to -0.15)** | -0.47 to -0.20 |

Within an hour one whale can be heard twice at one place and look like two. At the same moment it cannot, and the gap is as large.

**The small likeness at 10 km is not tied to the hour.** One to three hours apart it is +0.23, six to twelve hours +0.06, 24 to 48 hours +0.20. With so few days such numbers swing. Some weeks may simply have slower whales everywhere.

## One whale at both recorders, and what it does to the clocks

The clicks of one whale come in the same uneven pattern to both recorders. We laid each of the 3,063 trains of S6 with 15 clicks or more on all clicks of the canyon, with delays up to 130 s either way ([program](../../experiments/ten-km/both.py)). **114 of 138 clear matches lie within 8 s of one straight line, where chance gives 1.6.** The line: on 22 May 2018 at 14:40 UTC the same click has a time 45 s later in the canyon files than in those of S6, and 0.64 s less with every day after that. It is seen from 26 June to 24 September. Sound needs up to 7 s for the 10 km, so a delay tells the clocks to some 7 s only.

- **Anyone who compares moments at these two recorders needs this line.** Which clock is off we cannot say. For the canyon array its report names a drift of 0.8 ms, as @ormeilu [found](../failed/gulf-receiver.md).
- **Two whales are two whales here.** Of 683 trains during which the array followed a whale, 41 are one of those whales. They are left out of the test. Their pace at both recorders differs by 4% in the middle (2.8% in the plan, where trains were matched more closely), that of two whales by 9%.
- **The codas of S6 do not show at the canyon.** @ormeilu had [looked for the calls of 9 July 2018](../failed/gulf-receiver.md) there and asked for a tie between the clocks. With it, 12 of the 149 clicks of the 35 [accepted codas](gulf-codas.md) of that hour meet one at the canyon, as many as at wrong delays (12 in the middle, up to 17). In 11 other hours it never passes what 95% of wrong delays give either ([output](../../experiments/ten-km/codas.txt)). So there is still no second view of that exchange.

## Limits

- **Few independent days.** 47 days are 9 runs of dates, worth 2.5 equal ones. One run, 2 to 17 July, has 56% of the weight.
- **"Less than at one place" was asked after the score.** The plan had said what full sharing would give, about +0.47 to +0.50, and that it would be seen nearly always.
- 10 km is the distance of the recorders. Two whales can be nearer or farther, we do not know by how much.
- One whale heard at S6 now and at the canyon half an hour later is not caught by the pattern and would raise the likeness a little.
- Two kinds of recorder. S6 gives a pace from half a minute, the array from many minutes. Each is compared with its own mean.

**What would refute it:** a new season with recorders 5 to 15 km apart and 20 runs of dates or more in which the likeness is as large as at one place.

Data: [SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings) and [S1812G](../../SOURCES.md#s1812g-gulf-receivers), BOEM, Cornell University and Woods Hole Oceanographic Institution, through NOAA NCEI. [Commands](../../experiments/README.md#whales-10-km-apart-in-the-gulf-of-mexico).
