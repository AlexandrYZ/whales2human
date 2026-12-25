# Our findings on shared depth stand with another person's vertical

Owner @abarsegov, with a Claude Code agent. [#3016](https://github.com/DenisSergeevitch/whales2human/pull/3016). [Plan](plan.md) public in `e6f13b2bc99` before any depth was worked out with the new vertical. Scored on 25 December 2026.

> **All numbers were made again on the evening of 25 December.** The first ones used leans that @lemonleks has [withdrawn as too small](https://github.com/DenisSergeevitch/whales2human/pull/2986#issuecomment-8071663889), most of all at Wilmington. We made every track again with the corrected ones, by a [plan](plan.md#again-with-corrected-leans-planned-on-25-december-2026-1718-utc) public in `0c021d884fd` before the score. All four tests stood then and stand now. The first scores are [kept](#the-first-scores).

**All four planned tests on depth that had held, hold again** when the shape of the recorders and the way up are taken from @lemonleks ([#2986](https://github.com/DenisSergeevitch/whales2human/pull/2986)) and not from our own fit. **Widened for heavy days, one of seven intervals touches 0.** Published, none of the seven did.

**What is new and what is not.** The clicks, whales and days are the same. So this says nothing new about whales. It takes away one way in which we could have been wrong: a depth is worked out from the height at which a click comes in, and that needs the right way up.

## Result

| Test | Published | Shape and vertical of #2986 | Widened for heavy days | Verdict |
| --- | --- | --- | --- | --- |
| 1. [Depth in one minute](../../discoveries/shared-depth.md), three sites, 2019-2020 | +0.36 (0.16 to 0.80) | **+0.35 (0.12 to 0.71)**, 29 days | **0.00 to 0.87, touches 0.** Published 0.03 to 1.07 | stands |
| 2. [Going up and down together](../../discoveries/shared-hour.md) | +0.15 (0.06 to 0.30) | **+0.18 (0.08 to 0.36)**, 47 days | 0.05 to 0.40 | stands, above 95% of whales three days apart (+0.09) |
| 3. [A later whale's depth](../../discoveries/shared-hour.md), 2017-2018 | +0.29 (0.23 to 0.42) | **+0.23 (0.14 to 0.33)**, 60 days | 0.12 to 0.37 | stands |
| Without the two heaviest days | +0.32 (0.17 to 0.46) | **+0.25 (0.09 to 0.39)** | 0.04 to 0.43 | stands |
| Less the usual course of the day and strangers at the spot | +0.29 (0.22 to 0.43) | **+0.24 (0.17 to 0.41)** | 0.15 to 0.47 | stands |
| 4. [Depth in one recording](../../discoveries/shared-depth-elsewhere.md), Savannah Deep and Wilmington | +0.43 (0.27 to 0.58) | **+0.38 (0.22 to 0.55)**, 46 days | 0.18 to 0.59 | stands |
| Less strangers at the same place | +0.37 (0.18 to 0.54) | **+0.37 (0.19 to 0.54)**, 43 days | 0.14 to 0.58 | stands |

"Published" is what the published programs give on the published tracks of the same recorders ([outputs](scores/published)). So test 1 is without Charleston Bump, and test 2 has the corrected range, which is why it is not the +0.165 of the plan. The widening follows @cheack ([#2716](https://github.com/DenisSergeevitch/whales2human/pull/2716)) and had no vote in the plan. It counts how few days carry the weight: in test 1 the 29 days are worth 6.1.

**How to read test 1.** The number hardly moved. It rests on few days, and its interval was near the edge before. This fits what its page says already: in 2019-2020 [range alone may be enough](../../discoveries/shared-depth.md#is-it-only-the-range).

**The depth of a later whale is a little weaker with their vertical,** +0.23 to +0.25 where we had +0.29 to +0.32. It takes 8% (2 to 13%) off the squared error, where we had 12% (7 to 18%).

## Two people, nearly one vertical

Our vertical was fitted to clicks and echoes at the same time as the shape of the recorder. @lemonleks fixed the shape and searched the lean by other rules. **With the corrected leans the two lie 0.4 to 4 degrees apart** at nine of eleven recorders ([output](verticals.txt)), and with the first ones it was up to 12 ([output](verticals-first.txt)). At WIL2017-511 it is 8 degrees up to 24 May 2018 and at WIL2019-532 6 degrees up to 6 April 2020, 2 to 3 after that. These two moved in mid-season, and we had one vertical for the whole of it. Half of the whales change their depth by less than 3 to 44 m at ten recorders, and by 62 m at WIL2017-511 ([output](shift.txt)).

The delay between a click and its echo foretells the height at which the echo arrives. The right vertical should leave fewer whales whose echo is off by more than 5 degrees.

| Recorder | Ours | Corrected vertical of #2986 | Its shape, mast upright |
| --- | ---: | ---: | ---: |
| BLE2017-501 | 16.2% | 17.5% | 18.3% |
| BLE2018-508 | 32.3% | 35.4% | 35.3% |
| BLE2019-705 | 13.0% | 13.2% | 13.3% |
| SAV2018-505 | 40.3% | 36.2% | 36.5% |
| SAV2018-509 | 31.0% | 31.2% | 30.2% |
| SAV2017-510 | 41.7% | 46.4% | 41.7% |
| SAV2019-679 | 20.8% | 20.5% | 21.7% |
| WIL2018-379 | 35.9% | 37.4% | 34.3% |
| WIL2018-504 | 17.0% | 18.5% | 26.2% |
| WIL2017-511 | 28.6% | 24.8% | 50.0% |
| WIL2019-532 | 23.4% | 24.5% | **13.0%** |

Between ours and theirs the echoes do not decide: ours is better at eight, theirs at three, by 5 points at most ([output](echoes.txt)). **WIL2019-532 stays a riddle.** Its echoes fit best with the mast upright, but with the mast as the vertical many whales there would lie below the horizon, which is why @lemonleks lets it lean ([numbers](https://github.com/lemonleks/whales2human/blob/research/whale-minutes/experiments/whale-minutes/lean.txt)). With all four masts of Wilmington taken as upright, test 1, 2 and 3 hold as well. Test 4 gives +0.27 (-0.07 to 0.59) less strangers, by its own rule "held, but may be the place" ([outputs](scores/mast)).

## The first scores

With the leans that were withdrawn ([table](recorders-first.csv), [outputs](scores/first), [widened](widened-first.txt)):

| Test | First score | Widened |
| --- | --- | --- |
| 1 | +0.34 (0.09 to 0.70) | -0.05 to 0.90 |
| 2 | +0.20 (0.10 to 0.36) | 0.07 to 0.41 |
| 3 | +0.27 (0.20 to 0.44), +0.36 (0.20 to 0.52), +0.26 (0.16 to 0.50) | 0.17 to 0.50, 0.15 to 0.56, 0.12 to 0.58 |
| 4 | +0.42 (0.23 to 0.61), +0.30 (0.05 to 0.55) less strangers | 0.18 to 0.65, -0.02 to 0.62 |

## What it does not show

- **Nothing about other recorders.** AMAR384 of Blake Escarpment is not in a test here. It [tilted in autumn 2019](https://github.com/DenisSergeevitch/whales2human/pull/2968), and one vertical for its whole season is wrong whoever makes it. Test 3 takes one number from its published tracks, how strongly depths went together in earlier seasons.
- **Bends of the sound** in layers of warm and cold water would shift all depths alike and are not tested.
- **Not an independent count.** The clicks and the tracker are ours. @lemonleks made own tracks from the sound, and a score on those would say more.

## Commands

Python 3.11, numpy and scipy. From the published files, without sound, three minutes:

```sh
cd experiments/upright
python3 days.py score days.csv                 # widened.txt
python3 days.py score days-published.csv       # widened-published.txt
cd ../depth-elsewhere
python3 elsewhere.py score ../upright/elsewhere.csv      # test 4
```

Expect `1  +0.35 (+0.11 to +0.70), 29 days worth 6.1, widened -0.00 to +0.87: AT THE EDGE` and for test 4 `+0.38 (+0.22 to +0.55)`, then `HELD`.

From the click tables of [`scan.py detect`](../adeon/scan.py), which need the sound, less than half an hour on four cores. `PUB` holds what `scan.py track` made of them:

```sh
python3 tracks.py compare PUB                                                   # verticals.txt
python3 tracks.py make NAME CLICKS PUB/NAME.pkl P/NAME.pkl --jobs 4              # for each recorder. --mast for no lean, --first for the first leans
python3 ../adeon/echo_check.py P/NAME.pkl CLICKS C/NAME.pkl --jobs 4             # the line of each recorder in echoes.txt
# wil511 and wil532 moved in mid-season: make and check each part with --part 0 and --part 1, then join them
python3 tracks.py join P/wil511.pkl PART0.pkl PART1.pkl
sh run.sh P C scores/new                                                         # the four tests
python3 ../moves-together/moves.py P/ble705.pkl P/sav679.pkl P/wil532.pkl P/ble501.pkl P/ble508.pkl P/sav505.pkl P/sav510.pkl P/wil379.pkl P/wil511.pkl --strangers    # 2-strangers.txt
python3 days.py table P C scores/new days.csv
python3 shift.py PUB/whales.csv whales.csv                                       # shift.txt
```

No step needs a manual decision. Tracks are too large to publish here.

| File | What is in it |
| --- | --- |
| [recorders.csv](recorders.csv), [moved.csv](moved.csv) | Shape, vertical and lean of each recorder, and the leans after it moved, copied from #2986 |
| [whales.csv](whales.csv), [elsewhere.csv](elsewhere.csv) | The whales of tests 3 and 4 with the new depths |
| [days.csv](days.csv), [days-published.csv](days-published.csv) | Sums and weights of every test by day |

**Sources:** [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), no new recording read. Shape and vertical by @lemonleks, #2986.
