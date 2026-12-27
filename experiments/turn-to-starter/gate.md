# Gate: does a whale that "begins to click" in the tables really begin?

Written 27 December 2026, before any sound was opened for this. It comes before the plan of the test, whether hunting whales turn towards a neighbour that begins to click.
No course, pace or loudness of a listener is read here. Listeners are only counted.

**Why.** In the tables of [T-2986](../../tools/whale-minutes.md) a whale begins when its clicks rise above a threshold. It may have clicked before, turned away from the recorder.
[T-2121](../../theories/failed/quiet-sectors.md) looked for such quiet clicks with a detector for single clicks and missed all 171 planted trains. Here all four
hydrophones are added up in the direction of the whale, and a whole train is looked for, not a click.

**A beginning** ([`begin.py`](begin.py)): 20 clicks or more within 4 degrees in a minute, 10 steady intervals, a pace under 1.4 s, and at most 3 clicks within 6 degrees in the minute before.
Days of other animals and recordings whose array does not fit are left out, as are those with coda-like runs.

**The search** looks at the 60 s before the first click, in the direction of the minute after it. It gets the sound, that direction and the pace after the beginning, nothing about any listener.

**Recorder:** `BLE2018-384` only. Rules are made in its odd weeks (days since 1970 // 7): 20 weeks, 431 beginnings in 243 recordings. The even weeks, 23 with 841 beginnings in 469 recordings,
are opened once, when the program is fixed.

**Planted trains.** 150 recordings of the even weeks, the minute before one beginning in each. Into it goes a minute of a real whale of another recording, 22 dB or louder, with its own rhythm and pauses,
cut out click by click on all four hydrophones and made fainter. The search gets the direction of that whale in the minute *after* the piece, so its way in between counts as it would in the test.
The direction is 20 degrees or more from every whale followed anywhere in that recording and from every bunch of clicks (8 within 4 degrees in one minute). So a real faint whale there is unlikely, and what is
"found" with nothing planted is an error of the search. Levels are those that the tables give to a click. The tables need 11.8 dB.

| | To pass |
| --- | --- |
| A. Found when the middle click lies at 5.8 dB, 6 dB below the threshold | 80% or more of 150 |
| B. "Found" in the same places with nothing planted | 10% or less |
| C. Listeners left in the 31 other deployments, N, and share of beginnings among the clean ones that are still none, d | N of 1,000 or more, and N (1 − d)² of 910 or more |

Also told: 8.8 and 2.8 dB. **For C** the search runs on the 841 real beginnings. One is *clean* if nothing is found before it and its own clicks lie 8 dB or more above the faintest of the three
levels that passes A. Whales that were followed on lose 8 dB from one minute to the next in 1 to 13% of minutes, more often the louder they are (tables of T-2986, whales followed through, so this may be
too low). The share of clean ones, by loudness, times the 2,897 listeners of the others by loudness is the forecast N.

**What stays dirty, d.** Two parts, both by loudness of the beginner. (1) Missed by the search: with A as the share found of planted trains and B as the false ones, a share F of beginnings with something found
means that p = (F − B) / (A − B) had clicked before, and p (1 − A) of all slip through. (2) Fainter than the search can hear: of the falls from one minute to the next that take a followed whale out of the tables, the share that
would take it below the search as well. It comes from whales of 24 dB or more, whose falls can be seen. The power counts with d: a whale that had been clicking all along is no news, so 10% that turn become 10% × (1 − d).
With 1,000 clean listeners the test sees 10% that turn straight to the neighbour in 64 of 100 tries, by the error of [T-3112](../../theories/failed/silent-neighbour.md). N (1 − d)² = 910 is 60 of 100.

**The sieve knows nothing of the listener,** neither its direction nor its loudness. But a loud listener could hide the beginner, and then more beginnings would pass as clean beside loud listeners. So on the odd weeks A is
told apart for recordings whose loudest whale of that minute is loud and faint. If they differ by more than 10 points, *clean* will also ask that a faint train planted in that very minute and direction is found.

**If B fails,** I look at ten of the false finds by eye and say what they are, before anything else.

**All three or no test.** One run, no second set of rules on the even weeks. If A and B hold and C does not, the share of beginnings that are none is still told.

## Fixed on 27 December 2026, after the odd weeks and before the even ones

The program is [`gate.py`](gate.py) with [`train.py`](train.py). It ran on the odd weeks as it will on the even ones ([output](results/odd/tell.txt)). Settled there, or not said above:

- **A train is found** with a score of 3.6 or more if its clicks, all added up, come from within 5 degrees of the direction asked for. Without the second rule something was found in 66% of places 15 degrees
  beside a followed whale, with it in 15%.
- **The last 10 s before the first click do not count,** for planted trains either. In a sixth of the finds the whole train lay there: such a whale did begin, only a little earlier and fainter.
- **The lean of the recorder** changes three times in October and November 2019 ([`moved.csv`](../whale-minutes/moved.csv)). My first version overlooked it and lost every fifth train.
- **Other directions in the same sound.** For each beginning the search also runs in the directions 45, 90 … 315 degrees to the side, if at most 3 clicks lie there and it is 15 degrees or more from the
  beginner. This tells how often something is found where nobody begins. It has no vote.
- **Loud listeners.** At 5.8 dB planted trains are found in 83% of 48 recordings where no whale was followed in that minute, in 91% of 22 where the loudest was under 20 dB, and in 80% of 10 where it was louder.
  The last two differ by 11 points, on ten recordings one train. By the rule above *clean* must then also ask that a faint train planted in that minute and direction is found. This is not in the program yet.
  It can take false beginners away but adds no true one. So N (1 − d)², which is the true ones times (1 − d), can never rise above N (1 − d), the true ones left. **If N (1 − d) is under 910, C fails with or without it.**
  If it is 910 or more, nothing is decided before the demand is added as written above and C is counted again.

**What the odd weeks say.** A 85%, B 8%. A faint train lies before 56% of the beginnings, in turned directions in 11% or less. N (1 − d)² is 609 and N (1 − d) is 879, and 910 are needed. **So I expect C to fail** and no test of turning to follow.
The even weeks are opened all the same, once, for the verdict and for the share of beginnings that are none. That share was seen on the odd weeks first, so the even ones are its test: **I expect between 45 and 65%.**

## Added while the even weeks were being computed and before their output was read

The gate does not change. This is a question of use: which beginnings of the tables can be taken as they are, without the sound? Looked for in the odd weeks only:

| Beginnings of the odd weeks | How many | A faint train before |
| --- | --- | --- |
| all | 431 | 56% |
| 18 dB or louder | 94 | 36% |
| no click at all within 6 degrees in the 60 s before | 227 | 43% |
| both | 58 | 22% |

**One rule to be tested on the even weeks:** both conditions together. I expect a faint train before fewer than 35% of these beginnings, and a share at least 15 points lower than among the other beginnings.
In turned directions 11% are found, so 22% is not yet 22% false. Conditions looked at and not chosen: 20 and 22 dB, no click in 120 s, exactly 1, 2 or 3 clicks, the distance to the nearest followed whale.
