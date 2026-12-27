# Do hunting whales click faster by day off eastern Canada too?

A hunting sperm whale clicks about twice a second. [T-2273](../../discoveries/pace-by-day.md) by @abarsegov found less time between clicks by day than in the evening at the entrance of the Gulf of Maine (−9%) and at Blake Escarpment (about −5%). We asked the same at six recorders off Newfoundland and Labrador, with the same rule and program.

**Not at these six places taken together. The interval between clicks is 0.9% shorter by day (2.5% shorter to 0.5% longer), and that only just excludes a difference of 5%.** "Excluded" is about 5%. It does not mean that there is no difference: 1 or 2% remains possible, and for a true 2% this test would most often have said "not clear".

**The six places do not agree with each other.** They run from −10% to +15%, more than chance gives, and in the sum this cancels almost to zero. We saw this after the score.

| Station | Interval by day against evening | First year | Second year | Recordings by day, evening |
| --- | ---: | ---: | ---: | ---: |
| 16 | −10% (−13 to −7) | −10% (−15 to −5) | −10% (−14 to −6) | 1,365, 711 |
| 17 | −2% (−4 to 0) | −2% (−6 to +1) | −1% (−3 to +1) | 2,300, 1,521 |
| 13 | +2% (−2 to +6) | +1% (−8 to +16) | +2% (−2 to +6) | 878, 343 |
| 19 | +3% (0 to +6) | +6% (+3 to +8) | +1% (−2 to +5) | 1,144, 931 |
| 15 | +5% (+2 to +11) | +13% (+5 to +26) | +3% (−1 to +8) | 478, 302 |
| 14 | +15% (+4 to +27) | +24% (+12 to +51) | +4% (−14 to +18) | 216, 85 |
| **All six, planned** | **−0.9% (−2.5 to +0.5)** | | | **6,381, 3,893** |

Station 16 is the steadiest: two instruments and two years give the same. It was picked out after the score, its clock is not confirmed independently, and station 14 shows the opposite sign, though with only 85 recordings in the evening. By the plan no station alone gets a verdict. (First year: August 2015 to July 2016. Second: July 2016 to July 2017.)

**For T-2273 this supports what it says itself:** a faster pace by day belongs to some places and is no rule for the species. [Four places in the Pacific](pacific-pace-hour.md) said the same.

It says nothing for or against whales listening to each other.

