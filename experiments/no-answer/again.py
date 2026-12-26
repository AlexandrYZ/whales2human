"""Run the published commands that read who called when in the Dominica exchanges again, on tables in which no whale can have answered another.

  python3 -I experiments/no-answer/again.py list                                 the commands
  python3 -I experiments/no-answer/again.py inputs ORIGINALS INPUTS              the inputs under the names of inputs.csv, found in ORIGINALS by their SHA-256
  python3 -I experiments/no-answer/again.py lay TABLES INPUTS OUT                the tables of tools/no_answer.py under every name that INPUTS gives to them
  python3 -I experiments/no-answer/again.py run STAGE WORK INPUTS LAID [--jobs 4] [--limit 60] [--only FILE]

Start it in the root of a checkout. INPUTS holds the inputs under the names that the commands use, LAID what `lay` wrote. WORK is a new
folder outside the checkout. tools/rerun.py (T-2643) runs the commands, the file of experiments/one-day-two-names (T-2793) reads from the
pages what to fill in for a variable. The stages, one after the other in the same WORK:

  plain    the published tables only
  screen   also the first eight tables of `family` and `turned`. Only the first of each if no p and no range of a difference moves on them
  fresh    the next twenty tables of `family` and `turned`, for the commands whose numbers stand in FILE
  all      twenty tables of `all`, for the commands whose numbers stand in FILE

For a block with a program that needs over 25 s, `fresh` and `all` take ten tables of each world.
"""
import csv
import gzip
import hashlib
import importlib.util
import json
import os
import queue
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = Path(os.environ.get("NO_ANSWER_ROOT", HERE.parents[2]))
sys.path.insert(0, str(ROOT / "tools"))
import rerun  # noqa: E402

spec = importlib.util.spec_from_file_location("names_again", ROOT / "experiments/one-day-two-names/again.py")
names_again = importlib.util.module_from_spec(spec)
spec.loader.exec_module(names_again)

DIALOG, RETAG, SOURCES = "$D/S01/sperm-whale-dialogues.csv", "$D/retag.csv", {"S01": "$D/S01/sperm-whale-dialogues.csv", "S02": "$D/pacific_coda_data.csv", "S03": "$D/S03.csv",
                                                                                "S04": "$D/S04", "S05": "$D/Haifa_annotations.csv", "S782M": "$D/med.csv", "S28V": names_again.BOOK}
WORN, PHOTOS = "experiments/behaviour-labels/deployments.csv", "$D/Konrad_Sperm_Whale_PhotoID_Dominica_2005_2016.xlsx"
# what a reader has to fill in for a variable or a word, read by hand from the pages of commands that had not found their files
names_again.OWN.update({"experiments/fifth-uncertainty/": {"CSV": DIALOG}, "experiments/tempo-before-onset/": {"CSV": DIALOG}, "experiments/sixth-after-six/": {"CSV": RETAG},
                        "experiments/coda_1485": {"DIALOG": DIALOG, "MAY": "$D/S04"}, "experiments/role_position_rank": {"DIALOG": DIALOG}, "experiments/offset-effort/": {"$D/S01/$f": DIALOG},
                        "experiments/w01_count_hazard": SOURCES, "experiments/w01_birth_rival": SOURCES, "experiments/w02_conditional_return": {"FILE": DIALOG, "DIR": "$D/S06"},
                        "experiments/recheck-exclusive-double-mark-order/": {"RETAG_CSV": RETAG, "DOMINICA_CODAS_CSV": "$D/DominicaCodas.csv"}, "experiments/third_pull": {"$(mktemp)": DIALOG},
                        "experiments/called-over/": {"DIR": "$D"}, "experiments/known-callers/": {"INPUTS": "$D"}, "experiments/approval-notes/": {"INPUTS": "$D"}, "experiments/reinforcement": {"data": "$D"},
                        "experiments/rhythm_specificity": {"INPUT": "$D"}, "experiments/paired_response": {"ROOT": "$D"}, "experiments/mismatch-risk/": {"ROOT": "$D"}, "experiments/receiver-listing/": {"S06": "$D/S06"},
                        "experiments/compass-audit/companions_check": {"CODAS.csv": RETAG},
                        "experiments/recheck-": {
                            "RETAG": RETAG, "RETAG_CSV": RETAG, "DOMINICA_CODAS_CSV": "$D/DominicaCodas.csv", "CODAMD_CSV": "$D/codamd.csv", "S148M.Rd": "$D/S148M/Manuscript_mtab_etab.Rd", "S300F.pdf": "$D/PLOTS.pdf", "PHOTOGRAPHS": PHOTOS, "WEAR.csv": WORN,
                            "DEPLOYMENTS": WORN, "DIVES": "experiments/labels-use/dives.csv", "BOUTS": "experiments/behaviour-labels/bouts.csv", "../private": "$D", "../private/surface-run": "/tmp/surface-run",
                            **{x: "$D/S06" for x in ("S06", "S06_DIR", "MAT_DIR", "DATA/S06", "D/S06", "../private/S06")}, **{x: "$D/S04" for x in ("OTHER_MAT_DIR", "[S06_DIR", "...]")},   # S04 holds no record of a tag
                            **{f"MAT{x}": f"$D/S06/sw15_{x.lower()}prh10.mat" for x in ("078A", "078C", "090A", "090B", "091A", "091B")}}})
