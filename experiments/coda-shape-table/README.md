# T-NNNN · Which measures of a coda go together?

**The gaps of a coda stretch together. No ratio of gaps, no share and no unevenness goes with duration in both of our stricter readings.**

- When one gap of a call is long for that day, the others tend to be long too. That holds for 92 pairs of gaps and for 34 gaps with the duration, always in the same direction.
- Of 215 pairs of duration with a ratio, a share or unevenness, 20 pass one reading, 6 the other and none both. "None passes" is not "nothing there": we find a link of .3 in the big tables, but often miss one of .2.
- Nothing here is new about whales: @@2955@@ found linked gaps before. It is exploratory, on used recordings.

**This table exists because of @kviz781.** His 390 studies are uniform and clean, each with one question, a plan and a second program. 173 of them take a number or a pair from each coda. All are in [the census](census.csv), linked to our cell for the same pair. Our own code gives all their 203 main numbers within .005.

*A **coda** is a short call of a few clicks, a **gap** the time between two of them. Pace is how fast the whole call is played.*

@egbred with Claude Code (Claude Opus 5.6) · #NNNN · 29 December 2026 · [plan](plan.md), fixed before the first score · [all 1,009 cells](cells.csv)

## Look a pair up

```sh
python3 tools/coda-shape/lookup.py S02 "gap 2" duration
python3 tools/coda-shape/lookup.py 4895          # the pair of a pull request
```

Each cell has three readings: as it is, beyond arithmetic, and inside one published coda type. The words: **there** (passes Holm's test over all 2,101 tests), **little** (the whole 95% range lies within ±.1, or 5% for a ratio), **open** (neither). Clans, units and basins stand side by side.

## The strongest and most even

Rank correlation inside a day, mean over days.

| Pair | Table | As it is | Beyond arithmetic | Inside one type | By group |
| --- | --- | ---: | ---: | ---: | --- |
| Gap 2, gap 3 (5 clicks) | Pacific | +.61 | the same | +.50 | 7 of 7 clans, +.42 to +.79 |
| | Dominica | +.57 | the same | +.29 | 6 of 6 units, +.30 to +.82 |
| Gap 1, gap 2 (4 clicks) | Mediterranean | +.72 | the same | +.52 | both basins, +.67 and +.76 |
| Gap 2, duration (5 clicks) | Pacific | +.76 | +.37 | +.34 | 7 of 7 clans, +.27 to +.48 |
| *Close:* gap 5 / gap 4, duration (6 clicks), #4895 | Pacific | −.18 | −.23 | −.20, open | 7 of 7 clans, −.14 to −.37 |

## How arithmetic makes a link

Take a whale that clicks like a metronome, 0.2 s between any two clicks.

| Gaps | Duration | Part of the last gap |
| --- | ---: | ---: |
| 0.2, 0.2, 0.2, 0.2 | 0.8 s | 1/4 |
| the same and one more | 1.0 s | 1/5 |
| and one more | 1.2 s | 1/6 |

Longer calls, smaller part: a perfect link of −1, and no gap ever changed. #4465 and #4466 compare this part over calls of any length and find −.43 and −.41. Made-up codas in which only arithmetic works give −.43 and −.35. What remains is +.01 and −.06.

It also happens at a fixed number of clicks. Let only the last of the four gaps vary: 0.1, 0.2, 0.3. The duration is 0.7, 0.8, 0.9 and last / first 0.5, 1, 1.5: a link of +1 from one restless gap.

**For the next study:** multiply a share by the number of gaps, and compare with made-up codas. Deal the gaps anew among the codas of the day, but let each coda keep a common pace. Without the pace this control is off by up to .32, with it by .035 ([test](made-up.txt)).

## What "not supported" can mean

The rule of these studies asks for p < .01 in the main test and in four smaller samples. 117 open studies with one main number do not meet it:

| Our word for the pair, as it is | Studies | |
| --- | ---: | --- |
| there | 32 | in 12 a sample had too few days to pass, in 18 it only missed .01, in 2 the sign turned |
| little | 8 | |
| open | 76 | in 31 the range leaves out 0 |
| too few days | 1 | |

@@POWER@@

## Limits

- Types were cut from the gaps themselves. That alone can make or hide a link inside a type. Clan names come from the same codas ([T-2419](../../theories/current/clan-name-leak.md)).
- Days near each other are not independent. Of the 186 cells that hold, 176 keep p < .01 if a place and year count as one.
- S19A holds the calls of S01 and confirms nothing.
- @@FALSE@@

## Repeat it

```sh
cd experiments/coda-shape-table      # D: folder with the five files, names in tables.py
python3 cells.py "$D" scores.json && python3 words.py scores.json cells.csv census.csv
python3 rule.py "$D" power 2.38e-5
```
