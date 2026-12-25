# Plan: does our own method make whales in company click faster?

Written on 2026-12-25, before any slope of a planted whale was seen. Owner @abarsegov, with a Claude Code agent.

## Why

[T-2564](../../../discoveries/crowd-pace.md) says that hunting whales leave less time between clicks where more of them are heard: -2.6% for each doubling off Virginia to Florida, -2.3% in the Gulf of Mexico (only even tracks). The page names a weak point that we never tested: **when many whales click at once, the program may mix up their clicks, and a mix has shorter intervals.** Off Virginia to Florida the share of tracks that are not even grows from 8% for whales alone to 27% in large companies, as mixing would make it.

@cheack asks the same of single hydrophones at other places in [#2864](https://github.com/DenisSergeevitch/whales2human/pull/2864), with seas made up from nothing. Here the recordings, the crowd and the noise stay real, and only one whale at a time is ours.

## The test

Each published whale is taken out of its recording, and a **whale of known pace** is put in its place, for the same minutes. The programs that made the published tables then look for it.

- **The planted whale** is the click train of a real whale that was alone, from another recording as a rule: its times, its loudness and its scatter in angle. It is stretched by a few percent to an interval that is drawn from the even whales of the same recorder, **without regard to company**.
- **Where it is put**, for the same whale three times:

| Place | Off Virginia to Florida | Gulf of Mexico |
| --- | --- | --- |
| **anywhere** | any direction | any angle |
| **beside** | 10 degrees (sd) from another whale of the recording | 0.04 in sine (sd) from another whale heard then |
| on top, no vote | 2 degrees (sd) | 0.008 in sine (sd) |

A whale that was alone has nobody to be put beside and goes anywhere. So "beside" makes mixing grow with company as much as it can.

- Of two clicks within 10 ms the louder one is heard.
- It is heard if a track that counts as a whale has at least half of its clicks from it.
- Company is that of the published whale.
- Two planted whales for each of 8,459 published ones off Virginia to Florida, eight for each of 1,010 in the Gulf of Mexico.

**The method alone** makes the slope of the heard interval on company. The true slope is zero. This holds everything that the way of counting does: mixed clicks, lost clicks, and slow or fast whales that are missed more often in a crowd.

**What is left** = published slope - slope that the method makes. 95%, the same days drawn for both, 4,000 times. Only even tracks, planted and published.

| Verdict, for each sea | If |
| --- | --- |
| **Stands** | what is left lies below 0 for "anywhere" and for "beside" |
| **Not shown** | it holds 0 for "anywhere" |
| **Depends on where the whales are** | anything else |

With "not shown" the finding is withdrawn for that sea in the README and on its page.

**Can the test see a slope at all?** The same run with intervals that do fall with company, by 2.6% and 2.3% for each doubling. We report what comes back.

## Already seen

- The published slopes, all of them.
- For lone planted whales off Virginia to Florida in recordings from which the real whales had been taken out: 94 to 98% are heard at every interval from 0.40 to 1.3 s, and 2 to 8% of these get an interval wrong by 5% or more. So we expect little from missed slow whales there.
- In made-up seas off Virginia to Florida, with several numbers of whales and distances: the share of tracks that are not even stays at 2 to 9%, below the real 8 to 27%. How the pace went with company there was not computed.
- Trial runs of these programs on 60 recordings and 20 files, without looking at a slope: 86% and 79% of the planted whales are heard "anywhere", 71% and 57% "beside", 51% and 57% "on top".

**We expect** "stands" off Virginia to Florida. In the Gulf of Mexico, where eight clicks in a minute are enough for a track, we do not know.

## What it cannot tell

- Whales that are never heard, in company or alone, are missing here as in the published tables.
- The other whales of the recording may be mixed up already. Their number is taken as published.
- If large slow whales hunt alone, the slope is real and says nothing about company. This plan is only about the counting.