names_again.WORDS.update({"DIALOGUES.csv": DIALOG, "DIALOGUES_CSV": DIALOG, "S01_CSV": DIALOG, "PATH_TO_S01": DIALOG, "../s01.csv": DIALOG, "INPUT_DIR/s19a.csv": RETAG, "../overlap-s19a.csv": RETAG,
                          "../s19a-audit.csv": RETAG, "../S04": "$D/S04", "~/whales-data/S04": "$D/S04", "../behaviour-labels/deployments.csv": WORN,
                          **{x: "$D/clall.txt" for x in ("../private/clall.txt", "D/clall.txt", "DATA/clall.txt")}})
NEW = re.compile(r"(?:\.\./private|/private|PRIVATE)/.+|(?:PRIVATE|LOCAL)_CASES[._]\w+")   # a file that the program makes itself
HASHES = {"17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856": "retag.csv", "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2": "sperm-whale-dialogues.csv"}
TABLE = r"S19A|s19a|[Rr]etag|RETAG|dswp-2014|sperm-whale-dialogues|\bS01\b|DIALOG|dialogues"
TIME = r"TsTo"
OWN = "tools/rerun.py", "one-day-two-names", "pacific-steps", "no-answer", "no_answer", "slow-click-rest", "slow-click-surfacing", "slow-click-hunt-over"  # the last three belong to tests on other tables that wait


def chosen():
    """Programs that name one of the two tables and the column with the time of a coda, themselves or in a program that they use."""
    programs, a, _ = rerun.chosen(TABLE, "")
    _, b, _ = rerun.chosen(TIME, "")
    return programs, {f for f in a & b if not any(x in f for x in OWN)}


def give(originals, out):
    """Every input under each name that the commands use for it. What inputs.csv has from the repository or its history is taken from there."""
    have, missing = {}, 0
    for d, _, files in os.walk(originals, followlinks=True):
        for f in files:
            digest = hashlib.sha256()
            with open(Path(d, f), "rb") as g:
                for part in iter(lambda: g.read(1 << 22), b""):
                    digest.update(part)
            have[digest.hexdigest()] = Path(d, f)
    for r in csv.DictReader(open(HERE.parent / "inputs.csv", newline="")):
        to = Path(out, r["name"])
        to.parent.mkdir(parents=True, exist_ok=True)
        path, _, commit = r["from"].partition(" at ")
        if to.exists():
            continue
        if r["sha256"] in have:
            try:
                os.link(have[r["sha256"]].resolve(), to)           # takes no space. No program can write there, see rerun.FENCE
            except OSError:
                shutil.copyfile(have[r["sha256"]], to)
        elif commit or (ROOT / path).is_file():
            to.write_bytes(subprocess.run(["git", "show", f"{commit or 'HEAD'}:{path}"], cwd=ROOT, capture_output=True, check=True).stdout)
            if hashlib.sha256(to.read_bytes()).hexdigest() != r["sha256"]:
                sys.exit(f"{path} is another file now. Take the checkout at bd0fae9077.")
        else:
            missing += 1
            print("missing:", r["name"], r["from"], r["sha256"])
    print(missing, "missing")


def lay(tables, inputs, out):
    for d, _, files in os.walk(inputs, followlinks=True):
        for f in files:
            path = Path(d, f)
            if path.suffix == ".csv" and path.stat().st_size < 5e6:
                kind = HASHES.get(hashlib.sha256(path.read_bytes()).hexdigest())
                for table in sorted(Path(tables).iterdir()) if kind else ():
                    to = Path(out, table.name, path.relative_to(inputs))
                    to.parent.mkdir(parents=True, exist_ok=True)
                    os.link(table / kind, to)


