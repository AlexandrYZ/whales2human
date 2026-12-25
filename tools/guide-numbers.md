# T-2796 · Do the numbers of a question guide stand on the pages linked beside them?

**[A read-only lookup](check_guide_numbers.py) finds 273 of 284 numbers of the five question guides on a file linked on the same line. The other eleven are not errors.** It also measures itself: a wrong last digit would still be "found" for 64% of numbers of one or two digits and for 21% of longer ones. So it is a first pass that finds lost links, and it cannot replace a second reader.

@lari4 · [#2796](https://github.com/DenisSergeevitch/whales2human/pull/2796) · by Claude Code (Fable 5.2) · asked for in [#2704](https://github.com/DenisSergeevitch/whales2human/issues/2704) by @AndreyBobrov, whose [count.py](../experiments/listener-summary/count.py) of [#2703](https://github.com/DenisSergeevitch/whales2human/pull/2703) first did this lookup for one guide

A tool. No recording was read, no result was rescored and no guide was changed. Exploratory: the rules below were settled while looking at these five guides, at `1c077dd60`.

## Use it

Python 3.11 or later, from the repository root. No packages, no network, no datasets. It takes under a second.

```sh
python3 -I tools/check_guide_numbers.py                  # the pages linked under "Start with a question"
python3 -I tools/check_guide_numbers.py PAGE.md          # your draft
python3 -I tools/check_guide_numbers.py --all            # also rounded numbers and numbers without a linked file
python3 -I tools/check_guide_numbers.py --chance         # what a found number is worth, see below
python3 -I tools/check_guide_numbers.py --strict         # exit 1 if anything is left to look at
python3 -I tools/test_check_guide_numbers.py             # tests on a made-up guide
```

Each line of the output names a number, its line in the guide and the files where it was looked for. If another file linked elsewhere in the guide holds the number, it is named too.

## The five guides

The pages linked in the table of [Start with a question](../theories/current/README.md#start-with-a-question). [Output](../experiments/guide-numbers/output.txt) of the fourth command above, at `1c077dd60`.

| Guide | Numbers looked up | Found | Found rounded | Not found | Links to files here |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Pause](../theories/current/pause-summary.md) | 59 | 52 | 2 | 5 | 42 |
| [Joint starts](../theories/current/joining-summary.md) | 84 | 70 | 11 | 3 | 48 |
| [Coda choice](../theories/current/coda-choice-summary.md) | 33 | 33 | 0 | 0 | 30 |
| [Movement and hunting](../theories/current/listener-summary.md) | 103 | 98 | 2 | 3 | 70 |
| [Listener map](../theories/current/listener-map.md) | 5 | 5 | 0 | 0 | 9 |
| **All** | **284** | **258** | **15** | **11** | **199** |

- **All 199 links lead to a file and, where they name one, to a heading on it.**
- **Not looked up:** 74 years and days of a date, and 179 numbers on lines without a linked file. 86 of those are on the listener map, which gives its numbers in tables without links.
- **28 links were set aside.** They lead to `SOURCES.md` or `experiments/README.md`, which hold so many numbers that nearly any number is found there.

## The eleven, read by hand

| Guide, line | Numbers | What they are |
| --- | --- | --- |
| Pause, 42 | 7, 36%, 58, 92%, 76% | Results of a simulation run on GitHub, linked on the same line. The tool does not open addresses outside the repository. The page linked beside them, T-901, does not hold them. |
| Joint starts, 15 | 2.10, 1.51, 2.89 | The cell for the tags of 2018 has no link. The only link of the row belongs to the cell for 2014 to 2016. The three numbers stand together on [the May 2018 holdout of T-737](../theories/current/may-wearer-join.md), linked 15 lines further down. |
| Movement and hunting, 69 | 318, 208, 110 | Sums. The [failure map](../theories/failure-map.md) has 162 pages on movement and 46 on hunting, together 208. The 110 are the guide's own count, and 318 is both. `count.py` leaves this line out by hand. |

On the sixth number of the pause line, 4%, the tool is wrong the other way. It calls it found, because T-901 has a 4 somewhere.

**The open update of two guides, [#2737](https://github.com/DenisSergeevitch/whales2human/pull/2737) at `5ad2b81cd`,** has 106 and 144 numbers to look up, with 8 and 6 not found. The six new ones are of the second kind: 0.68, 0.43 and 1.06 on line 16 of the pause guide and 1.40, 1.65 and 0.76 on line 18 of joint starts stand in cells for 2018 without a link of their own. We did not follow them to a study page.

## What a found number is worth

Two measures, printed by `--chance`. The first asks how often a number is found on a file that the guide links on another line, where it has no business. The second changes the last written digit by one (9 becomes 0) and looks the number up on its own line again.

| | Found on a file of another line | Still found with the last digit changed |
| --- | ---: | ---: |
| Numbers of one or two digits, such as 7, 36% or 0.05 | 2,683 of 5,518 (49%) | 119 of 185 (64%) |
| Numbers of three digits or more, such as 254 or 2.54 | 405 of 2,530 (16%) | 21 of 99 (21%) |

So half of all slips of one digit would pass, 140 of 284. A found number of one or two digits says next to nothing. A longer one is some evidence that the link is right. On the two pages of #2737 the last column is 66% and 40%.

## The rules

- **A line** is one line of the file: a paragraph, a table row or a list item. Fenced code is left out, and so is text between backticks.
- **A linked file** is a link on that line to a file inside the repository, with any ending. The whole file counts, not only the part under the heading named. Links to addresses with a scheme, to the guide itself, to folders, to missing files and to files over 5 MB are not used.
- **A ledger is not used:** a file with more than 1,000 different numbers. Among the 113 files these guides link, two are over it (`experiments/README.md` with 11,759 and `SOURCES.md` with 1,411). The next has 446.
- **A number** is written with digits, with or without sign, thousands commas, decimals and %. A dash or hyphen between two numbers makes a range of two numbers. The words of a link count, its address does not.
- **Not a number:** digits inside a word or an ID (`T-1402`, `sw14_119a`, `#2704`, `091a`, `2nd`), a longer dotted number (`3.11.1`), a time of day (`14:36:04`), a date written `2026-12-24` and the mark of a numbered list.
- **Not looked up:** a whole number from 1900 to 2099 without comma, sign or %, taken for a year, and a whole number from 1 to 31 next to the name of a month.
- **Found** means the same value is on a linked file of the line. Sign and % are ignored and 8.0 equals 8, so +8.0% is found where the page says 8.
- **Found rounded** means the file has a longer number that rounds to it, half up or half to even. Only a number written with decimals can be a rounded one: 0.03 for 0.0312, never 7 for 6.58.
- **A heading** is checked as GitHub names it: lower case, signs dropped, spaces to hyphens, `-1` for a second heading of the same name. An `id` or `name` in HTML counts too.

## What it cannot tell

- Whether the number means the same thing on the linked page. Direction, unit, denominator and scope need a reader, as [the maintainer wrote](https://github.com/DenisSergeevitch/whales2human/issues/2704#issuecomment-8040406333).
- Whether "undecided" on a study page became "failed" in the guide. We did not try to read that from the words.
- Anything about a number spelled as a word, a number the guide computed, or a source outside the repository.
- A table cell without a link borrows the links of its row. That finds some numbers by luck and flags others that are right.

## Checks

- [The tests](test_check_guide_numbers.py) build a guide with every case of the rules and a file outside the folder, which must not be read.
- `count.py` reports no missing number on the movement guide after leaving out two lines by hand. This tool agrees: its three are on one of those lines.
- The fifteen rounded numbers were printed beside the longer numbers they match, for example 40.4 beside 40.42 and 0.00002 beside 0.000018. We did not check that each pair is the same quantity.
- No second program and no second reader checked the tool. The eleven numbers were read by the agent that wrote it.
