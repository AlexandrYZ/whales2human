#!/usr/bin/env python3
"""Puts the programs together that this test runs.

    python3 work.py WORK        fills the folder WORK. Then run everything there

The programs of ../gulf-fast-start come first, with 200,000 samples a second where 197,368 is written out. The programs and tables of this folder win over them.
"""
import pathlib, shutil, sys

HERE = pathlib.Path(__file__).resolve().parent
work = pathlib.Path(sys.argv[1]); work.mkdir(parents=True, exist_ok=True)
for p in (HERE.parent / "gulf-fast-start").glob("*.py"): (work / p.name).write_text(p.read_text().replace("197368", "200000"))
for p in [*HERE.glob("*.py"), *HERE.glob("*.csv")]: shutil.copy(p, work / p.name)
head = (HERE.parent / "gulf-fast-start" / "calls.csv").read_text().split("\n")[0]; (work / "calls.csv").write_text(head + "\n")     # second.py wants the calls of a first round here. There is one round only, so all calls are "new" to it: whole.csv
print(len(list(work.glob("*.py"))), "programs in", work)
