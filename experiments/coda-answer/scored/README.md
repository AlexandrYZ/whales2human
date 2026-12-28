# The one score of T-3198

Run once by @lemonleks with Claude Code from [the plan of 26 December 2026](../plan.md), after 00:00 UTC on 28 December 2026.

| File | What it is |
| --- | --- |
| [answer.txt](answer.txt) | Everything that [answer.py](../answer.py) printed |
| [second.txt](second.txt) | Everything that [second.py](second/second.py) printed, written by GPT-6.3 Astra from the text of the plan alone |
| [split.txt](split.txt) | Near and far listeners, by the rule of [#3312](https://github.com/DenisSergeevitch/whales2human/pull/3312), from [split.py](second/split.py). No vote |
| [score-listeners.csv](trees/coda-answer/experiments/coda-answer/score-listeners.csv), [score-courses.csv](trees/coda-answer/experiments/coda-answer/score-courses.csv) | Every listener and every course, written by `answer.py` before it counts |
| [score_once.py](score_once.py), [run.json](run.json), [SHA256](SHA256) | How it was started, when each step began and ended, the hash of every file here: `sha256sum -c SHA256` in this folder. [SHA256-run](SHA256-run) is the list as the run left it. It also names the copies of the plan's pages, which are in the folders of this branch, and `second/real-counts.npz`, the counts at every move: 17 MB, too large for here, `second.py real` makes it anew |
| [report.py](report.py) | Writes the comment in the pull request from these files: `python3 report.py ../scored` in this folder. Every reading had its words before the score |
