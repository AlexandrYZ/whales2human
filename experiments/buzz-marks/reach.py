"""Which programs of this repository reach a word, by themselves or through the programs they import or name?

    python3 -I reach.py WORD [commands.csv]

WORD is a column or a file, here BUZZ_pres (the marks of the 2019 table S160W).
A program reaches it if the word is in its text, or if it imports or names a
program that does, over any number of steps. Imports are read with ast and not
run. Of two programs with one name the one in the same folder counts.
With commands.csv it prints those that have no row there."""
import ast
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def named(tree, ours):
    """Names of modules imported and of .py files written as text. `ours`: the folders and files of this repository."""
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            yield from (a.name.split(".")[-1] for a in n.names)
        elif isinstance(n, ast.ImportFrom):
            parts = (n.module or "").split(".")
            yield parts[-1]
            if n.level or {parts[0], parts[-1]} & ours:         # "from math import floor" is no link to floor.py
                yield from (a.name for a in n.names)
        elif isinstance(n, ast.Constant) and isinstance(n.value, str):
            if re.fullmatch(r"[\w./-]+\.py", n.value):
                yield Path(n.value).stem


def main(word, table=None):
    text = {}
    for folder in ("experiments", "tools"):
        for p in (ROOT / folder).rglob("*.py"):
            if p.resolve().parent != Path(__file__).resolve().parent:
                text[str(p.relative_to(ROOT))] = p.read_text(errors="replace")
    by_name = {}
    for k in text:
        by_name.setdefault(Path(k).stem, []).append(k)
    ours = set(by_name) | {q.name for k in text for q in Path(k).parents}
    uses, broken = {}, 0
    for k, t in text.items():
        uses[k] = set()
        try:
            tree = ast.parse(t)
        except SyntaxError:
            broken += 1
            continue
        for m in named(tree, ours):
            all_ = by_name.get(m, [])
            near = [x for x in all_ if Path(x).parent == Path(k).parent]
            uses[k] |= set(near or (all_ if len(all_) == 1 else [])) - {k}
    own = {k for k, t in text.items() if word in t}
    got = set(own)
    while True:
        more = {k for k in text if k not in got and uses[k] & got}
        if not more:
            break
        got |= more
    print(f"{len(text)} programs, {broken} not readable; {len(own)} name {word}, {len(got)} reach it")
    if table:
        rows = {r["program"] for r in csv.DictReader(open(table))}
        left = sorted(got - rows)
        print(f"{len(left)} of them have no row in {Path(table).name}")
        print("\n".join(left))
    else:
        print("\n".join(sorted(got)))


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3) or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    main(*sys.argv[1:])
