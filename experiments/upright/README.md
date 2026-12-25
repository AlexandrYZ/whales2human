# Our findings on shared depth stand with another person's vertical

Owner @abarsegov, with a Claude Code agent. [#3016](https://github.com/DenisSergeevitch/whales2human/pull/3016). [Plan](plan.md) public in `e6f13b2bc99` before any depth was worked out with the new vertical. Scored once on 25 December 2026.

**All four planned tests on depth that had held, hold again** when the shape of the recorders and the way up are taken from @lemonleks ([#2986](https://github.com/DenisSergeevitch/whales2human/pull/2986)) and not from our own fit. **Widened for heavy days, two of seven intervals now reach 0.** Published, none of the seven did.

**What is new and what is not.** The clicks, whales and days are the same. So this says nothing new about whales. It takes away one way in which we could have been wrong: a depth is worked out from the height at which a click comes in, and that needs the right way up.

## Result

| Test | Published | New shape and vertical | Widened for heavy days | Verdict |
| --- | --- | --- | --- | --- |
| 1. [Depth in one minute](../../discoveries/shared-depth.md), three sites, 2019-2020 | +0.36 (0.16 to 0.80) | **+0.34 (0.09 to 0.70)**, 26 days | **-0.05 to 0.90, reaches 0.** Published 0.03 to 1.07 | stands |
| 2. [Going up and down together](../../discoveries/shared-hour.md) | +0.15 (0.06 to 0.30) | **+0.20 (0.10 to 0.36)**, 44 days | 0.07 to 0.41 | stands, above 95% of whales three days apart (+0.08) |
| 3. [A later whale's depth](../../discoveries/shared-hour.md), 2017-2018 | +0.29 (0.23 to 0.42) | **+0.27 (0.20 to 0.44)**, 59 days | 0.17 to 0.50 | stands |
| Without the two heaviest days | +0.32 (0.17 to 0.46) | **+0.36 (0.20 to 0.52)** | 0.15 to 0.56 | stands |
| Less the usual course of the day and strangers at the spot | +0.29 (0.22 to 0.43) | **+0.26 (0.16 to 0.50)** | 0.12 to 0.58 | stands |
| 4. [Depth in one recording](../../discoveries/shared-depth-elsewhere.md), Savannah Deep and Wilmington | +0.43 (0.27 to 0.58) | **+0.42 (0.23 to 0.61)**, 40 days | 0.18 to 0.65 | stands |
| Less strangers at the same place | +0.37 (0.18 to 0.54) | **+0.30 (0.05 to 0.55)**, 38 days | **-0.02 to 0.62, reaches 0.** Published 0.14 to 0.58 | stands |

"Published" is what the published programs give on the published tracks of the same recorders ([outputs](scores/published)). So test 1 is without Charleston Bump, and test 2 has the corrected range, which is why it is not the +0.165 of the plan. The widening follows @cheack ([#2716](https://github.com/DenisSergeevitch/whales2human/pull/2716)) and had no vote in the plan. It counts how few days carry the weight: in test 1 the 26 days are worth 5.8.

**How to read the two that reach 0.** The numbers hardly moved. Both tests rest on few days, and their intervals were near the edge or have become wider. For test 1 this fits what its page says already: in 2019-2020 [range alone may be enough](../../discoveries/shared-depth.md#is-it-only-the-range).

## How far the depths moved

The two verticals differ by 1 to 12 degrees at the eleven recorders used here ([table](verticals.txt)). Half of the whales change their depth by less than 7 to 47 m at eight of them, by 61 m at WIL2019-532, 80 m at SAV2019-679 and 176 m at WIL2018-379 ([output](shift.txt)). That last one is the recorder where the two verticals differ most.

## Which vertical is right? The echoes do not decide

The delay between a click and its echo foretells the height at which the echo arrives. The right vertical should leave fewer whales whose echo is off by more than 5 degrees.

| Recorder | Ours | Vertical of #2986 | Its shape, mast upright |
| --- | ---: | ---: | ---: |
| BLE2017-501 | 16.2% | 18.3% | same |
| BLE2018-508 | 32.3% | 35.3% | same |
| BLE2019-705 | 13.0% | 13.3% | same |
| SAV2018-505 | 40.3% | 36.5% | same |
| SAV2018-509 | 31.0% | 30.2% | same |
| SAV2017-510 | 41.7% | 41.7% | same |
| SAV2019-679 | 20.8% | 21.7% | same |
| WIL2018-379 | 35.9% | 33.2% | 34.3% |
| WIL2018-504 | 17.0% | 19.4% | 26.2% |
| WIL2017-511 | 28.6% | 30.8% | 50.0% |
| WIL2019-532 | 23.4% | 21.7% | **13.0%** |

Ours is better at six, theirs at four, one is a draw, and no difference is larger than 4 points ([output](echoes.txt)). **The lean at Wilmington is not settled either.** #2986 lets the four masts there lean by 7 to 16 degrees. At two the echoes clearly want that lean, at one it makes no difference, and at WIL2019-532 they fit better without. Taken as upright at all four, test 1, 2 and 3 hold as well. Test 4 gives +0.27 (-0.07 to 0.59) less strangers, by its own rule "held, but may be the place" ([outputs](scores/mast)).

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

Expect `1  +0.34 (+0.09 to +0.70), 26 days worth 5.8, widened -0.05 to +0.90: REACHES 0` and for test 4 `+0.42 (+0.23 to +0.61)`, then `HELD`.

From the click tables of [`scan.py detect`](../adeon/scan.py), which need the sound, less than half an hour on four cores. `PUB` holds what `scan.py track` made of them:

```sh
python3 tracks.py compare PUB                                                   # verticals.txt
python3 tracks.py make NAME CLICKS PUB/NAME.pkl P/NAME.pkl --jobs 4              # for each recorder. --mast for no lean
python3 ../adeon/echo_check.py P/NAME.pkl CLICKS C/NAME.pkl --jobs 4             # the line of each recorder in echoes.txt
sh run.sh P C scores/new                                                         # the four tests
python3 ../moves-together/moves.py P/ble705.pkl P/sav679.pkl P/wil532.pkl P/ble501.pkl P/ble508.pkl P/sav505.pkl P/sav510.pkl P/wil379.pkl P/wil511.pkl --strangers    # 2-strangers.txt
python3 days.py table P C scores/new days.csv
python3 shift.py PUB/whales.csv whales.csv                                       # shift.txt
```

No step needs a manual decision. Tracks are too large to publish here.

| File | What is in it |
| --- | --- |
| [recorders.csv](recorders.csv) | Shape, vertical and lean of each recorder, copied from #2986 |
| [whales.csv](whales.csv), [elsewhere.csv](elsewhere.csv) | The whales of tests 3 and 4 with the new depths |
| [days.csv](days.csv), [days-published.csv](days-published.csv) | Sums and weights of every test by day |

**Sources:** [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), no new recording read. Shape and vertical by @lemonleks, #2986.
