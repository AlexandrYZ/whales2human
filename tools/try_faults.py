#!/usr/bin/env python3
"""Which known faults of S19A change what your program says? Put this in front of the command that runs it.

    python3 tools/try_faults.py experiments/mine/score.py S19A.csv out.json
    python3 tools/try_faults.py --only coda-two-dates,coda-second-tag experiments/mine/score.py S19A.csv out.json
    python3 tools/try_faults.py --list               what it can try, and what you have to read yourself

It runs your program twice on the published table and once more for each fault, with that fault put right, and prints what changed. Neither your
program nor the table is touched: when the program opens the table it is handed a repaired copy. Run only what you would run anyway.

What it cannot see and how it was tested: tools/try-faults.md. Python 3.11 or later on Linux or macOS, standard library only."""
import argparse
import builtins
import collections
import csv
import datetime
import difflib
import hashlib
import importlib.util
import io
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[1]
SHA, SIZE = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856", 2258170      # the published table
KINDS = ("md5", "sha1", "sha256", "sha512")
LISTS = {                                                          # lists in this repository that name lines of the table
    "tools/coda-pairs.csv": ("line", "other_line", "click_twice"),
    "tools/shared-clicks.csv": ("line", "other_line"),
    "experiments/s19a-rows/rows.csv": ("line",),
}


def module(path):
    spec = importlib.util.spec_from_file_location(Path(path).stem, ROOT / path)
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


def child(log, hashes, swap, program, *arguments):
    """Runs in the process of the program: whoever opens the table to read it gets the copy. The rest is what tools/rerun.py does for a repaired input"""
    import multiprocessing
    start = multiprocessing.set_start_method
    multiprocessing.set_start_method = lambda method, force=False: start(method, force=True)
    copies, plain, low = json.loads(Path(swap).read_text(encoding="utf-8")), io.open, os.open

    def copy(path):
        return copies.get(os.path.realpath(os.fsdecode(path)), path) if isinstance(path, (str, bytes, os.PathLike)) else path

    def opened(file, mode="r", *a, **k):
        return plain(file if set(mode) & set("wax+") else copy(file), mode, *a, **k)
    if copies:
        builtins.open = io.open = opened
        os.open = lambda path, *a, **k: low(copy(path), *a, **k)
    module("tools/rerun.py").child(log, hashes, program, *arguments)


# ---- what puts a fault right: a function that changes the rows, or returns those that stay.
#      "#" is the line of a row in the published table, "from" is the line that it was cut from

def two_dates(rows):
    for r in rows:
        r["Date"] = r["Date"].replace("מרץ", "03").replace("מאי", "05")


def hour_early(rows):
    hour = module("experiments/hour-early/hour.py")
    for r in rows:
        if r["Tag"] in hour.LATE:
            r["TagOnTime"] = hour.later(r["TagOnTime"])


def numbers_restart(rows):
    """a number of its own for each other whale of each conversation"""
    for r in rows:
        if r["Whale"] != "1":
            r["Whale"] = f"{int(r['Bout'])}{int(r['Whale']):02d}"


def lost_clicks(rows):
    """line 52: a click inside the gap of 205 ms, after 93 ms. Line 129: one more click after 172 ms (T-2698)"""
    for r in rows:
        if r["#"] not in (52, 129):
            continue
        gaps = [float(r[f"ICI{k}"]) for k in range(1, int(r["nClicks"]))]
        if r["#"] == 52:
            wide = max(range(len(gaps)), key=gaps.__getitem__)
            gaps[wide:wide + 1] = [.093, gaps[wide] - .093]
        else:
            gaps.append(.172)
            r["Duration"] = str(float(r["Duration"]) + .172)
        r["nClicks"] = str(len(gaps) + 1)
        r.update({f"ICI{k}": repr(g) for k, g in enumerate(gaps, 1)})


def mended(original, joined):
    """the rows with a click entered twice, or those that hold more than one coda, as experiments/s19a-rows/mend.py repairs them"""
    mend = module("experiments/s19a-rows/mend.py")
    with open(ROOT / "experiments/s19a-rows/rows.csv", encoding="utf-8", newline="") as f:
        cuts = {int(r["line"]): [int(n) for n in r["clicks"].split()] for r in csv.DictReader(f) if " " in r["clicks"]}
    touched = ["nClicks", "Duration", "guy_coda_type", "TsTo", "codaNUM2018", *(f"{name}{k}" for name in ("ICI", "IPI") for k in range(1, 41))]
    new = {line: [{k: str(part[k]) for k in touched} for part in parts]
           for line, parts in mend.mend(original, cuts, "both" if joined else "clicks").items() if not joined or line in cuts}
    return lambda rows: [{**r, **part, "#": r["#"] if k == 0 else None} for r in rows for k, part in enumerate(new.get(r["#"], [{}]))]