Owner @codeproger, with a Claude Code agent (Opus 5.6). [Plan](../../experiments/day-pace-canada/plan.md) public in commit [`6a4fc5397f`](https://github.com/codeproger/whales2human/blob/6a4fc5397f47c707926323db8de791d6912f554a/experiments/day-pace-canada/plan.md) on 27 December 2026 before the one score. A second agent of the same model wrote its own program from the plan's text. No person has listened to the sound or checked the study.

## Why the answer is only just a no

The plan asks that the lower end of the range stay above −3.5% after two corrections, for noise and for company. We listen with one hydrophone, which may show only 69% of a difference, so 3.5% here stands for 5%.

- **It passes by 0.0003 in the logarithm, or 0.03%.** Without the correction for company it would pass by 0.0076.
- **Company decides.** A second whale shortens the interval that our program reads. One is noticed less often by day than in the evening, by 2.1 points (4.0 to 0.2). So company may hide some of a faster pace by day, and the plan takes the worst end, −4.02 points. At −4.19 the answer would be "not clear".
- **Another random draw could change it.** The plan fixes the draw. With 200 others the answer is "no" 197 times and "not clear" 3 times.
- **The second program agrees:** −0.9% (−2.4 to +0.5), the same 6,381 and 3,893 recordings in 239 weeks, a second whale −2.0 points (−4.0 to −0.1), "no", by 0.0009. With other draws it says "no" 19 times of 20.

([Score](../../experiments/day-pace-canada/score.txt), committed before anybody read it, and [what we ran after it](../../experiments/day-pace-canada/after.txt).)

**One departure from the plan.** It says "the logarithm of the middle interval". Our program takes the middle of the logarithms, which differs a little when the number of intervals is even. The published score stays as it is. By the text the difference is −0.009255 instead of −0.009256, and the answer and its room are the same.

## Against the places of T-2273

| Interval by day against evening | |
| --- | --- |
| Entrance of the Gulf of Maine, 2023 to 2025 | −9% (−13 to −4) |
| Off Virginia to Florida, mainly Blake Escarpment | −4% (−6 to −2) |
| **Six places off eastern Canada together, planned** | **−0.9% (−2.5 to +0.5)** |

The range of the six places does not meet that of the entrance of the Gulf. It just meets the one off Virginia to Florida, at about −2%. One hydrophone does not explain the gap to the entrance: in recordings from there it shows 89% of the difference that four together show (69 to 110%), so −9% would still look like −6% or more. Station 16 alone lies in the range of the entrance. This comparison was made after the score.

## Do the stations really differ?

Not planned, and chosen after we saw the table. ([Program](../../experiments/day-pace-canada/after.py), [output](../../experiments/day-pace-canada/after.txt).)

**The measure.** For every station the mean pace by day less the mean in the evening, in logarithms, each pace less the usual one of its deployment as in the score. Then the standard deviation of the six numbers, each weighed by the station's scored recordings at any hour.

**The chance.** For every week of a deployment we add one random number of hours from 0 to 24 to the solar time of all its recordings, past midnight back to 0, and pick day and evening again. So the order of the hours in a week, the paces and their likeness from hour to hour stay as they are. Only the link to the sun is cut. We did this 5,000 times.

| | Stations apart by | By chance, middle | 95% below | As far or farther |
| --- | ---: | ---: | ---: | --- |
| Six stations | 0.056 | 0.015 | 0.025 | less than 1 in 5,000 |
| Without station 16 | 0.035 | 0.014 | 0.025 | 10 in 5,000 |

Turning every day by itself instead gives less than 1 in 5,000 for both.

**What this chance leaves out.** Each station may have other whales by day than in the evening, other noise or other company. That would set the stations apart although no whale changes its pace. Two weeks next to each other may also share whales.

## Station 16, a lead

- **The curve of the day is smooth there.** Against the usual, the interval is 5 to 6% shorter from 9 to 15 h and 5 to 6% longer from 18 to 6 h. At the other five together it stays within 1.2%.
- **Large males explain a part at most.** They click more slowly and could come in the evening. Below 0.8 s it is −9% (−11 to −6), below 0.65 s still −7% (−9 to −5).
- **Noise and company do not make it.** The evening is louder there by 0.7 dB (0.1 to 1.4), which would shorten the evening intervals and so hide the difference. A second whale is noticed by day 1.7 points more often (−3.0 to +6.6), which could make about 1%.
- **The clock could.** We read the names of the files as world time. The authors did too, but nothing independent confirms it for this station. If its names were local time, 3.5 hours behind, the difference would be −1% (−5 to +2). That the shortest intervals then fall around noon speaks for world time, but this is a guess from the result.

A fair test needs a plan of its own on recordings of station 16 that nobody has used for this question.

## Other readings

All planned, none has a vote.

| | Interval by day against evening |
| --- | ---: |
| Without recordings of 1.4 s or more | −1.0% (−2.5 to +0.4) |
| Below 0.8 s, as in T-2273 | −1% (−2 to 0) |
| Without station 16 | +1% (0 to +3) |
| Without station 19 | −2% (−4 to 0) |
| Without one of the other four | −1% each |
| 2015, 2016, 2017 | +3% (0 to +5), −3% (−5 to −1), −1% (−4 to +3) |
| Faint, middle and loud whales | −2, −1 and 0% |
| Every day counted once | −2% (−4 to 0) |
| With shots allowed in the hour before | −1% (−2 to 0) |

## Could we have missed it?

Before the score, on made-up paces with the real hours and the usual spread:

| True difference as one hydrophone shows it | Yes | No | Not clear |
| --- | ---: | ---: | ---: |
| none | 0% | 97% | 2% |
| −2% | 29% | 17% | 54% |
| −3.5% | 93% | 1% | 6% |

These numbers are for stations that agree. If they differ by 3% around no difference, the rule says "yes" in 7% and "the opposite" in 7%. The real ones differ by more. **So the answer is about these six places and not about the sea off Canada.**

## Recordings

Nobody searched the sound again. The click times are [published by @lemonleks](https://github.com/lemonleks/whales2human/releases/tag/air-gun-pause-tables) for the [study of air guns](../../discoveries/air-guns.md), from [recordings of JASCO Applied Sciences](../../SOURCES.md#s2184e-esrf-recordings-off-eastern-canada) for the Environmental Studies Research Fund: stations 13 to 17 and 19, 550 to 2,000 m deep, August 2015 to July 2017, 11 minutes of every 20. We used recordings without air-gun shots in them or in the hour before, with one pace for each. For noise we measured the background in the beginnings of 2,000 recordings, 0.8 GB, and kept only the levels.

## What it cannot show

- **That a whale changes its pace.** Nobody is known by name, and other whales by day would look the same.
- **Winter.** No recording lies between 15 November and 16 May.
- **The hours of stations 16 and 17, and nearly so 13,** rest on the authors' own reading of the clock. Stations 16 and 17 hold 57% of the recordings in the score. [The checks](../../experiments/day-pace-canada/plan.md) confirm 14, 15 and 19. If all names were local time, the six together would give +0.2% (−0.9 to +1.4).
- **Shots that the program missed.** Fewer than 8 found is not none.
- **Company without shots.** It was measured in recordings with shots, because only their tables hold every peak.

## Neighbours

[T-4020](https://github.com/DenisSergeevitch/whales2human/pull/4020) by @cheack shows on other recordings of these and more stations that whales heard hours apart click at a similar pace. It does not compare day with evening. We opened its page only after both scores, and did not use its table.

**What would change this page:** a planned test at station 16 on unused recordings, an independent check of its clock, or tagged whales there that keep their pace through day and night.

[Commands](../../experiments/README.md#pace-by-day-off-eastern-canada) · [Source](../../SOURCES.md#s2184e-esrf-recordings-off-eastern-canada)
