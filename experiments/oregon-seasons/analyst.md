# Plan: does the program agree with a person?

29 December 2026, @lemonleks. Written before any of these files was fetched.

**Why.** [T-1778](../oregon-pair/README.md) found sperm whales off Oregon with a program, and [our count of the seasons](plan.md) uses its rule for one hydrophone. No person has listened. T-1778 says it plainly: "The false share is not known." But a person has marked a month of the same hydrophone, for another purpose. [Ferguson, Clayton and Sakai 2023](https://doi.org/10.3389/fmars.2023.1025464) went through April 2018 with PAMGuard, a program that finds clicks and calls. An "experienced bioacoustic analyst" sorted what it had found, and they published for each file of five minutes what was in it (supplement 1, CC BY 4.0).

**The question.** Does the rule rarely hear a sperm whale where the person marked nothing, and often where the person marked sperm whales? We measure how far the two agree in these files of April 2018. This is no share of false whales for other seasons, and it cannot tell how much our count of the seasons may be off.

## The files

[`analyst.csv`](analyst.csv), made by `python3 analyst.py files` from the 4,792 files of HYDBBA105 in their table that OOI's archive lists with 30 MB or more on a five-minute mark:

| Marked by the person | Files | Read here |
| --- | ---: | ---: |
| Sperm whales, 26 of them with dolphins | 215 on 17 days, 55 of them on 16 April | all |
| Dolphins without sperm whales | 175 | all |
| Only humpback or fin whales | 200 | all |
| Only a passing ship | 20 | all |
| "Vocalizations Absent" | 4,182 | 900, drawn by `random_state=2018` |

- **"Vocalizations Absent" is a mark, not a blank or a missing file.** But the person looked at what the program had found, so whales that it missed are possible
- **Files with few calls are not in their table at all:** it keeps only those with as many calls as the mean of the species or more. So the 189 files with sperm whales alone have 156 clicks or more. How many quiet whales the rule finds, this cannot tell
- April 2018 was heard by the same instrument as the seasons of 2021 to 2022
- 18 of the 1,510 files are also on the grid of a table of all years that we want to make. They will not be counted twice

**The rule under test** is that of the count ([`measure.py`](measure.py)): a train of clicks passes as a whale on hydrophone 105, and the station does not knock. *(Changed at 12:09 UTC with [the count](plan.md#what-the-first-version-gave-and-why-there-is-a-second), before any of these files was opened. In [the first version](https://github.com/lemonleks/whales2human/blob/963329d0f0/experiments/oregon-seasons/analyst.md) the pings of the station were looked for at the period of 2023 and 2024. In April 2018 it was 2.150 s, seen in eight files of February, March, May and June.)* We have seen the marks, but no answer of the rule in any file of 2018.

## What must come out

| | Held if the rule hears a sperm whale in |
| --- | --- |
| Marked with nothing | at most 11 of the 900. Then it is at most 2% of all 4,182, by the one-sided 95% limit |
| Marked with dolphins | at most 17 of the 175 |
| Marked with sperm whales | 151 or more of the 215 |

- A file under 290 seconds is unknown and not a no. If the unknown files could turn an answer, it is open
- If in truth 1% of the files with nothing are flagged, the first line holds in 83% of the drawings
- These are aims for April 2018, not proofs for other months
- Counted once: `python3 analyst.py tell`

**Told beside it:** humpback and fin whales, and ships, each by itself. The share if every day counts alike, and without 16 April. The range if the days are drawn again. The files with sperm whales alone, by the number of clicks, and those with dolphins. And of 100 files in which the rule hears a sperm whale, how many the person marked so. In this estimate each of the 900 stands for 4.6 files.

**Then two judges.** Up to 20 files in which the rule hears a sperm whale and the person marked none, up to 10 in which both have one, and 10 with "Vocalizations Absent" in which the rule finds no train and no knocking go as pictures to two AI judges of different makers, in one mixed row, without a word on which is which (`python3 analyst.py draw`). They change nothing in the numbers above.

## What it cannot tell

- One month of one spring. In autumn there may be other sounds
- Who is right where the two disagree. The person had a program's help, and the judges are AI

*GPT-6.3 Astra found that this table has the same hydrophone. It stopped our first plan: with its limits both sentences could have held although four in ten flagged files had no mark of a sperm whale.*
