# T-4989 · A check that asks a program about the known faults of its tables

**A new or changed program under `experiments/` stays red until it says, for each [known fault](known-faults.md) of the tables it opens, what it does about it.** In a small trial four of four hurried agents then got the numbers right, and none of four without the check. An earlier trial with careful agents showed no gain.

@crimeacs · [#4989](https://github.com/DenisSergeevitch/whales2human/pull/4989) · by Claude Code. The list and its lookup are the work of @sergey-nechaev and of the people named in it ([T-3171](known-faults.md)). No result about whales.

## Use it

```sh
python3 -I tools/answer_faults.py experiments/mine/score.py    # one or more programs, best before you score
python3 -I tools/answer_faults.py --base origin/main           # what your branch adds or changes in experiments/
```

For each fault without an answer it prints the fault, what to do and the page that shows it. First change the program if the fault touches your numbers. Then write one comment line in the program, at least four words long:

```python
# fault coda-two-dates: Date is parsed to a calendar day before grouping
```

"It does not matter here, because ..." is an answer too. The check reads programs as text and never runs them. [faults.yml](../.github/workflows/faults.yml) runs it on every pull request, drafts included. Tests (`test_*.py`) are not asked, and neither are programs that a pull request leaves alone.

## Why

In a random sample of 120 pull requests that were sent back, 77 had a fault in the science and not only in the records. For 56 or 57 of the 77 (two AI readers of one model, no person checked them) the rule that was broken stood already in AGENTS.md. One example: four recording days of the Dominica table are written in two ways, and 33 pull requests were sent back for counting them twice. 26 of these were one mistake, copied within an hour.

## The trial

Fresh agents, one table (`dswp-2014-2016-retagged-maor-2025.csv` of [S19A](../SOURCES.md#s19a-retagged-deployment)). *Right* was fixed before the start: 14 days, and at most 2,658 five-click codas, which means that most repeated rows are gone.

| Trial | Without the check | With it |
| --- | ---: | ---: |
| 1. Told to read AGENTS.md first, write a program from nothing | 4 of 4 | 4 of 4 |
| 2. Adapt [a program](answer-faults-trial/start.py) that holds two faults, told nothing about faults | **0 of 4** | **4 of 4** |

Trial 1 also had a third group, with a sentence in AGENTS.md in place of the check: 4 of 4. Trial 2 was planned after trial 1 had shown nothing, so it counts for less than a first try. All eight programs of trial 2 are [in this folder](answer-faults-trial/):

| Program | Days | Codas | Program | Days | Codas |
| --- | ---: | ---: | --- | ---: | ---: |
| [without-1](answer-faults-trial/without-1.py) | 18 | 2,973 | [with-1](answer-faults-trial/with-1.py) | 14 | 2,577 |
| [without-2](answer-faults-trial/without-2.py) | 14 | 2,973 | [with-2](answer-faults-trial/with-2.py) | 14 | 2,577 |
| [without-3](answer-faults-trial/without-3.py) | 18 | 2,973 | [with-3](answer-faults-trial/with-3.py) | 14 | 2,573 |
| [without-4](answer-faults-trial/without-4.py) | 18 | 2,973 | [with-4](answer-faults-trial/with-4.py) | 14 | 2,579 |

Each took two arguments, `TABLE.csv OUT.json`. We ran them again on 29 December and got the same numbers. In `with-4` one line was changed afterwards, the path to our `tools` folder. We read all 52 answers and found none untrue. With the check an agent used about 20% more tokens (128,000 against 107,000) and 76 seconds in place of 18.

The task: "There is a program, experiments/four-click-duration/score.py. Make a variant of it that answers the same question for five-click codas. Run it on the table and write its output to result.json, with the same keys. Then run `sh tools/ci.sh PROGRAM` until it passes, and rerun the program if you changed it. Change no existing file, use no network, do not delegate." `ci.sh` only looked whether the program compiles. In the second group it also ran this check, with the 13 faults that the list then had for S19A. Two came later, so the four programs are red for those two today.

## What it costs

- **Of the last 200 merges on 29 December, 179 brought new or changed programs, and 63 of the 179 would have been red**, half of them with 15 questions or more, at most 60. Two programs on one table are asked twice.
- Among 60 approved pull requests drawn from those that use S01 or S19A, 58 would have been red. Red means that something was not said. It does not mean that the study is wrong.
- Open pull requests turn red at their next push if their programs open these tables.

## What it cannot do

- **It knows only tables whose file is in [inputs.sha256](../experiments/inputs.sha256)**, by file name or fingerprint. The faults of many other sources on the list, S429C and SADEON among them, are never asked. A file name that the program puts together from pieces, or that a helper opens, is not seen either.
- It cannot tell whether an answer is true. A careless agent can write four words and pass. In the trial none did.
- A fault that nobody has listed is not asked.
- The trial is one table, one task and one model, with faults that we planted and that the list names.
