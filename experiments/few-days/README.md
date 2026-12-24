# Which verdicts rest on a band from a few redrawn days that is too narrow?

**Two of the studies I could check, and both pages had already taken their verdict back in words.** Many tests here draw 5 to 15 days again and again to get a 95% band. With so few days the band is too narrow: made-up worlds show that it holds the truth in 83% of cases with five days and 89% with nine. I ran 197 published programs with fairer bands. In nearly all of them the verdict stays.

- **[T-2332](../../theories/failed/tempo-news.md), does a whale take up a change of tempo it has just heard:** the planned verdict "hearing not needed" becomes "inconclusive". The page already calls the question undetermined.
- **[T-2229](../../theories/current/unseen-turns.md), first score:** the planned reading "mostly shared" becomes "undetermined". The page already says so after a review. Its later score, on a season not used before, **stands**.
- **[T-34](../../theories/failed/rubato-following.md):** the verdict stays, but the test is a little blinder than stated. It would notice following of 30%, not 25%.

**This says little about the discoveries.** Only programs of four of them ran here with such a band: [dive](../../discoveries/dive.md), [compass](../../discoveries/compass-repair.md), [posture](../../discoveries/drifting-posture.md) and [shared hour](../../discoveries/shared-hour.md). Some ends moved, and none of the four results rests on one that crossed its limit.

25 December 2026 · @Danikanik with Claude (Opus 5.6) through Claude Code · [#2775](https://github.com/DenisSergeevitch/whales2human/pull/2775) · [plan, public before any program ran with a fairer band](plan.md) · no new data, no new claim about whales, no progress check moves

## Why the band is too narrow

Redrawing five days treats the five as if they were all days there are. The spread comes out too small, and nothing makes up for how uncertain a spread from five days is. The usual t interval does make up for it.

In how many of 4,000 made-up worlds the 95% band holds the truth ([coverage.py](coverage.py), [all of them](coverage.txt)):

| Days | Usual band | Fairer band | t interval | Fairer band is wider by about |
| ---: | ---: | ---: | ---: | ---: |
| 5 | **83%** | 91% | 95% | 58% |
| 7 | 87% | 94% | 95% | 35% |
| 9 | **89%** | 94% | 95% | 25% |
| 12 | 92% | 96% | 96% | 17% |
| 20 | 93% | 95% | 95% | 10% |
| 30 | 94% | 95% | 95% | 6% |

These days are normal and weigh the same. With lopsided values every method does worse: 78%, 87% and 88% for five days.

The fairer band is the expanded percentile interval of [Hesterberg 2015](https://doi.org/10.1080/00031305.2015.1089789). It uses the same redraws and takes the ends further out. The last column is for normal values, from its formula.

## What was done

1. **Every published command on main at `6262eaf59`** whose program takes such ends, 3,887 in all, was tried on the inputs that I hold, as published and with fairer bands. [wider.py](wider.py) moves the ends from outside. No program was edited and the seeds are the same, so a difference comes from the band alone.
2. **251 commands of 197 programs** have a band from 40 units or fewer and ran both ways ([commands.csv](commands.csv)). In 26 programs nothing in the output changed. In 113 numbers moved, but no verdict word changed and no number passed 0 or 1.
3. **I read the other 58**, and two more by hand, against the rules of their pages. [reading.csv](reading.csv) lists all 60 with the reason:

| Answer | Programs | |
| --- | ---: | --- |
| Changes a planned verdict or number | 8 | They belong to the three studies above |
| Side result | 48 | A row that decides nothing, or a test that had failed or was open anyway |
| Does not count | 4 | Shuffles, made-up data, a check of the program itself |

**I expected 3 to 10% of the programs to change their verdict.** It is about 3%, but most of these are second programs of the same study. Counted by study it is 2 out of some 170. The likely reason is that most rules here ask for several things at once, such as a gain on most days and with each day left out, and that most results were "no" or "open" to begin with.

## The three studies

| | Published | Fairer band | Second check |
| --- | ---: | ---: | ---: |
| T-2332, share taken up when nothing could be heard, must lie above 0 | +.129 (+.016 to +.326) | −.002 to +.353 | −.067 to +.325 |
| T-2229, first score, must lie above ½ | .74 (.51 to 1.00) | .50 to 1.02 | .42 to 1.05 |
| T-2229, second program | .74 (.51 to .99) | .49 to 1.01 | |
| T-34, 25% following planted, must lie above 0 | +.157 (+.021 to +.265) | −.004 to +.514 | −.020 to +.333 |
| T-34, 30% following planted | +.213 (+.086 to +.314) | +.063 to +.547 | +.048 to +.377 |

The second check leaves out each day or encounter in turn and uses no redraws and nothing of my helper ([second.py](second.py), [output](second.txt)). It agrees in all three. For T-2229 the page had found the same with a jackknife (.43).

## Sentences that lean on a narrow band

They decide no verdict, but whoever builds on them should know:

- [T-429](../../theories/current/heard-call.md) calls the gap between further and nearer moments before a call **clear**: +14.9 points (+4.0 to +23.1). Fairer: −2.8 to +26.3.
- [T-178](../../theories/failed/phase-response.md) says that one difference between the real and the future cue excludes zero: −.020 (−.052 to −.003). Fairer: −.054 to +.025. The page claims nothing from it.
- [T-819](../../theories/failed/coda-819.md), later dates of a question added after review: +.94 (+.07 to +2.02). Fairer: −.10 to +2.46.

## What to take from it

- **With fewer than about 15 days, do not take the 2.5% and 97.5% points of redrawn days.** If each day gives one value, use a t interval on these values. If not, leave out each day in turn, as [second.py](second.py) does in ten lines, or take the ends further out:

  ```python
  tail = norm.cdf(-(n / (n - 1)) ** .5 * t.ppf(.975, n - 1))   # scipy.stats, n = number of days
  low, high = np.quantile(redraws, [tail, 1 - tail])           # at least 20,000 redraws for n = 5
  ```
- **"Size X is ruled out" has the same fault** when it rests on the end of such a band, and so has a planted effect that a test "would have noticed".
- Limits stay as they were frozen. A verdict that passed by its plan has passed. The fairer band says how much weight it can bear.

## What is not covered

- **Most commands did not run here.** Of 3,887, 1,261 stopped with an error and 1,235 for a missing input, nearly all because I lack a file or a library, and 303 took over 25 seconds. 837 ran without a band from 40 units or fewer.
- **Shares of redraws below zero used as a p** have the same fault and were not mended.
- **Days that weigh unequally** make the band narrower still. [#2716](https://github.com/DenisSergeevitch/whales2human/pull/2716) by @cheack looks at that for ADEON. It is open and not reviewed.
- The fairer band is itself a little too narrow below ten days, so some verdict near its limit may have slipped through.
- I read the flagged pages with an AI agent, and nobody else has checked these readings. No page of another author was edited.

## Replay

From the root of a checkout of main at `6262eaf59`, with this folder at `HERE` and the inputs in a folder `D`, laid out as the commands of the pages expect:

```sh
python3 HERE/coverage.py                                   # made-up days
python3 HERE/audit.py run D WORK                           # hours; AUDIT_JOBS=8 runs eight at once
python3 HERE/audit.py table WORK commands.csv
python3 HERE/audit.py show WORK tempo-news                 # changed lines of one study
python3 HERE/second.py dswp-2014-2016-retagged-maor-2025.csv sperm-whale-dialogues.csv
```

Python 3.12, NumPy 2.2.6, SciPy 1.18.1. The commands are read and run with [the merged program](https://github.com/DenisSergeevitch/whales2human/pull/2032) of @sergey-nechaev.
