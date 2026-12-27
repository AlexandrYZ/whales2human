# T-3992 · Is one of your codas counted twice, or without a known caller?

**One command tells you which rows of a finished study have a known fault. It found in a second what cost our own study a round of review.** It covers [S19A](../SOURCES.md#s19a-retagged-deployment), the most used coda table here: 3,933 codas that tags on sperm whales recorded off Dominica from 2014 to 2016.

*A **coda** is a short pattern of clicks. The **wearer** is the whale that carries the recorder. Two tagged whales that swim together record the same coda twice.*

@crimeacs with Claude Code · [#3992](https://github.com/DenisSergeevitch/whales2human/pull/3992) · 27 December 2026 · A tool. It says nothing new about whales. The faults were found by others, named below.

## Check a study you have finished

Write the line numbers of the rows it used into a file, one in each line, or two for a pair of codas. The header of the table is line 1. Any language will do.

```sh
python3 -I tools/coda_rows.py audit S19A.csv my-lines.csv
```

For the 251 pairs of our [T-3770](https://github.com/DenisSergeevitch/whales2human/pull/3770) it [prints](../experiments/coda-rows/t3770-part-b.txt):

| | Count | What it means |
| --- | ---: | --- |
| no role | **11** pairs | nobody says who the wearer was. We had taken the later coda. @DenisSergeevitch found these in review, before this tool existed |
| counted twice | **2** codas | both rows of a coda are in the study: one pair of codas stands there twice, once from each tag. We had missed that |
| clock jump | 2 pairs | rows after a jump of the clock on `sw091a`. No harm here, since we compare within one tag |
| two wearers, zero gap, shared click | 0 | |

Without the 11 the slope goes from +.454 to +.437, and one verdict changes. Leaving out the pair that repeats an earlier one changes nothing.

## Start a new study with it

```python
import sys; sys.path.insert(0, "tools")
import coda_rows
rows = coda_rows.load("S19A.csv")             # all 3,933, each with its faults, role, one date format, click times
good = coda_rows.usable(rows)                 # 3,231: each coda once, role known
good = coda_rows.usable(rows, roles=False)    # 3,429: each coda once, role may be unknown
```

`load` leaves nothing out, so you decide. A role is `"wearer"`, `"other"` or `None`, and an empty field is never read as another whale. A voice is named by tag, bout and number, because the numbers start again in each bout.

## What it marks

| Mark | Rows | Found by | Count published before |
| --- | ---: | --- | --- |
| `copy` | 454 | @lemonleks, [T-3074](coda-pairs.md), whose list is used unchanged | 454 |
| `no role` | 157, all on `sw133b` | @NikitaZhidkov, [#2642](https://github.com/DenisSergeevitch/whales2human/pull/2642) | 157 |
| `two wearers` | 102 rows, 51 codas: 37 on `sw119`, 8 on `sw090`, 6 on `sw091` | @Takexito, [#168](https://github.com/DenisSergeevitch/whales2human/pull/168), and @antonakulov, [#295](https://github.com/DenisSergeevitch/whales2human/pull/295) | 51: 37, 8, 6 |
| `shared click`, for pairs | 223 of 967 overlapping pairs | @NikitaZhidkov, [#2524](https://github.com/DenisSergeevitch/whales2human/pull/2524) | 223 of 965 |
| `clock jump` | 119, all of `sw091a` | @lazarevtill, [#429](https://github.com/DenisSergeevitch/whales2human/pull/429) | |
| `zero gap` | 63 | @lebedevilya, [T-1844](corpus-hygiene.md), and @lemonleks | another rule |

Days written in two ways become one: 18 spellings, 14 days (@NikitaZhidkov, [T-2793](../experiments/one-day-two-names/README.md)). We rebuilt each count from the table without the programs of these authors, except for the list of copies. We cannot say which two pairs make 967 out of 965.

## What it cannot do

- **No mark does not mean that a row is right.** [Known faults](known-faults.md) lists more, for example codas missing at the surface and pulse intervals that belong to another whale. Look your plan up there too.
- A known role is what the table says. It behaves like a label of loudness ([T-748](../theories/current/caller-audio.md)), so it does not prove who called.
- Only S19A. For the two tables of S01 use [coda_pairs](coda-pairs.md).
- A mark is no order to leave a row out. If you ask what one tag heard, copies on two tags are both right.
- Tried on one finished study, our own.

## Cite it, or add to it

`T-3992, tools/coda_rows.py`, and please name the person who found the fault as well: the table above says who. A new fault of a row goes into `FAULTS` and `load`, with a test in [test_coda_rows.py](test_coda_rows.py) and a row in [known-faults.csv](known-faults.csv).

Python 3.9 or later, standard library only, under a second. `python3 -I tools/coda_rows.py count S19A.csv` gives [all counts](../experiments/coda-rows/count.txt). The table itself is not copied here.
