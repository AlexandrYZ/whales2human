# Where the two readers differed

109 of the 194 rows that either reader called `listener` or `reply` differ in the question, the plan, p, the limit, the sides or the direction. The rules below were written down after I had seen both readings, so also the p values, and before anything was counted.

- **R1.** Pace, timing and loudness of clicks are sounds: `reply`. Both readers had put row 406 there. Stopping to hunt is a move: `listener`.
- **R2.** One whale's move before another's call is a cue for a call: `reply`.
- **R3.** If a rule has several gates on p, the p that decided the verdict counts, not the first gate.
- **R4.** If a row prints a corrected p for the same test, it counts and not the first one.
- **R5.** A row that only corrects or rescores an earlier row keeps the first reader's `planned` = `no`, so that one test is not counted twice.

`decisions.csv` holds the rows settled by hand, each with its reason. In the other differing rows the first reader stands. For 235 and 242 I read the plan, both are two-sided as reader A had it. Rows 41 and 297 hold more than one planned outcome, as reader A had it. Most differ only between `one` and `unclear`, or in the direction of a one-sided test that did not pass. The program treats these alike, so **I did not open their pages**, which the plan had foreseen.

`python3 final.py` makes `final.csv` out of `a.csv` and `decisions.csv`.
