# T-NEW · Large sperm whales of the Gulf of Mexico do not come after small ones

If a large male finds females by listening for their clicks, small whales should be heard at a place before a large one more often than after it. **They are heard as often before as after.** In a planned test on fourteen recordings the lead of the small ones is **+0.04 (-0.06 to +0.13)**, where +1 is always before and -1 always after. If one large whale in five had come 2 to 8 hours after a small one, the lead would be +0.16. One in ten, +0.09, cannot be excluded.

Owner @abarsegov, with a Claude Code agent. [Plan](../../experiments/who-comes-first/plan.md) public in b08d5e97122 before the order was looked at, then one score. **Corrected on the same day:** 1,551 files of S9 from 2 April 2020 on are left out, because [they repeat recordings of S7 from 2018](../../SOURCES.md#srhgom-gulf-rockhopper-recordings), hour by hour backwards. That turns before into after. The verdict stays, the [first score](../../experiments/who-comes-first/first-score.txt) was +0.04 (-0.05 to +0.12). Same recorders as [pace hours apart](../../discoveries/pace-hours-apart.md).

| Hours with a small whale (up to 3.4 ms between pulses, about 10 m) | before a large one (4 ms or more, about 10.7 m) | after |
| --- | --- | --- |
| 1 to 3 hours | 12.2% | 10.3% |
| **1 to 12 hours, planned** | **9.2%** | **8.6%** |
| 25 to 72 hours | 7.1% | 7.0% |

461 hours with a large whale in 155 weeks at four stations, November 2018 to June 2020. S7 has no large whale. Four other limits of size or pace give -0.03 to +0.12, single stations +0.01 to +0.33, and 0 lies inside all of them ([output](../../experiments/who-comes-first/test.txt)). Summer 2018 at S1, S3 and S7, no vote: +0.09 (-0.41 to +0.58), too few small whales there to tell ([output](../../experiments/who-comes-first/summer.txt)).

**Do the two sizes come together?** Not shown either. Small whales are heard in 8.9% of the hours within 12 hours of a large one and in 6.4% three to ten days away, ratio 1.40 (0.98 to 2.02).

**Is the size read right?** Checked after the score. One half of a train alone reads as the other size in 15% of the large and 3% of the small ones. With only trains whose halves both lie within the limits the lead is +0.05 (-0.06 to +0.16) and the ratio 1.37 (0.99 to 1.91) ([program](../../experiments/who-comes-first/sure.py), [output](../../experiments/who-comes-first/sure.txt)).

**What this does not say.** That large whales do not listen. They may have found the others before they reached the recorder, which hears some kilometres. Size could be read in one of three trains of clicks, and in a crowd some sizes are wrong. This blurs an order, and the planted followers were not blurred in this way, so the real limit is somewhat weaker than one in five.

**What would reopen it:** several recorders a few kilometres apart, so that a whale can be followed on its way to another.

Replay: `cd experiments/who-comes-first && python3 first.py count`, `power`, `development`, `score`, `summer`, a few seconds each, and `python3 sure.py`. `count first`, `power first` and `score first` give the numbers published with the plan. Without the repeated files 20% of followers would be seen in 98% of tries, 10% in 52%. Source: [SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings).