def says(passes, name):
    """Does a p or a range of a difference, or a line beside it, differ between the published tables and this one?"""
    spec = importlib.util.spec_from_file_location("values_of_runs", HERE.parent / "values.py")
    values = importlib.util.module_from_spec(spec)                 # not at the top: a published program can have a module of the same name
    spec.loader.exec_module(values)
    for a, b in zip(passes["plain"], passes[name]):
        old, new = (values.of({"": r["out"], **r["files"]})[0] for r in (a, b))
        if a["code"] == b["code"] == 0 and any(k not in new or new[k][3] != v[3] for k, v in old.items()):
            return True
    return False


class Bare(names_again.OneCore):
    """The same program without its assert statements, where one of them only says that this is not the published table."""
    on = threading.local()

    def __init__(self, command, **k):
        at = next((n for n, a in enumerate(command) if a == "-P"), None)
        super().__init__(command[:at] + ["-O"] + command[at:] if at and getattr(self.on, "now", False) else command, **k)


SCREEN = [f"{world}{n:02d}" for n in range(1, 9) for world in ("family", "turned")]
LATER = {"fresh": [f"{world}{n:02d}" for n in range(9, 29) for world in ("family", "turned")], "all": [f"all{n:02d}" for n in range(1, 21)]}


def block(home, work, names, steps, changed, limit, before, stage):
    """The runs of one block that a stage asks for. A program whose assert statement refuses another table is run without its assert statements,
    on the published table too."""
    passes = before["passes"]
    go = lambda which: rerun.run_block(home, work, names, steps, {k: changed[k] for k in which}, limit, passes)
    now, files = go([]), set(changed[SCREEN[0]])
    if stage == "plain" or not any(rerun.reached(passes["plain"], k, files) for k in range(len(passes["plain"]))):
        return now
    try:
        Bare.on.now = before.get("bare", False)
        if stage in LATER:
            return go(LATER[stage][:len(LATER[stage]) // 2] if any(r["sec"] > 25 for r in passes["plain"]) else LATER[stage])
        now = go(SCREEN[:2])
        if any(r["code"] == 0 != q["code"] and "AssertionError" in q["err"] for k in SCREEN[:2] for r, q in zip(passes["plain"], passes[k])):
            Bare.on.now = True
            passes.clear()
            now = go(SCREEN[:2])
        return go(SCREEN) if any(says(passes, k) for k in SCREEN[:2]) else now
    finally:
        now["bare"], Bare.on.now = getattr(Bare.on, "now", False), False


def results(s, k, a):
    """A new temporary folder or file after another argument is for the results. rerun.put takes it for the inputs."""
    before = s["given"][k - 1] if k else "-"
    if a in ("$(mktemp", "$(mktemp -d)") and (before[:1] != "-" or before[:5] == "--out" or s["program"].startswith("experiments/closing-support/")):
        return "@OUT"
    return "/tmp/made.txt" if a == "$(mktemp)" and before[:1] != "-" else a


put = rerun.put
rerun.put = lambda given, root, out, names: [str(out) if a == "@OUT" else a for a in put(given, root, out, names)]


def blocks():
    """The blocks with a chosen command, and the commands. A block gets the earlier steps of its page that make a file which it reads."""
    programs, wanted = chosen()
    every, number = names_again.filled(wanted, programs)
    before, page_now = [], None
    for page, line, steps in every:
        if page != page_now:
            before, page_now = [], page
        for s in steps:
            s["given"] = [f"/tmp/{Path(a).name}" if NEW.fullmatch(a) else results(s, k, a) for k, a in enumerate(s["given"])]
        kept = {s["stdout"] for s in steps if re.fullmatch(r"[\w-]+\.\w+", s["stdout"] or "")}   # "> score.json", read by the next command
        for s in steps:
            s["stdout"] = f"/tmp/{s['stdout']}" if s["stdout"] in kept else s["stdout"]
            s["given"] = [f"/tmp/{a}" if a in kept else a for a in s["given"]]
        reads = set().union(*(rerun.tail(s) for s in steps if s["id"] is not None))
        made = [{**s, "id": None} for s in before if s["stdout"] and Path(s["stdout"]).name in reads or any(Path(w).name in reads for k, w in zip(s["given"], s["given"][1:]) if k.startswith("-") and "out" in k)]
        before += [{**s} for s in steps]
        steps[:0] = made
    return every, number


def run(work, inputs, tables, jobs, limit, stage, only):
    every, number = blocks()
    work.mkdir(parents=True, exist_ok=True)
    place, changed = rerun.trees(inputs, {t.name: t for t in sorted(tables.iterdir())}, work)
    names = {}
    for f in sorted(place["plain"].rglob("*"), key=lambda p: (len(p.parts), p)):
        names.setdefault(f.name, str(f.relative_to(place["plain"])))
    (work / "runs").mkdir(exist_ok=True)
    if not (work / "repo").exists():
        (work / "repo").mkdir()
        tar = subprocess.run(["git", "archive", "HEAD"], capture_output=True, check=True).stdout
        subprocess.run(["tar", "-x", "-C", str(work / "repo")], input=tar, check=True)
        git = subprocess.run(["git", "rev-parse", "--absolute-git-dir"], capture_output=True, text=True, check=True).stdout
        (work / "repo/.git").write_text("gitdir: " + git)          # some programs read an older revision with git. The fence lets them write nothing there
    todo, ran = queue.Queue(), {}
    for n, (page, line, steps) in enumerate(every):
        f = work / "runs" / f"{n:04d}.gz"
        before = json.load(gzip.open(f, "rt")) if f.exists() else dict(passes={}, done="", steps=[], page=page, line=line)
        if (before["page"], before["line"]) != (page, line):
            sys.exit("WORK holds runs of another revision. Take a new folder.")
        for s, r in zip(before["steps"], before["passes"].get("plain", ())):
            if s["id"] is not None and r["code"] == 0:
                ran.setdefault(s["id"], n)                         # the first block in which a command ends well
        ids = {s["id"] for s in steps} - {None}
        if stage not in before["done"].split() and (only is None or ids & only):
            todo.put((n, page, line, steps, before))
    print(f"{len(number)} commands in {len(every)} blocks, {todo.qsize()} to look at", flush=True)

    def worker(i):
        home = work / f"w{i}"
        if not (home / "repo").exists():
            shutil.copytree(work / "repo", home / "repo")
        (home / "home").mkdir(parents=True, exist_ok=True)
        while True:
            try:
                n, page, line, steps, before = todo.get_nowait()
            except queue.Empty:
                return
            ids = {s["id"] for s in steps} - {None}
            if only is not None:
                ids &= only
            if all(ran.get(k, n) != n for k in ids):               # each command once is enough
                continue
            start = time.time()
            try:
                now = block(home, work, names, steps, changed, limit, before, stage)
            except Exception as e:                                 # one odd block must not stop the others
                print("block", n, page, line, repr(e)[:300], flush=True)
                continue
            for s, r in zip(now["steps"], now["passes"]["plain"]):
                if s["id"] is not None and r["code"] == 0:
                    ran.setdefault(s["id"], n)
            for p in now["passes"].values():
                for r in p:
                    for k, t in [*r["files"].items()]:
                        if len(t) > 2000000:
                            r["files"][k] = "sha256 " + hashlib.sha256(t.encode()).hexdigest()
                    r["out"] = r["out"] if len(r["out"]) <= 2000000 else "sha256 " + hashlib.sha256(r["out"].encode()).hexdigest()
            with gzip.open(work / "runs" / f"{n:04d}.gz", "wt") as f:
                json.dump(dict(bare=before.get("bare", False), page=page, line=line, done=f"{before['done']} {stage}".strip()) | now, f)
            print(n, f"{time.time() - start:.0f} s", len(now["passes"]), "passes", " ".join(str(r["code"]) for r in now["passes"]["plain"]), flush=True)

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(jobs)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()


def main():
    if sys.argv[1:2] == ["--child"]:
        return names_again.child()
    words, option = sys.argv[1:], {"--jobs": "4", "--limit": "60", "--only": ""}
    if words == ["--help"]:
        return print(__doc__)
    for k in option:
        if k in words[:-1]:
            i = words.index(k)
            option[k], words = words[i + 1], words[:i] + words[i + 2:]
    if words == ["list"]:
        for n, k in enumerate(blocks()[1]):
            print(n, *k)
    elif words[:1] == ["inputs"] and len(words) == 3:
        give(*words[1:])
    elif words[:1] == ["lay"] and len(words) == 4:
        lay(*words[1:])
    elif words[:1] == ["run"] and len(words) == 5 and words[1] in ("plain", "screen", "fresh", "all"):
        rerun.HERE = HERE
        rerun.subprocess.Popen = Bare
        names_again.WORK = str(Path(words[2]).resolve()) + "/"
        threading.Thread(target=names_again.guard, kwargs=dict(limit=900), daemon=True).start()
        only = {int(x) for x in Path(option["--only"]).read_text().split()} if option["--only"] else None
        run(*(Path(w).resolve() for w in words[2:]), int(option["--jobs"]), float(option["--limit"]), words[1], only)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
