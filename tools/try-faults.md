# T-5294 · Which known faults change what your program says?

**Put `tools/try_faults.py` in front of the command that runs your program. It hands the program copies of [S19A](../SOURCES.md#s19a-retagged-deployment) in which one [known fault](known-faults.md) is put right, and shows which numbers move.** 14 of the 17 faults on the list for this table can be tried. On 124 published commands the tool gave the answer of the merged audits in 192 of 205 cases. In 12 of the other 13 the fault that counts sits in a second table, which the tool names but does not repair. For the program in the middle, 6 of the 14 faults are settled and 8 are left to think about.

@sergey-nechaev with Claude Code (Opus 5.6) · [#5294](https://github.com/DenisSergeevitch/whales2human/pull/5294) · 31 December 2026 · A tool and its trial. It says nothing about whales. It answers the third point of [#5193](https://github.com/DenisSergeevitch/whales2human/issues/5193), a small check of what a program does.

## Use it

```sh
python3 tools/try_faults.py experiments/mine/score.py S19A.csv out.json      # your command, with the tool in front
```

[A program with two faults](answer-faults-trial/without-1.py) from the trial of [T-4989](answer-faults.md) asks how long five-click codas last. After 4 seconds the tool says, among other things:

```text
All repairs together: changes numbers by up to 22.2%, in 4 lines
    {'days': 18, 'codas': 2973, 'mean_duration': 0.863168164}
 -> {'days': 14, 'codas': 2629, 'mean_duration': 0.860234657}

One at a time
  coda-two-dates: changes numbers by up to 22.2%, in 3 lines
      {'days': 18, 'codas': 2973, 'mean_duration': 0.863168164}
   -> {'days': 14, 'codas': 2973, 'mean_duration': 0.855565161}
      Do: Turn every date into one form before you group by it.
```

| What it says | What you do |
| --- | --- |
| **One at a time**, a fault changes something | Follow the line `Do`, or say on your page why the published rows are right for your question. If you ask what one tag heard, a coda on two tags is no fault |
| **If …**, a second line under a fault | There is another way to put it right, for example to leave the rows out. If your program does that itself, little or nothing changes here |
| **In doubt** | Nobody knows the right value. The tool only changes the field to see whether your program uses it. If it does, read the row |
| **Another table that your program opens has the same fault** | The tool puts right S19A only. Look yourself what your program takes from the other table |
| **Settled** | The fault does not touch what your program prints or writes. `tools/answer_faults.py` takes these lines as answers |
| **Cannot tell, the program stops** | A check in your program refuses the repaired table, for example one that expects 3,933 rows. Take the check out for this run |

The most telling change stands first: a word such as held or true, then a p that crosses .05, .025 or .01, then a sign, then the size. "Only whole numbers" often means counters of rows.

`--only coda-two-dates,coda-second-tag` tries these alone, `--limit 60` stops a run after 60 seconds, `--json FILE` keeps the result, and `--list` says what it can try.

**It runs your program up to 22 times.** Run only what you would run anyway. Neither the program nor the table is changed, and a check of the table's hash still passes. At the end the program runs once more on the published table, so the files that it writes hold those numbers again. A file that it adds to, or whose name depends on the data, can keep something from a trial. Let such a program write into a folder of its own.

## What it tries

| Fault | What the copy has |
| --- | --- |
| `coda-two-dates` | one name for each day |
| `coda-second-tag` | each coda once, by [coda-pairs.csv](coda-pairs.csv). If that changes something, also with the other of the two rows left out |
| `s19a-click-twice` | each click once, by [mend.py](../experiments/s19a-rows/mend.py) |
| `s19a-joined-codas` | codas that share a row cut apart, by the same program. If that changes something, also without these rows |
| `dialogue-lost-clicks` | the two lost clicks |
| `s19a-hour-early` | seven starting times an hour later, by [hour.py](../experiments/hour-early/hour.py) |
| `coda-numbers-restart` | a number of its own for each other whale of each conversation |
| `coda-two-wearers` | without the codas that two tags both credit to their wearer |
| `coda-after-tag-off` | without the codas after the tag came off |
| `s19a-133b-focal`, in doubt | the tag whose field is empty gets a wearer, whale 2. If that changes something, also without this tag |
| `coda-loudness-label`, in doubt | the wearer and whale 2 have changed places |
| `coda-ipi-of-others`, in doubt | the pulse intervals of other whales stand one row off and are a tenth longer |
| `coda-shared-click`, in doubt | the click that two codas share comes 4 ms later in the second |
| `s06-skipped-seconds`, in doubt | the codas of 091a after 6,432 s come 11.23 s later |

When rows go or are cut, the links from coda to coda are worked out again, and three lists that name lines of the table follow. One more run changes the order and the number of the callers. If nothing changes then, your program does not use who called, and the five faults about callers are settled at once.

## Does it answer right?

Merged audits had put three of these faults right in thousands of runs. So for many published commands the answer is on record. [The plan](../experiments/try-faults/plan.md) stood before the tool ran on any of the 124 commands of [the lot](../experiments/try-faults/lot.csv). A first pass showed gaps, which I closed, so the pass that counts is not blind.

| Fault | Same answer as the audit |
| --- | --- |
| `s19a-click-twice`, [T-4592](../experiments/s19a-rows/README.md) | 90 of 90 |
| `s19a-hour-early`, [T-4543](../experiments/hour-early/README.md) | 69 of 69 |
| `coda-two-dates`, [T-2793](../experiments/one-day-two-names/README.md) by @NikitaZhidkov | 33 of 46 |
| Together | **192 of 205** |

- **Twelve of the 13 others read a second table with the same fault,** `DominicaCodas.csv` of S01. The audit had repaired both. With S19A alone put right nothing changes in any of the twelve. With S01 alone the change is there. The tool names that table and does not call the fault settled. If you count these twelve as wrong, it misses the limit that I had set, one wrong answer in 20.
- **The last one is a running time** that the program prints. The audit took it for a change, and in one more command so did the tool. Now it leaves running times out. I ran all 124 commands again after that, and no other answer changed.
- **Eleven of the 14 repairs have no such record.** They run and are compared in the same way, but whether each of them is right rests on [the tests](test_try_faults.py) and on the audits that it takes the repair from.
- **For the program in the middle 8 of the 14 faults were left,** 4 to 11 in the 60 programs that were asked about all. That took about 17 seconds, 73 at most. The eight short programs of the trial of [T-4989](answer-faults.md), which count one thing, keep 3 to 5.

## What it cannot do

- **It knows this one table.** All others stay as published, S01 among them, which has many of the same faults. The tool names the other tables that it recognises by [their hash](sources.sha256).
- **`Settled` speaks for one command and what it prints and writes.** A program that prints only "held" hides a number that moved. Let it print the numbers.
- **It does not know what is right for your question.** A change is a reason to look, no proof of an error.
- **It reads your output as lines of text, and a JSON result as one line for each value.** It knows a p by its name, such as `p = .03`, `p_value: 0.03` or `p_shift=0.2`, and not in a column of a table. There it only sees that a number moved.
- **Only Python programs that open the table with Python**, as `csv`, pandas and numpy do. A table read by duckdb, by polars or by another program that yours starts is not swapped. The tool says so.
- **Some programs change by themselves.** The tool runs yours twice on the published table and leaves out the lines that differ. In the second run the clocks of Python's `time` module go ten times as fast, so a running time that your program takes from them and prints comes out different there. A number drawn without a fixed seed can still differ for the first time in the third run, and so can a time of day in whole minutes.
- Three faults of S19A have to be read: `coda-surface-gap`, `s19a-notebook` and `coda-odd-rows`. A fault that nobody has listed is not tried.

## Cite it, or add to it

`T-5294, tools/try_faults.py`, and the person who found the fault. [known-faults.csv](known-faults.csv) names them. A new fault needs a function in `changes`, its ID in `RIGHT`, `CALLED` or `DOUBT`, and a case in [test_try_faults.py](test_try_faults.py).

Python 3.11 or later on macOS or Linux, standard library only. In older versions a table that is opened with `pathlib` would not be swapped, so the tool stops there.
