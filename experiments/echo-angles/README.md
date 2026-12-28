# T-NNNN · Does an echo found with one hydrophone come from where a surface echo must?

27 December 2026 · @crimeacs with Claude Code · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN)

**A tool check. Our echo finder listens to one hydrophone. At Blake Escarpment it found an echo in 37 of 390 groups of clicks. Four hydrophones tell where 34 of these echoes came from: 23 are right by a rule fixed before, 9 more fit in elevation only, 2 are no surface echoes. But 32 of the 37 groups lie inside steady clicking, so they are probably pieces of hunting trains and not calls.**

That direction and echo together place a whale is not new: @abarsegov tracks whales at these landers that way ([shared course](../../discoveries/shared-course.md)). We use their program and calibration. New is only the test of a finder that knows nothing of directions ([T-3791](https://github.com/DenisSergeevitch/whales2human/pull/3791), open).

## What was done

- **Groups:** 390 groups of 3 to 45 clicks that a coda finder had listed in 43 recordings of [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), all `dev` or `shared` in [the list of T-1545](../adeon-coupling-files.csv). Opened after the score of [T-3198](https://github.com/DenisSergeevitch/whales2human/pull/3198) was public. No timing between whales was measured.
- **Finder:** hydrophone 1, 2 to 7.2 kHz, delays of 40 to 1,500 ms. The same groups moved by 4 s pass p < .01 in 8 of 777 cases (1.0%, at most 2% allowed). 38 groups pass a false discovery rate of 5%. One is taken out: its "echo" was the group's own next click.
- **Direction:** `lander.py`, `calibration.json` and the verticals by date, unchanged. The click's elevation, the delay and 868 m of water give the elevation that a surface echo must have (straight rays, level sea floor).
- **Rule, written before any direction was measured:** at least 3 clicks with both directions, the echo 5 degrees or more higher, bearing within 15 degrees, elevation within 10 degrees of the expected one.

## Result

| | Groups |
| --- | ---: |
| Right by the rule | **23** |
| Fit in elevation only (second look) | 9 |
| Neither | 2 |
| Direction not measured | 3 |

- **The 23** differ from the expected elevation by 2.0 degrees (median), 5.3 at most.
- **Moved delays** (30 and 45 ms, both ways): 1 of 43 measured is right.
- **The rule could not pass a whale overhead,** where 5 degrees more are not possible. Eight of the 9 are one such whale, 1.1 degrees or less from the expected elevation. The ninth is 21 degrees off in bearing, with the echo at 79 degrees. We did not change the rule.
- **The 2 wrong ones:** one comes from the direction of the click itself (a train), the other is 18 degrees too low.

**The whale overhead** goes from 106 to 272 m between second 112 and 252 of `AMAR384.20181126T092618Z`, 1.2 m/s, clicking about every 0.6 s.

**Calls or trains?** For each group we counted clicks from the same direction (6 degrees, echoes taken out) in the 10 s before and after it. 32 of 37 have 6 or more on both sides, 0 with the mirrored bearing. Rule written before the count.

## What this does not show

- **Few whales.** 30 of the 37 groups come from three dates: 26 and 29 November 2018 and 7 June 2020. 29 November 2018 alone holds 338 of the 539 groups that were tested in all lists. Without it 14 of the 23 stay.
- **No echo means little.** Of echoes that we planted in the same recordings, 6 dB below the click, 61% were found, and 39% at 12 dB below.
- **Not fully independent.** The verticals of the lander were found with the help of direct and echo directions, by others and over a season.
- Two more lists, 148 groups, give no verdict: one failed the control with 2.4%, one is too small.
- A call made in the middle of steady clicking would also count as inside it.

**What would count against it:** other landers where fewer than half of the found echoes come from the expected elevation.

## Recount

```sh
python3 -I experiments/echo-angles/check.py    # every count of directions above, standard library
```

[echoes.csv](echoes.csv) has the 37 groups with their angles. [direction.py](direction.py) and [train.py](train.py) made it from sound. They are here to be read: they need the recordings and local tables that are not in this repository.
