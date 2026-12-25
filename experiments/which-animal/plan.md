# Plan: were they sperm whales on the days that carry our findings?

Written on 25 December 2026, 16:57 UTC, before any score by kind of day. Owner @abarsegov, with a Claude Code agent.

**Why.** Our findings say that sperm whales that hunt within the same hours share a course, a depth and a click pace. We told species by rhythm and pitch. Pilot whales hunt by clicks too, live in tight groups and travel together. A few days of theirs could make a "shared course" or a "shared depth" that says nothing about sperm whales. No page of ours asks this. @lemonleks has now sorted the days by animal ([#2986](https://github.com/DenisSergeevitch/whales2human/pull/2986)). At Blake Escarpment 33 of 171 days look like other animals. @DenisSergeevitch [checked that label](https://github.com/DenisSergeevitch/whales2human/pull/2986#pullrequestreview-6508693476): there about 2 such days would be expected by error alone.

**Kinds of days**, by place and date ([table](kinds.csv), copied from #2986):

- **Doubtful:** #2986 calls the day `other` (under 15% of its whales show the pulses of a sperm whale click, and the clicks are high), or JASCO's hourly list marks pilot whales in an hour we used.
- **Sure:** not doubtful, and #2986 calls it `sperm` or JASCO marks sperm whales.
- **Open:** the rest. In 2017-2018 the sound ends at 4 kHz, so pulses cannot be read, and only JASCO's list helps.

**Tests.** All thirteen planned scores of ours from these recorders that had held, each as sums by day ([days.csv](days.csv)). A score is the sum over all days by the weight over all days.

| Rule | What counts |
| --- | --- |
| **Planned** | The score without the doubtful days. It **stands** if the interval from 10,000 draws of days stays on its side of 0 |
| Strict, no vote | The sure days only |
| Both | "Lost more than half" is said if the score falls below half of its published size |

Beside each: the interval widened for few days as in [#2716](https://github.com/DenisSergeevitch/whales2human/pull/2716), and the score of the days left out. **Against chance:** as much weight is left out on days drawn at random, 2,000 times. If fewer than 5% of these give so low a score, the kind of day matters, and the page of that finding says so, whether it stands or not.

**What is known and what not.** All scores over all days are published, and the days themselves are in our tables. We have counted days and weights by kind ([output](count.txt)). No score by kind has been seen. One thing we know from the page: 3 May 2020, 30 whales and `other`, is a heavy day of "side by side" and shows no common course.

**Can it fail?** Yes. Doubtful days hold 37 and 40% of the weight of the depth at Savannah Deep and Wilmington, 22% of "side by side", 14% of the pace there, and 2 to 15% of the rest. Off Cape Hatteras there are none, so only the strict rule says something. If the kind did not matter, the planned rule would keep a finding in 95 to 100% of cases ([output](power.txt)). So a finding that falls has a reason.

**A finding that does not stand** gets this in the first lines of its page, and its README row is changed.

**Cannot say:** that every whale on a sure day is a sperm whale. Two kinds can click on one day. And the label is by day: far sperm whales have blurred pulses and can make a day look doubtful. That costs weight and does not make a likeness.

**Not asked:** the entrance of the Gulf of Maine. There 20 of 443 days are `other`, as many as error alone gives. Inside the Gulf and in the Gulf of Mexico nobody has sorted the days.

## Outcome of the first step, 25 December 2026, 16:59 UTC

Scored once with the program of 7fa5c992ee9 ([output](score.txt)). **All eleven scores with doubtful days stand without them by the planned rule.** The two from Cape Hatteras have no doubtful day. Ten hardly move. **One loses more than half: going down or up together, from +0.152 to +0.071 (0.015 to 0.135).** Of 2,000 random choices of days with as much weight none, or nearly none, brings it so low. The doubtful days hold 6% of the weight and give +1.37. We looked which ones: 3 May 2020 at Blake Escarpment (a quarter of the whole sum), 30 August 2018 at Wilmington and 28 April 2018 at Blake Escarpment.

## Second step, planned on 25 December 2026, 17:04 UTC

The published test of "down or up together" had two parts. The second, more alike than whales three days apart, cannot be made from sums by day. And one surprise among eleven may be luck. So [`updown.py`](updown.py) runs the published program on the tracks themselves. Counts by kind have been looked at ([output](updown-count.txt)), no score.

- **A. The published test without doubtful days**, 2017-2018 and 2019-2020. It **holds** if the interval is above 0 **and** the score is above 95% of 100 draws with second whales from three days away or more. What is usual at a depth is taken from the kept days only.
- **B. The season in which we had found it, 2018-2019.** It had no part in the first step. Doubtful are 10 of 33 days with 24% of the weight. **Prediction: without them the score falls, lower than after 95% of random choices of days with as much weight.** If it does, other animals carry a good part of this likeness in all seasons. If not, the first step may be luck, and we say so. The lander that moved in autumn 2019 has its [corrected tracks](https://github.com/DenisSergeevitch/whales2human/pull/2968) here.
- **Without a vote:** the doubtful days alone, second whales 0.2 to 1.5 hours away, widened intervals.

## Outcome of the second step, 25 December 2026, 17:07 UTC

Scored once with the program of 0afb2362572 ([output](updown.txt)).

- **A does not hold:** +0.063 (+0.004 to +0.135), and 95% of draws with whales three days away lie below +0.080.
- **B came out as foretold, narrowly:** from +0.187 to +0.124, as low after 4.2% of random choices of days. Our limit was 5%.

**Looked at afterwards, about 17:12 UTC, no vote:** with the shape, vertical and lean of the recorders by @lemonleks the test A holds, +0.137 (+0.053 to +0.256) against +0.111 ([output](updown-vertical.txt)). We had written "taken back" on our pages by then and changed it to "undecided" before the pull request was opened.
