# T-2859 · Does a hunting whale hold back its slow clicks beside another? The planned test held, but most of its "whales" may not be sperm whales

Male sperm whales make *slow clicks*, loud ones, one every 5 to 8 seconds, thought to be a signal to other whales. [T-2803](https://github.com/DenisSergeevitch/whales2human/pull/2803) by @1nkfox (open) saw at the entrance to the Gulf of Maine that a hunting whale with another near its direction makes about half as many. They found this after their score and called it a lead.

**We tested it inside the Gulf, on 13 recorders never searched for slow clicks.** By the rule fixed in advance it held: each neighbour less than 30 degrees away goes with **x0.60 (0.39 to 0.90)** of the slow clicks, p .026, from 83 calls.

**A check after the score takes most of the weight away.** Our plan called every direction with enough clicks a whale. Only 21% of these directions have the steady beat of a hunting sperm whale, against 80% at the entrance. With those 21% alone the test decides nothing: **x0.74 (0.30 to 1.42)**, 41 calls.

So the lead stays open. At the entrance, where it was found, the same check leaves it standing: x0.48 (0.30 to 0.70).

Owner @abarsegov, with a Claude Code agent. No second person has checked it.

## The test

A recorder with four hydrophones on the sea floor gives the direction of each click. [The plan](../../experiments/near-quiet/plan.md) was published in 494f2098bfd before the relation was computed. It was scored [once](../../experiments/near-quiet/test.txt). Each whale is compared with the whales of the same day at the same recorder.

| Slow clicks for each other whale, by its direction | Inside the Gulf, the test | Entrance, known before |
| --- | --- | --- |
| **Less than 30 degrees away** | **x0.60 (0.39 to 0.90)** | x0.54 (0.36 to 0.76) |
| 13 to 19 degrees | x0.51 (0.24 to 0.95) | x0.55 (0.31 to 0.88) |
| 20 to 29 degrees | x0.75 (0.30 to 1.47) | x0.54 (0.25 to 0.83) |
| 30 degrees or more | x0.88 (0.68 to 1.10) | x0.92 (0.75 to 1.09) |
| Whales of one recording compared, less than 30 degrees | x1.10 (0.45 to 3.96) | x0.65 (0.36 to 1.10) |
| Less than 30 degrees, calls | 83 in 52 weeks | 159 in 71 weeks |

**One recorder carries much of it,** the one 85 km inside the Northeast Channel in 2024 to 2025, with 36 of the 83 calls. Without it, x0.75 (0.34 to 1.34).

## What the check found

A hunting sperm whale clicks at an even pace. We looked in each direction for five clicks in a row at one interval, and took off what chance makes ([program](../../experiments/near-quiet/after.py), [output](../../experiments/near-quiet/after.txt)).

| Directions with a steady beat | Inside the Gulf | Entrance |
| --- | ---: | ---: |
| No other near | 23% of 12,696 | 79% of 11,256 |
| One near | 27% of 6,582 | 81% of 8,989 |
| Two near | 11% of 4,382 | 79% of 2,327 |
| Three or more near | 7% of 1,813 | 67% of 259 |

Inside the Gulf the crowded directions are the ones without a beat. They may be dolphins or pilot whales, or several whales mixed. We do not know. Animals that make no slow clicks and keep together would look like whales that hold back.

**This explains a part, not all.** If neighbours did nothing and only directions with a beat called, our rule would find x0.88 on average and say "held" in 8% of studies, instead of the planned 3 to 4%.

| Only directions with a beat | Each other within 30 degrees | Calls |
| --- | --- | ---: |
| Inside the Gulf | x0.74 (0.30 to 1.42) | 41 |
| Entrance | x0.48 (0.30 to 0.70) | 103 |
| Entrance without 2023 | x0.60 (0.33 to 0.91) | 70 |

The limit of the beat was chosen after the score. Three other limits give x0.74 to x1.03 inside the Gulf, none of them clear, and x0.38 to x0.55 at the entrance.

## Other ways it could be wrong

- **Slow clicks are not lost beside others.** We put 19,200 rows like the real ones into the recordings. 84% came back as steady rows at whales with nobody near, 85 to 90% at the others ([output](../../experiments/near-quiet/hidden.txt)).
- **It is not the direction.** With the whales counted that were heard there one to two hours before and after, x0.48 (0.27 to 0.80).
- **Few calls.** An effect as large as at the entrance is found in about four of five studies, x0.70 in two of five ([planted](../../experiments/near-quiet/power.txt)).

## Does a whale hold back, or are these other whales?

Whales that never make slow clicks, females and young, may be those that hunt side by side. So we compared each whale with itself, with and without another near. This is exploratory and uses the entrance, where the lead was found ([output](../../experiments/near-quiet/same.txt)).

**It leans to holding back and does not prove it.** One whale compared with itself gives x0.54 (0.25 to 0.92), as much as different whales of a day, x0.55 (0.36 to 0.81).

We followed a whale by its direction over 20 to 40 minutes, and only about 70% of these links join one whale. If nobody held back, such links would give x0.79, and x0.55 or less in 13% of studies.

**It is no forecast.** A neighbour heard 20 minutes earlier says nothing we can measure about the calls now: x0.96 (0.60 to 1.45).

## What it cannot tell

- **Why** a whale would call less beside another.
- **How far apart they are.** Near in direction can be kilometres apart.

## Next test

The same rule on directions with a steady beat only, with that limit fixed first, on recordings not used here or at the entrance. It needs about 80 calls of such whales. @1nkfox named two recorders for their own test, `AE22023-705` and `WIL2020-371`. We left them alone and counted only the supply: 26 and 4 steady rows, too few.

**It fails** if the interval reaches 1 although a planted effect of x0.54 is found in four of five studies. Tags with sound on two males that hunt together would decide more.

[Commands](../../experiments/README.md#slow-clicks-beside-another-whale) · [Source](../../SOURCES.md#s-aeonl-aeon-slow-clicks) · Earlier: [T-2122](../../discoveries/slow-click-audience.md), [T-2038](../../discoveries/slow-click-listeners.md)
