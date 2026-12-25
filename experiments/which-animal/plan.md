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