def without(lines):
    return lambda rows: [r for r in rows if r["from"] not in lines]


# ---- what only asks whether a program uses a field that is in doubt

def next_one(rows, group, names):
    """each row takes these fields from the next row of its group"""
    groups = collections.defaultdict(list)
    for r in rows:
        if (g := group(r)) is not None:
            groups[g].append(r)
    for g in groups.values():
        old = [{n: r[n] for n in names} for r in g]
        for r, new in zip(g, old[1:] + old[:1]):
            r.update(new)


def callers(rows):
    next_one(rows, lambda r: r["Tag"] if r["Focal"] else None, ("Whale", "Focal", "IDN"))


def wearer(rows):
    """the wearer and whale 2 change places. The voices stay apart as they were"""
    own = {r["Tag"]: r["IDN"] for r in rows if r["Whale"] == "1"}
    for r in rows:
        if r["Focal"] and r["Whale"] in ("1", "2"):
            r["Focal"], r["Whale"], r["IDN"] = ("0.0", "2", "0") if r["Whale"] == "1" else ("1.0", "1", own.get(r["Tag"], "0"))


def pulses(rows):
    next_one(rows, lambda r: None if r["Whale"] == "1" else (r["Tag"], r["nClicks"]), [f"IPI{k}" for k in range(1, 41)])


def skipped_seconds(rows):
    for r in rows:
        if r["Tag"] == "sw091a" and float(r["TsTo"]) > 6432:
            r["TsTo"] = f"{float(r['TsTo']) + 11.23:.7f}"


def shared_clicks(rows):
    """the mark that two codas share comes 4 ms later in the second of them"""
    with open(ROOT / "tools/shared-clicks.csv", encoding="utf-8", newline="") as f:
        shared = [(int(r["other_line"]), int(r["other_click"])) for r in csv.DictReader(f) if r["table"] == "S19A"]
    at = {r["#"]: r for r in rows}
    for line, click in shared:
        r, last = at[line], int(at[line]["nClicks"])
        for k, change in ((click - 1, .004), (click, -.004)):
            if 1 <= k < last:
                r[f"ICI{k}"] = repr(float(r[f"ICI{k}"]) + change)
        if click == 1:
            r["TsTo"] = f"{float(r['TsTo']) + .004:.7f}"
        if click in (1, last):
            r["Duration"] = repr(float(r["Duration"]) + (.004 if click == last else -.004))


def faults(rows):
    """Three groups of {fault: what it does to the rows}: put right, put right if the program uses who called, and fields in doubt"""
    pairs, at = module("tools/coda_pairs.py"), {r["#"]: r for r in rows}
    links = [(r["line"], r["other_line"]) for r in pairs.listed("S19A")]
    both = {n for two in links if all(at[n]["Whale"] == "1" for n in two) for n in two}
    return (
        {"s19a-click-twice": mended(rows, False), "s19a-joined-codas": mended(rows, True), "dialogue-lost-clicks": lost_clicks, "coda-two-dates": two_dates,
         "coda-second-tag": without(pairs.second("S19A")), "s19a-hour-early": hour_early},
        {"coda-numbers-restart": numbers_restart, "coda-two-wearers": without(both), "s19a-133b-focal": lambda rows: [r for r in rows if r["Focal"]],
         "coda-after-tag-off": lambda rows: [r for r in rows if r["Tag"] != "sw106a" or float(r["TsTo"]) <= 30625]},
        {"coda-loudness-label": wearer, "coda-ipi-of-others": pulses, "coda-shared-click": shared_clicks, "s06-skipped-seconds": skipped_seconds},
    )


