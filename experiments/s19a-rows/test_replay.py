"""Checks on a small made-up repository that replay.py compares only what ends well on the published table. Run from anywhere with Python 3.11 or
later: python3 experiments/s19a-rows/test_replay.py"""
import csv
import importlib.util
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
READ = "import sys\nrows=open(sys.argv[1]).read().split()\n"
STAR = "try:\n    assert False\nexcept AssertionError:\n    print('fine')\n    raise SystemExit\n"                # past its own check it goes on to the next line
AWAY = "does not run here, it ends with "
# a program for each row of the list: what follows READ, the word for the two repaired tables in the list, what replay.py has to say
ROWS = {
    "same": ("print('a')", "same", "same"), "other": ("print(rows)", "other", "other"), "stops": ("print({'3': 3}[rows[-1]])", "stops", "stops"),
    "code": ("print('a')\nsys.exit(rows[-1] != '3')", "other", "other"),                                             # the same print, another exit code
    "trace": ("raise ValueError('always')", "same", AWAY + "1 on the published table: ValueError: always"),
    "quiet": ("sys.exit('missing input')", "same", AWAY + "1 on the published table: missing input"),                # no error text of Python
    "silent": ("sys.exit(2)", "same", AWAY + "2 on the published table: no message"),
    "half": ("print('a')\nsys.exit('missing input')", "same", AWAY + "1 on the published table: missing input"),     # it prints something first
    "meant": ("print(rows)\nsys.exit(3)", "other", "other"),                                                         # its code stands in INTENDED
    "words": ("sys.exit(sys.argv[2:] != ['one tag'])", "same", "same"),                                              # an argument of two words
    "star": ("assert len(rows) == 3 and rows[-1] == '3'\nprint(rows)", "other*", "other*"),
    "lost": (STAR + "sys.exit('missing input')", "same*", "does not run here without its checks, it ends with 1 on the published table: missing input"),
    "first": ("open(sys.argv[2], 'w').write('half')\nsys.exit('missing input')", "", ""),                            # an earlier step that leaves half a file
    "after": ("print(open(sys.argv[2]).read())", "same", "does not run here, the earlier command 13 ends with 1 on the published table: missing input"),
    "gives": ("open(sys.argv[2], 'w').write('a')\nsys.exit('a wrong table' if rows[-1] != '3' else 0)", "", ""),      # an earlier step that fails on the repaired tables only
    "takes": ("print(open(sys.argv[2]).read())", "same", "same the earlier command 15 ends with 1 on this table: a wrong table"),
}
NEEDS = {"after": "13", "takes": "15"}
ARGUMENTS = {"words": " 'one tag'"} | dict.fromkeys(("first", "after", "gives", "takes"), " $O/made.txt")


def row(number, name):
    word = ROWS[name][1]
    return {"id": number, "program": f"experiments/{name}.py", "arguments": "$D/S19A.csv" + ARGUMENTS.get(name, ""), "seconds": 1, "clicks": word, "both": word, "needs": NEEDS.get(name, "")}


with tempfile.TemporaryDirectory() as t:
    repo, work, originals = (Path(t).resolve() / n for n in ("repo", "work", "originals"))
    for p in (repo / "tools", repo / "experiments/s19a-rows", work / "names", work / "fix/clicks", work / "fix/both", work / "w/home", originals):
        p.mkdir(parents=True)
    (repo / "tools/rerun.py").write_bytes((ROOT / "tools/rerun.py").read_bytes())
    text = (ROOT / "experiments/s19a-rows/replay.py").read_text()
    assert text.count("\nINTENDED = {}") == 1
    (repo / "experiments/s19a-rows/replay.py").write_text(text.replace("\nINTENDED = {}", f"\nINTENDED = {{'{[*ROWS].index('meant') + 1}': 3}}"))
    for name, (body, *_) in ROWS.items():
        (repo / f"experiments/{name}.py").write_text(READ + body + "\n")
    with open(repo / "experiments/s19a-rows/commands.csv", "w", newline="") as f:
        w = csv.DictWriter(f, ("id", "program", "arguments", "how", "seconds", "clicks", "both", "exact", "without", "needs", "prints_to", "reads"), restval="")
        w.writeheader()
        w.writerows(row(i, name) for i, name in enumerate(ROWS, 1))
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false"]
    for c in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "x"]):
        subprocess.run(git + c, cwd=repo, check=True)

    # a WORK as prepare() leaves it, without the real tables
    spec = importlib.util.spec_from_file_location("rerun", ROOT / "tools/rerun.py")
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    for folder, table in (("names", "1\n2\n3\n"), ("fix/clicks", "1\n2\n4\n"), ("fix/both", "1\n2\n4\n")):
        (work / folder / "S19A.csv").write_text(table)
    tool.trees(work / "names", {n: work / "fix" / n for n in ("clicks", "both")}, work)
    for copy in (work / "repo", work / "w/repo"):
        subprocess.run(["git", "clone", "-q", repo, copy], check=True)
    (work / "made-by-replay").write_text("")

    listed = sum(bool(word) for _, word, _ in ROWS.values())
    r = subprocess.run([sys.executable, repo / "experiments/s19a-rows/replay.py", originals, work, "--lot", str(listed)], cwd=t, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    said = {m[1]: "\n".join(l.strip() for l in m[2].splitlines()) for m in re.finditer(r"(?m)^\d+  experiments/(\w+)\.py .*\n((?:  .*\n)+)", r.stdout)}
    for name, (_, word, expected) in ROWS.items():
        assert not word or said[name] == (expected if expected.startswith("does not") else f"clicks: {expected}\nboth: {expected}"), (name, said.get(name))
    away = sum("does not run here" in x[2] for x in ROWS.values())
    assert r.stdout.endswith(f"\n{listed} commands, 0 results that are not those of commands.csv, {away} commands that do not run here\n"), r.stdout[-300:]
print("ok")
