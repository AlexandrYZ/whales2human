# T-NEW · Large sperm whales of the Gulf of Mexico do not come after small ones

If a large male finds females by listening for their clicks, small whales should be heard at a place before a large one more often than after it. **They are heard as often before as after.** In a planned test on fourteen recordings the lead of the small ones is **+0.04 (-0.05 to +0.12)**, where +1 is always before and -1 always after. If one large whale in five had come 2 to 8 hours after a small one, the lead would be +0.16. One in ten, +0.09, cannot be excluded.

Owner @abarsegov, with a Claude Code agent. [Plan](../../experiments/who-comes-first/plan.md) public in b08d5e97122 before the order was looked at, then one score. Same recorders as [pace hours apart](../../discoveries/pace-hours-apart.md).

| Hours with a small whale (up to 3.4 ms between pulses, about 10 m) | before a large one (4 ms or more, about 10.7 m) | after |
| --- | --- | --- |
| 1 to 3 hours | 12.1% | 10.3% |
| **1 to 12 hours, planned** | **9.2%** | **8.5%** |
| 25 to 72 hours | 7.0% | 7.0% |

465 hours with a large whale in 158 weeks at five places, November 2018 to June 2020. Four other limits of size or pace give -0.04 to +0.12, single places +0.01 to +0.33, and 0 lies inside all of them ([output](../../experiments/who-comes-first/test.txt)). Summer 2018 at S1, S3 and S7, no vote: +0.09 (-0.41 to +0.58), too few small whales there to tell ([output](../../experiments/who-comes-first/summer.txt)).

**Do the two sizes come together?** Not shown either. Small whales are heard in 8.8% of the hours within 12 hours of a large one and in 6.3% three to ten days away, ratio 1.40 (0.98 to 1.97).

**What this does not say.** That large whales do not listen. They may have found the others before they reached the recorder, which hears some kilometres. Size could be read in one of three trains of clicks, and in a crowd some sizes are wrong. This blurs an order, and the planted followers were not blurred in this way, so the real limit is somewhat weaker than one in five.

**What would reopen it:** several recorders a few kilometres apart, so that a whale can be followed on its way to another.

Replay: `cd experiments/who-comes-first && python3 first.py count`, `power`, `development`, `score`, `summer`, a few seconds each. Source: [SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings).