class Table:
    def __init__(self, paths):
        self.paths, self.data = paths, Path(paths[0]).read_bytes()
        self.text = self.data.decode("utf-8").splitlines()
        reader = csv.DictReader(io.StringIO(self.data.decode("utf-8"), newline=""))
        self.rows = [{**r, "#": n, "from": n} for n, r in enumerate(reader, 2)]
        self.fields, self.links = reader.fieldnames, module("experiments/s19a-rows/links.py")

    def write(self, changes, folder):
        """A copy of the table with these changes and with its links from coda to coda worked out again. Lists of lines follow the rows.
        Returns {opened path: copy} and {hash of the copy: published hash}"""
        rows = [dict(r) for r in self.rows]
        for change in changes:
            rows = change(rows) or rows
        order = {tag: n for n, tag in enumerate(dict.fromkeys(r["Tag"] for r in self.rows))}
        rows.sort(key=lambda r: (order[r["Tag"]], float(r["TsTo"])))
        old, text = {r["#"]: r for r in self.rows}, self.text[:1]
        for r, new in zip(rows, self.links.links(rows)):
            r.update({k: str(v) for k, v in new.items() if not self.links.same(r[k], v)})
            line = io.StringIO()
            csv.DictWriter(line, self.fields, lineterminator="", extrasaction="ignore").writerow(r)
            text.append(self.text[r["#"] - 1] if r == old.get(r["#"]) else line.getvalue())
        copy = Path(folder) / Path(self.paths[0]).name
        copy.write_bytes(("\n".join(text) + "\n").encode("utf-8"))
        swap = dict.fromkeys(self.paths, str(copy))
        place = {r["#"]: n for n, r in enumerate(rows, 2) if r["#"]}
        if place != {n: n for n in old}:
            swap |= {os.path.realpath(ROOT / name): self.follow(name, columns, place, folder) for name, columns in LISTS.items()}
        return swap, {hashlib.new(k, copy.read_bytes()).hexdigest(): hashlib.new(k, self.data).hexdigest() for k in KINDS}

    def follow(self, name, columns, place, folder):
        """A copy of a list with the new line numbers, without the rows that are gone"""
        with open(ROOT / name, encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            listed = []
            for r in reader:
                named = {c: int(r[c]) for c in columns if r[c]} if r.get("table", "S19A") == "S19A" else {}
                if all(n in place for n in named.values()):
                    listed.append(r | {c: place[n] for c, n in named.items()})
        to = Path(folder) / Path(name).name
        with open(to, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, reader.fieldnames, lineterminator="\n")
            w.writeheader()
            w.writerows(listed)
        return str(to)


# ---- the runs

def run(command, folder, limit, swap=None, hashes=None):
    """One run of the program: how it ended, what it printed, the files that it opened and the text of those that it wrote"""
    folder = Path(folder)
    for name, content in (("log", ""), ("hashes.json", json.dumps(hashes or {})), ("swap.json", json.dumps(swap or {}))):
        (folder / name).write_text(content, encoding="utf-8")
    stamp, start, isolated = (folder / "swap.json").stat().st_mtime_ns, time.monotonic(), ["-I"] if sys.flags.isolated else []
    with subprocess.Popen([sys.executable, *isolated, "-B", str(HERE), "--child", *(str(folder / n) for n in ("log", "hashes.json", "swap.json")), *command],
                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, errors="replace", start_new_session=True) as p:
        try:
            out, err = p.communicate(timeout=limit)
        except BaseException as stopped:                           # the program may have started others
            os.killpg(p.pid, signal.SIGKILL)
            p.communicate()
            if not isinstance(stopped, subprocess.TimeoutExpired):
                raise
            out, err = "", f"no end after {limit:g} s"
    opened, files = set((folder / "log").read_text(encoding="utf-8", errors="replace").splitlines()), {}
    for path in (Path(n) for n in sorted(opened) if n.startswith(os.sep) and not n.startswith("/dev/")):
        if folder not in path.parents and path.suffix != ".pyc" and path.is_file() and path.stat().st_mtime_ns > stamp:
            data = path.read_bytes()
            try:
                files[str(path)] = data.decode("utf-8") if len(data) < 5e6 else f"SHA-256 {hashlib.sha256(data).hexdigest()}"
            except UnicodeDecodeError:
                files[str(path)] = f"SHA-256 {hashlib.sha256(data).hexdigest()}"
    return dict(code=p.returncode, out=out, err=err, opened=opened, files=files, seconds=time.monotonic() - start)


def last(r):
    return (r["err"].strip().splitlines() or ["it says nothing"])[-1][:200]


def differ(rerun, plain, new, again):
    """Pairs of lines that differ, and how many lines are left out because they differ between two runs on the published table as well"""
    pairs, chance, (a, b, c) = [], 0, (rerun.texts(r) for r in (plain, new, again))
    for name in sorted({*a, *b}):
        x, y, z = (rerun.lines(t.get(name, "")) for t in (a, b, c))
        if len(x) == len(y) == len(z):
            chance += sum(p != r for p, r in zip(x, z))
            pairs += [(p, q) for p, q, r in zip(x, y, z) if p != q and p == r]
            continue
        noise = {*x} ^ {*z}
        chance += len({*x} - {*z})
        for kind, i, j, k, m in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if kind != "equal":
                p, q = ([line for line in side if line not in noise] for side in (x[i:j], y[k:m]))
                pairs += [(p[n] if n < len(p) else "", q[n] if n < len(q) else "") for n in range(max(len(p), len(q)))]
    return pairs, chance


def weigh(rerun, pairs):
    """What kinds of change there are, the largest change of one number as a share of the larger of the two, and the pair of lines that shows most"""
    every, largest, best = set(), 0, (-1, 0, pairs[0])
    for p, q in pairs:
        kinds, size, numbers = set(), 0, [[float(n) for n in rerun.NUMBER.findall(line)] for line in (p, q)]
        if [w.lower() for w in rerun.WORD.findall(p)] != [w.lower() for w in rerun.WORD.findall(q)]:
            kinds.add("word")
        if any((float(u) <= t) != (float(v) <= t) for u, v in zip(rerun.P.findall(p), rerun.P.findall(q)) for t in (.05, .025, .01)):
            kinds.add("p")
        if len(numbers[0]) == len(numbers[1]):
            size = max((abs(u - v) / max(abs(u), abs(v)) for u, v in zip(*numbers) if u != v), default=0)
            if any(u * v < 0 and max(abs(u), abs(v)) > 1e-4 for u, v in zip(*numbers)):
                kinds.add("sign")
        every, largest, best = every | kinds, max(largest, size), max(best, (len(kinds), size, (p, q)), key=lambda b: b[:2])
    return [k for k in ("word", "p", "sign") if k in every], largest, best[2]


def judge(rerun, plain, r, again):
    if r["code"] != 0:
        return dict(result="stops", note=last(r))
    pairs, _ = differ(rerun, plain, r, again)
    if not pairs:
        return dict(result="same")
    kinds, size, (was, now) = weigh(rerun, pairs)
    return dict(result="changes", kinds=kinds, size=size, lines=len(pairs), was=was.strip(), now=now.strip())


# ---- the report

def said(r):
    if r["result"] == "same":
        return "nothing changes"
    if r["result"] == "stops":
        return f"cannot tell, the program stops: {r['note']}"
    names = dict(word="a word such as held or true", p="a p across .05, .025 or .01", sign="a sign")
    return "changes " + ", ".join([*(names[k] for k in r["kinds"]), f"numbers by up to {r['size']:.1%}" if r["size"] >= .0005 else "numbers in the last digits"])


def cut(p, q, most=150):
    """The two lines from shortly before the place where they part"""
    apart = next((n for n, (a, b) in enumerate(zip(p, q)) if a != b), 0)
    start = max(0, apart - 50) if max(len(p), len(q)) > most else 0
    return [("… " if start else "") + line[start:start + most] + (" …" if len(line) > start + most else "") for line in (p, q)]


def report(program, runs, seconds, whole, found, unused, known, doubt, notes):
    order = sorted(found, key=lambda f: (found[f]["result"] == "stops", -len(found[f].get("kinds", ())), -found[f].get("size", 0)))
    print(f"{program}: {runs} runs of about {seconds:.1f} s")
    for note in notes:
        print(f"NOTE: {note}")
    if whole:
        print(f"\nAll repairs together: {said(whole)}")
        if whole["result"] == "changes":
            print("    {}\n -> {}".format(*cut(whole["was"], whole["now"])))
    for title, group in (("One at a time", [f for f in order if f not in doubt]), ("In doubt, changed only to see whether your program uses it", [f for f in order if f in doubt])):
        if group := [f for f in group if found[f]["result"] != "same"]:
            print(f"\n{title}")
        for f in group:
            print(f"  {f}: {said(found[f])}")
            if f not in doubt and found[f]["result"] == "changes":
                print("      {}\n   -> {}".format(*cut(found[f]["was"], found[f]["now"])))
            print(f"      Do: {known[f]['do']}")
    today = datetime.date.today()
    if quiet := [f"# fault {f}: put right, it changes nothing here (try_faults.py, {today})" for f in order if found[f]["result"] == "same"] + \
                [f"# fault {f}: the program does not use who called (try_faults.py, {today})" for f in unused]:
        print("\nSettled. If you use tools/answer_faults.py, these lines answer it:")
        print("\n".join(quiet))
    if rest := [f for f in known if f not in found and f not in unused]:
        print(f"\nNot tried, please read them with tools/known_faults.py S19A: {', '.join(rest)}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--only", metavar="FAULTS", help="only these faults, with commas between them")
    p.add_argument("--limit", type=float, default=600, metavar="SECONDS", help="stop a run after this time, 600 if not given")
    p.add_argument("--json", type=Path, metavar="FILE", help="write the result to a file as well")
    p.add_argument("--list", action="store_true", help="what it can try, and what you have to read yourself")
    p.add_argument("program", nargs="?")
    p.add_argument("arguments", nargs=argparse.REMAINDER)
    a = p.parse_args()
    known = {r["id"]: r for r in module("tools/known_faults.py").load() if "S19A" in r["sources"].split()}
    if a.list:
        table = {f: None for f in known}
        print("\n".join(f"{f}: {known[f]['fault']}" for f in table))
        return
    if not a.program:
        p.error("name the program that you want to try, with its arguments")
    command, rerun = [a.program, *a.arguments], module("tools/rerun.py")
    with tempfile.TemporaryDirectory() as folder:
        folder = os.path.realpath(folder)
        plain = run(command, folder, a.limit)
        if plain["code"] != 0:
            sys.exit(f"On the published table the program stops, so there is nothing to compare: {last(plain)}")
        copies = sorted({os.path.realpath(n) for n in plain["opened"] if os.path.isfile(n) and os.path.getsize(n) == SIZE
                         and hashlib.sha256(Path(n).read_bytes()).hexdigest() == SHA})
        if not copies:
            sys.exit("The program did not open the published table of S19A where this tool can see it, so nothing was tried. See tools/try-faults.md.")
        again = run(command, folder, a.limit)
        if again["code"] != 0:
            sys.exit(f"The program ran once and stops when it runs again: {last(again)}\nRemove what it wrote, or let it write over it.")
        if not any(os.path.realpath(n) in copies for n in again["opened"]):
            sys.exit("The program did not open the table a second time. Does it keep a copy of its own? Remove that and switch it off, then try again.")
        table = Table(copies)
        right, called, doubt = faults(table.rows)
        every = {**right, **called, **doubt}
        only = a.only.split(",") if a.only else list(every)
        if wrong := [f for f in only if f not in every]:
            sys.exit(f"cannot be tried: {', '.join(wrong)}. These can: {', '.join(every)}")
        notes = []
        if chance := differ(rerun, plain, again, again)[1]:
            notes.append(f"{chance} lines differ between two runs on the published table and are left out. With a fixed seed they would count.")
        if "[another program]" in plain["opened"]:
            notes.append("your program starts another program. What that one reads stays as published.")
        found, unused, whole, runs = {}, [], None, 2

        def attempt(*changes):
            nonlocal runs
            runs += 1
            return judge(rerun, plain, run(command, folder, a.limit, *table.write(changes, folder)), again)
        try:
            if any(f in called or f == "coda-loudness-label" for f in only) and attempt(callers)["result"] == "same":
                unused = [f for f in only if f in called or f == "coda-loudness-label"]
            fixes = [f for f in only if f not in doubt and f not in unused]
            if len(fixes) > 1:
                whole = attempt(*(every[f] for f in every if f in fixes))
            for f in only:
                if f not in unused:
                    found[f] = attempt(every[f])
        finally:
            if plain["files"]:                                     # what the program writes is left as the published table gives it
                run(command, folder, a.limit)
                runs += 1
    report(a.program, runs, plain["seconds"], whole, found, unused, known, doubt, notes)
    if a.json:
        a.json.write_text(json.dumps(dict(program=a.program, arguments=a.arguments, runs=runs, seconds=plain["seconds"], notes=notes, together=whole, faults=found,
                                          unused=unused), indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--child"]:
        child(*sys.argv[2:])
    else:
        main()
