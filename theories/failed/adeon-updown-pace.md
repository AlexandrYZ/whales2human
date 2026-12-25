# T-TBD · At one depth, whales going up do not click 10% faster or slower than whales going down

**Refuted as planned, at one site.** Two studies on tags disagree: at a given depth a hunting sperm whale clicked 10% faster on the way up in one, and 15 to 18% slower in the other.
On three seasons of seafloor recordings at Blake Escarpment, whales going up and whales going down at the same depth on the same day click alike: **+0.2% (−3.1% to +4.5%)** in the interval between clicks, over 1,622 tracks on 128 station-days.
A shared difference of 10% is excluded in both directions. **The three seasons disagree**: 2018-2019 alone shows whales going up 4.4% faster, the two others 4 to 7% slower. Each season is one deployment, so we cannot tell a change in the whales from a change in the instrument.

@apodgaiko with Claude Code (Claude Fable 5.2, high) · [#TBD](https://github.com/DenisSergeevitch/whales2human/pull/TBD) · scored 25 December 2026 · [Plan, committed before the score](../../experiments/adeon-updown-pace/plan.md) (`bbf19008`) · [Blind design run](../../experiments/adeon-updown-pace/design.txt) · [Output](../../experiments/adeon-updown-pace/output.txt) · [Every station-day](../../experiments/adeon-updown-pace/days.csv) · [Replay](../../experiments/README.md#pace-on-the-way-up-and-down)

**Planned test on reused recordings.** The tracks, depths and paces are @abarsegov's tables from the [ADEON archive](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), with the [range corrected](../../experiments/adeon/range-fix.md) in [#2272](https://github.com/DenisSergeevitch/whales2human/pull/2272). Every recording was scored before for other questions. The pace of a whale was not set against its own direction before. This is Stage 3 · Caller: one whale's clicks against its own movement. No listener is tested, and no check of the progress bar is passed.

## The test

A track is one whale in one recording of a few minutes. Its depth comes from the echo of its clicks off the surface, minute by minute. A track goes **down** if its depth grows by 0.30 m/s or more, **up** if it shrinks by as much, and is **level** otherwise. Its pace is the median interval between its clicks.
The score Δ is the natural logarithm of the pace of whales going up less whales going down, after the day, the 50 m depth band and the depth are taken out. Negative means faster clicks on the way up. The limit `K*` is 0.10, the size of the lead in [T-2463](../current/ascent-descent-click-pace.md).

| | Result |
| --- | --- |
| Tracks | 1,622 on 128 station-days: 625 down, 169 up, 828 level. 49 days have both up and down |
| **Δ, up less down** | **+0.002 (−0.032 to +0.044)** |
| Needed for a verdict of "direction matters" | interval excludes 0; a difference of ±0.10 is the size looked for |
| Decoys, 2,000 rotations of the paces inside each day | mean +0.001, sd 0.015, −0.050 to +0.048. 1,763 as far from 0 as the real value, p = .88 |
| Each station-day left out | −0.012 to +0.008. Below 0 in 4 of 128 |
| Without the two heaviest days, 10 and 11 September 2018 | +0.003 (−0.036 to +0.051) |
| Forecast of each day from the other days | squared error 26.347 without direction, 26.433 with it: 0.33% worse (0.14% to 0.49% worse). Better on 43 days, worse on 58 |

The interval is 95% and resamples station-days 4,000 times. It lies inside ±0.10, and it holds 0. By the [rule of the plan](../../experiments/adeon-updown-pace/plan.md#rule) that is **refuted**: direction does not change the pace by 10% at one depth.
The sign of Δ is not stable and carries no weight: it is positive with every day in and negative without 6 July 2020 alone.

## The seasons disagree

| Season, recorder | Δ | Tracks: down, up, level | Station-days |
| --- | --- | --- | ---: |
| 2017-2018, AMAR501 and AMAR508 | +0.039 (−0.008 to +0.119) | 192, 58, 200 | 37 |
| 2018-2019, AMAR384 | **−0.045 (−0.076 to −0.017)** | 272, 81, 329 | 53 |
| 2019-2020, AMAR705 | +0.067 (−0.039 to +0.164) | 161, 30, 299 | 38 |
| All without AMAR384 | +0.042 | | |
| All without AMAR501 | −0.006 | | |
| All without AMAR508 | +0.000 | | |
| All without AMAR705 | −0.013 | | |

**The pooled value near 0 is an average of one season below 0 and two above it.** In 2018-2019 the interval excludes 0: whales going up clicked 4.4% faster there, which is the direction of T-2463 at less than half its size. The two other seasons lean the other way, and their intervals reach beyond +0.10.
The plan foresaw this case only in its rule for a confirmation, which asks for one sign in two of three seasons. It did not plan a test of whether the seasons differ. With three seasons, one interval that excludes 0 is not rare: in the blind runs the interval excluded 0 in 18 of 300 sets with no link at all.
A season, a recorder and a deployment are the same thing in these tables. A real change between years, other whales, and a depth that is read a little differently by each recorder would all look like this.

## Depth zones

T-2463's lead concerns the upper 75% of a dive. Our tracks do not show the bottom of a dive. The plan took 600 m as the stand-in, 0.75 of the depth where level whales gather near the sea floor.

| Zone | Δ | Tracks going up |
| --- | --- | ---: |
| Above 600 m | −0.005 (−0.051 to +0.051) | 100 |
| 600 m and deeper | +0.014 (−0.018 to +0.050) | 69 |

Above 600 m the interval lies inside ±0.10: **refuted** by the plan's rule for the zone. It does not exclude ±0.05.

## Against the two tag studies

| Study | Its value | Our interval |
| --- | --- | --- |
| T-2463, upper 75% of a dive, found after its score | −0.100 (−0.132 to −0.064) | above 600 m −0.051 to +0.051: the two do not meet |
| T-2463, all depths, planned | −0.024 (−0.043 to −0.005) | −0.032 to +0.044: they overlap |
| [T-2465](transit-click-pace-replication.md), all depths | +0.183 (+0.054 to +0.341) off Norway, +0.154 (+0.111 to +0.199) for one whale off the Azores | −0.032 to +0.044: below both |

Our interval lies inside the band of ±0.05 that T-2463 planned as "no difference". It does not exclude 0.03, T-2463's lowest value of interest, on either side.
These are different comparisons. The tag studies compare the way down and the way up of one dive of one whale. We compare different whales of one day. So the table shows that the large values of the tag studies do not appear between whales at this site. It does not show that the tag studies are wrong.

## Reported without a vote

All planned in advance. Point values of Δ.

| Change | Δ | Tracks |
| --- | ---: | ---: |
| Raw difference of means, moving tracks | −0.027 | 794 |
| Day taken out, depth not | −0.049 | 1,622 |
| Depth taken out, day not | +0.019 | 1,622 |
| Without level tracks | +0.036 | 794 |
| With vertical speed, in m/s without sign | +0.014 | 1,622 |
| With ln range | +0.003 | 1,622 |
| With ln of the number of whales in the recording | +0.003 | 1,622 |
| Tracks with a clear pulse spacing | +0.029 | 311 |
| The same with ln pulse spacing, for body length | +0.027 | 311 |
| Means taken out per recording | +0.001 | 1,622 |
| Means taken out per day and 50 m band | +0.010 | 1,622 |
| Three minutes of depth or more | −0.003 | 1,183 |
| Recordings in which every echo fits | −0.019 | 904 |
| 150 m and deeper | +0.010 | 1,452 |
| Moving from 0.2 m/s | −0.001 | |
| Moving from 0.5 m/s | −0.017 | |
| Interval from 76 whole weeks instead of days | −0.030 to +0.051 | 1,622 |

**Depth does the work.** On the same day, without depth, whales going up click 5% faster. Whales going up are deeper (median 522 m against 320 m for whales going down), and deeper whales click faster (median pace 0.65 s above 300 m, 0.57 s at 600 m and deeper, all tracks). With depth in the model the difference is gone. On 49 days with both kinds the raw mean of the whales going up is the faster one on 28 and the slower one on 21.
No version reaches 0.05 in either direction. The largest, +0.036, drops the level tracks, which the plan kept because they sharpen the values of days and bands.

## Days that go against the pooled value

Raw means of ln pace per day, up less down, without depth. Days with three or more tracks each way.

| Station-day | Down, up, level | Up less down | Share of the weight |
| --- | --- | ---: | ---: |
| 6 July 2020 | 25, 7, 58 | +0.227 | 5.7% |
| 21 June 2020 | 3, 3, 8 | +0.184 | 1.3% |
| 17 February 2018 | 5, 3, 0 | +0.151 | 1.4% |
| 3 May 2020 | 28, 3, 2 | −0.213 | 2.4% |
| 31 October 2019 | 18, 10, 16 | −0.185 | 4.8% |
| 2 November 2019 | 15, 3, 14 | −0.148 | 2.2% |

Single days differ by 15 to 23% in both directions. Of 18 such days, 14 are below 0 before depth is taken out. [`days.csv`](../../experiments/adeon-updown-pace/days.csv) has all 128.

## Found after the score

- **The interval is wider than the blind runs foretold.** Its half-width is 0.038. The blind design gave a median of 0.025, a 95th percentile of 0.031 and a largest value of 0.041 in 300 sets. It stayed below the 0.050 that the rule needs, so the verdict is decided as planned. The likely reason is that the blind sets shuffle what is left of a pace among the tracks of a day, which makes direction matter equally little on every day. The real days and seasons differ. This reason is inferred, not tested.
- **Season, recorder and deployment are one thing.** The plan lists "each recorder in turn" and "each season alone" as two looks. They are nearly the same look: 2018-2019 is AMAR384, 2019-2020 is AMAR705, 2017-2018 is AMAR501 and AMAR508.
- **Is the direction read the same way in every season?** The season 2018-2019 has no table of rates or windows to check its minute against, as the plan says. Two facts speak for the same reading, both free of pace: whales going down outnumber whales going up by 3.3, 3.4 and 5.4 to one in the three seasons, and whales going up are the deeper ones in each (663, 451 and 484 m against 395, 279 and 295 m). A minute table that ran backwards would turn both around. The counts are in the design run. The depths were looked at after the score.

## What this does not rule out

- **A difference inside one dive of one whale.** That is what the tag studies measure. Here a whale going up and a whale going down are different tracks, and they can differ in body size and in what they are doing.
- **A difference below 5%**, and a difference that changes sign between seasons or places.
- **Other sites.** All tracks are from Blake Escarpment. The same whales may be heard on several days, so 128 station-days are fewer than 128 independent groups of whales.
- **Whales that go up in silence.** Only clicking whales have a track. Whales going up are a quarter as many as whales going down.
- **A change of pace inside a track.** The pace is one number per track.
- **Who clicks.** A track is a train of clicks from one bearing, and its depth comes from the echo of the same clicks. Two whales on one bearing would blur both.

No listener, no cause and no meaning are tested.

## Counted twice

[`recount.py`](../../experiments/adeon-updown-pace/recount.py) is a second program written from the plan. It shares no code with the first. It splits the tables by hand, keeps every track and cross product as an exact fraction, takes logarithms to 40 digits and solves every point value exactly. It gives the same 1,622 tracks, the same verdict and the same value for each of 96 entries of [`results.json`](../../experiments/adeon-updown-pace/results.json) (largest difference 4.9e-16) and for every row of `days.csv`, and prints `PASS`.
Both programs are by the same owner and agent. A recount by another person is still open.

## Next

Test the seasons against each other with a rule written first: is Δ of 2018-2019 different from Δ of the other deployments, on recordings of a fourth deployment or another site? Fails if the difference between deployments has an interval that holds 0.
The stronger test stays T-2465's: more tags with depth and clicks, where the way down and the way up belong to one whale.
