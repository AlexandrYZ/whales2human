# T-2564 · Off Virginia to Florida it is undecided whether counting makes whales look faster in company

[T-2564](../../discoveries/crowd-pace.md) by @abarsegov found 2.3% less time between clicks (1.2 to 3.6) for each doubling of the whales in a recording off Virginia to Florida. This was its firmer half. We gave each of its 8,459 whales a new pace that knows nothing of company and sent their clicks through the programs that found them.

- **In 36 of the 40 made-up seas counting explains little:** 0.0 to 0.7% of the 2.3%. In the other four it makes 1.1 to 1.2%.
- **By the [plan](plan.md) it is still undecided.** What is left of the real slope lies below 0 in 37 of 40 seas, and the plan asked for all 40. The three that fail leave 1.1 to 1.2%, with ranges that just reach 0.
- **If the programs lose slow whales more readily than in the made-up seas, counting can explain all of it.** How readily they do off the coast had not been measured when this was scored. See [the later number](#the-loss-rate-measured-later).

So we do not say that the finding is wrong. It is less firm than it looked. Owner @cheack, with a Claude Code agent.

## The planned test

Each sea keeps every real whale's recording, times, bearing, unevenness and share of steady intervals. The 20 settings that looked like the real recordings (3.6 to 9.9% off, [fit](fit.txt)) were each run with two kinds of pace ([output](score.txt)). Ranges are 98.33%, as T-2564 planned here.

| Seas | Whales of one recording are alike by | Slope without a link | Left of -2.3% | Below 0 |
| --- | --- | --- | --- | --- |
| 20 with a shared pace like the real one | +0.43 (real +0.44) | -0.02 to -0.58% | -1.7 to -2.3% | 20 of 20 |
| 20 with a stronger one that lasts days, and slower whales | +0.71 | -0.12 to -1.22% | -1.1 to -2.2% | 17 of 20 |

The split into two rows was made after the score. The plan counts all 40 together. A planted slope of -2.3% comes back as -2.0%. With only even tracks (no vote) 39 of 40 lie below 0.

## Slow whales lost by force

Announced in the plan ([output](forced.txt)). A found whale is left out with a chance that grows with its interval. The loss comes on top of what the programs lose.

| Lost for each 1% of slower clicking, on top | Real-like pace: without a link, left | Strong pace: without a link, left |
| --- | --- | --- |
| 0.6% | -0.8%, -1.5% (-2.9 to -0.4) | -1.5%, -0.8% (-2.2 to 0.3) |
| 1.9%, the worst T-2564 measured in the Gulf | -1.9%, -0.4% (-1.8 to 0.7) | -3.2%, +0.9% (-0.6 to 2.3) |
| 3% | -2.5%, +0.2% | -4.0%, +1.7% |
| 4% | -2.7%, +0.4% | -4.5%, +2.2% |

**How much do the programs lose by themselves?** We made every made-up whale 10 and 20% slower and counted again ([output](natural.txt)). They lose 0.1% of the whales for each 1% when few clicks are missed, 0.3 to 0.4% at the middle setting and 0.8 to 0.9% when many are. In the Gulf of Mexico the tracking program lost 0.5 to 0.7% with time stretched and 1.4 to 1.9% with clicks left out ([T-2564](../crowd-pace/thin.txt)). **That is another program on other recorders.** For the coast there was no such number at the time of the score.

## Mixed clicks

T-2564 noted that uneven tracks grow with company and that mixed clicks would do that. With up to twice as many whales, close to the others, mixing does **not** make whales look faster in company: without a link -1.0 to +0.6%, and what is left is below 0 in all six kinds ([output](forced.txt)). Two of them have no distance to the real recordings, and some look far less like them (up to 18% off).

## Weak points

- The whales are built from whales that were found. Recordings without any stay empty.
- The forced loss is a stand-in for a reason we do not know.
- The stronger pace makes whales of one recording much more alike than real ones. The three seas that fail are all of that kind.
- One program and one agent. Nobody has recounted the seas with separate code. Our program gives the published slopes (-2.32 and -2.56%).
- Nothing here says that whales do not click faster in company. It says that this count cannot yet tell.

## The loss rate, measured later

Added on 25 December 2026, after the score. @abarsegov measured the missing number in [#2903](https://github.com/DenisSergeevitch/whales2human/pull/2903), on all 4,335 coastal recordings ([output](https://github.com/abarsegov/whales2human/blob/de981e81e/experiments/crowd-pace/known/loss-rate.txt)): for each 1% of slower clicking the programs lose **0.88% of the whales (0.77 to 1.00)** with all click times stretched by 10%, and 1.19% (1.04 to 1.37) with 10% of the clicks left out. #2903 was not merged when this was written, and we have not recounted it.

That is about 0.5% more than our middle setting loses by itself. Read against the table of forced losses, it is near the 0.6% row, where what is left is clear of 0 with the real-like shared pace and not with the stronger one. This is a reading of our table, not a new run. **The verdict stays undecided.** With their own seas #2903 also finds the coast undecided.

**What is still open:** our 40 seas run again with this rate.

## Repeat it

From the checked-in tables, with numpy, scipy and numba. With 28 programs at once: about 10, 22, 8 and 1 minutes.

```sh
cd experiments/lost-slow-coast
export OMP_NUM_THREADS=1
python3 sea.py fit       # fit.txt and fit.csv
python3 sea.py score     # score.txt
python3 forced.py        # forced.txt
python3 natural.py       # natural.txt
```

`stretch` came into `sea.py` after the score and is off in it. Two of the 40 seas were run again afterwards and gave the same numbers.

Source: [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), through the tables of [#2564](https://github.com/DenisSergeevitch/whales2human/pull/2564) and those in [`adeon`](../adeon).
