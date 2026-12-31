#!/usr/bin/env python3
"""Which known faults of S19A change what your program says? Put this in front of the command that runs it.

    python3 tools/try_faults.py experiments/mine/score.py S19A.csv out.json
    python3 tools/try_faults.py --only coda-two-dates,coda-second-tag experiments/mine/score.py S19A.csv out.json
    python3 tools/try_faults.py --list               what it can try, and what you have to read yourself

It runs your program twice on the published table, then once or twice for each fault with that fault put right, up to 22 times in all, and prints
what changed. Neither your program nor the table is touched: when the program opens the table it is handed a repaired copy. Run only what you would
run anyway.

What it cannot see and how it was tested: tools/try-faults.md. Python 3.11 or later on macOS or Linux, standard library only."""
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
import re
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
RIGHT = ("s19a-click-twice", "s19a-joined-codas", "dialogue-lost-clicks", "coda-two-dates", "coda-second-tag", "s19a-hour-early")
CALLED = ("coda-numbers-restart", "coda-two-wearers", "coda-after-tag-off")                                  # only if the program uses who called
DOUBT = ("s19a-133b-focal", "coda-loudness-label", "coda-ipi-of-others", "coda-shared-click", "s06-skipped-seconds")    # nobody knows the right value
OTHERWISE = {                                                      # a second way, for a program that deals with the fault itself and does it like this
    "s19a-joined-codas": "if the rows are left out",
    "coda-second-tag": "if of the two rows the one from the tag with fewer rows is left out",
    "s19a-133b-focal": "if the tag is left out",
}
EITHER = ("coda-second-tag", "s19a-133b-focal")                    # both ways are right, so the fault is settled if one of them changes nothing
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


def faster(clock):
    """This clock at ten times its speed"""
    start = clock()
    return lambda: start + (clock() - start) * 10


def child(log, hashes, swap, program, *arguments):
    """Runs in the process of the program: whoever opens the table to read it gets the copy, and what the program creates is noted. The rest is what
    tools/rerun.py does for a repaired input"""
    import multiprocessing
    fork = multiprocessing.get_context("fork")                     # a worker that starts afresh would open the published table
    multiprocessing.set_start_method("fork")
    multiprocessing.set_start_method, multiprocessing.get_context = lambda *a, **k: None, lambda method=None: fork
    given, plain, low = json.loads(Path(swap).read_text(encoding="utf-8")), io.open, os.open
    copies = given["copies"]
    for name in ("time", "perf_counter", "monotonic", "process_time", "thread_time") if given["fast"] else ():
        for clock in (name, name + "_ns"):
            setattr(time, clock, faster(getattr(time, clock)))

    def copy(path):
        return copies.get(os.path.realpath(os.fsdecode(path)), path) if isinstance(path, (str, bytes, os.PathLike)) else path

    def opened(file, mode="r", *a, **k):
        return plain(file if set(mode) & set("wax+") else copy(file), mode, *a, **k)
    if copies:
        builtins.open = io.open = opened
        os.open = lambda path, *a, **k: low(copy(path), *a, **k)
    log_to, made_to = (low(Path(log).with_name(n), os.O_WRONLY | os.O_APPEND) for n in ("log", "made"))

    def hook(event, args):
        path = args[1] if event == "os.rename" else args[0] if event == "os.mkdir" or event == "open" and args[2] & os.O_CREAT else None
        if isinstance(path, (str, bytes, os.PathLike)):
            name = os.path.abspath(os.fsencode(path)) + b"\n"
            if event == "os.rename":
                os.write(log_to, name)                             # a file that gets its name at the end is a result as well
            if not os.path.lexists(path):
                os.write(made_to, name)
    sys.addaudithook(hook)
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

def fewer(rows, links):
    """of two rows of one coda the one from the tag with fewer rows"""
    size, tag = collections.Counter(r["Tag"] for r in rows), {r["#"]: r["Tag"] for r in rows}
    return {min(two, key=lambda n: (size[tag[n]], -n)) for two in links}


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
    """the callers of a tag move by one row, and every fifth coda of the wearer goes to whale 2. So their order changes and their number too"""
    next_one(rows, lambda r: r["Tag"] if r["Focal"] else None, ("Whale", "Focal", "IDN"))
    for r in [r for r in rows if r["Whale"] == "1"][::5]:
        r.update(Whale="2", Focal="0.0", IDN="0")


def wearer(rows):
    """the wearer and whale 2 change places. The voices stay apart as they were"""
    own = {r["Tag"]: r["IDN"] for r in rows if r["Whale"] == "1"}
    for r in rows:
        if r["Focal"] and r["Whale"] in ("1", "2"):
            r["Focal"], r["Whale"], r["IDN"] = ("0.0", "2", "0") if r["Whale"] == "1" else ("1.0", "1", own.get(r["Tag"], "0"))


def a_wearer(rows):
    """the tag whose field is empty: whale 2 becomes the wearer. The voices stay apart as they were"""
    name = next((r["IDN"] for r in rows if r["Whale"] == "1"), "0")
    for r in rows:
        if not r["Focal"]:
            r.update(dict(Focal="1.0", Whale="1", IDN=name) if r["Whale"] == "2" else dict(Focal="0.0"))


def pulses(rows):
    """the pulse intervals of other whales move by one row and are a tenth longer"""
    names = [f"IPI{k}" for k in range(1, 41)]
    next_one(rows, lambda r: None if r["Whale"] == "1" else (r["Tag"], r["nClicks"]), names)
    for r in rows:
        r.update({n: repr(float(r[n]) * 1.1) for n in names if r["Whale"] != "1" and r[n] not in ("", "0", "0.0")})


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


def changes(rows):
    """{fault: what it does to the rows, and the second way where there is one}"""
    pairs, at = module("tools/coda_pairs.py"), {r["#"]: r for r in rows}
    links = [(r["line"], r["other_line"]) for r in pairs.listed("S19A")]
    both = {n for two in links if all(at[n]["Whale"] == "1" for n in two) for n in two}
    joined = mended(rows, True)
    return {
        "s19a-click-twice": [mended(rows, False)],
        "s19a-joined-codas": [joined, without({r["from"] for r in joined(rows) if not r["#"]})],
        "dialogue-lost-clicks": [lost_clicks],
        "coda-two-dates": [two_dates],
        "coda-second-tag": [without(pairs.second("S19A")), without(fewer(rows, links))],
        "s19a-hour-early": [hour_early],
        "coda-numbers-restart": [numbers_restart],
        "coda-two-wearers": [without(both)],
        "coda-after-tag-off": [lambda rows: [r for r in rows if r["Tag"] != "sw106a" or float(r["TsTo"]) <= 30625]],
        "s19a-133b-focal": [a_wearer, lambda rows: [r for r in rows if r["Focal"]]],
        "coda-loudness-label": [wearer],
        "coda-ipi-of-others": [pulses],
        "coda-shared-click": [shared_clicks],
        "s06-skipped-seconds": [skipped_seconds],
    }


class Table:
    def __init__(self, paths):
        self.paths, self.data = paths, Path(paths[0]).read_bytes()
        self.text = self.data.decode("utf-8").splitlines()
        reader = csv.DictReader(io.StringIO(self.data.decode("utf-8"), newline=""))
        self.rows = [{**r, "#": n, "from": n} for n, r in enumerate(reader, 2)]
        self.fields, self.links = reader.fieldnames, module("experiments/s19a-rows/links.py")

    def write(self, changes, folder):
        """A copy of the table with these changes and with its links from coda to coda worked out again. Lists of lines follow the rows.
        Returns {opened path: copy} and {hash of a copy: published hash}"""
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
        return swap, {hashlib.new(k, Path(new).read_bytes()).hexdigest(): hashlib.new(k, Path(old).read_bytes()).hexdigest() for old, new in swap.items() for k in KINDS}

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

class Runs:
    """Runs the program again and again. If it refuses to write over its own files, those that it created are removed before the next run"""
    def __init__(self, command, folder, limit):
        self.command, self.folder, self.limit, self.n, self.made, self.clear = command, Path(folder), limit, 0, set(), False

    def __call__(self, swap=None, hashes=None, fast=False):
        """How the run ended, what the program printed, the files that it opened and the text of those that it wrote. With a fast clock a running time
        that the program prints is another one, also if the run takes as long as the one before"""
        for path in sorted(self.made, key=len, reverse=True) if self.clear else ():
            if os.path.isdir(path) and not os.path.islink(path):
                if not os.listdir(path):
                    os.rmdir(path)
            elif os.path.lexists(path):
                os.unlink(path)
        for name, text in (("log", ""), ("made", ""), ("hashes.json", json.dumps(hashes or {})), ("swap.json", json.dumps(dict(copies=swap or {}, fast=fast)))):
            (self.folder / name).write_text(text, encoding="utf-8")
        stamp, start, isolated = (self.folder / "swap.json").stat().st_mtime_ns, time.monotonic(), ["-I"] if sys.flags.isolated else []
        call = [sys.executable, *isolated, "-B", str(HERE), "--child", *(str(self.folder / n) for n in ("log", "hashes.json", "swap.json")), *self.command]
        with subprocess.Popen(call, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8", errors="replace",
                              env={"PYTHONHASHSEED": "0"} | os.environ, start_new_session=True) as p:     # a set then has the same order in every run
            try:
                out, err = p.communicate(timeout=self.limit)
            except BaseException as stopped:                       # the program may have started others
                os.killpg(p.pid, signal.SIGKILL)
                p.communicate()
                if not isinstance(stopped, subprocess.TimeoutExpired):
                    raise
                out, err = "", f"no end after {self.limit:g} s"
        self.n += 1
        self.made |= {*(self.folder / "made").read_text(encoding="utf-8", errors="surrogateescape").splitlines()}
        opened, files = {*(self.folder / "log").read_text(encoding="utf-8", errors="surrogateescape").splitlines()}, {}
        for path in (Path(n) for n in sorted(opened) if n.startswith(os.sep) and not n.startswith("/dev/")):
            if self.folder not in path.parents and path.suffix != ".pyc" and path.is_file() and path.stat().st_mtime_ns > stamp:
                files[str(path)] = content(path.read_bytes())
        return dict(code=p.returncode, out=out, err=err, opened=opened, files=files, seconds=time.monotonic() - start)


def beside(opened, copies, rows):
    """{SOURCE/FILE: its columns, or None if it is no csv} for the other published tables that the program opened and that have faults on the list"""
    pins, sources = {}, {s for r in rows for s in r["sources"].split()}
    for name in ("experiments/inputs.sha256", "tools/sources.sha256"):
        pins.update(line.split("  ", 1) for line in (ROOT / name).read_text(encoding="utf-8").splitlines() if "  " in line)
    ours, found = (ROOT, *(Path(p).resolve() for p in (sys.prefix, sys.base_prefix))), {}
    for path in {Path(os.path.realpath(n)) for n in opened if n.startswith(os.sep) and os.path.isfile(n)}:
        if str(path) not in copies and not any(o in path.parents for o in ours) and 0 < path.stat().st_size < 1e8:
            data = path.read_bytes()
            name = pins.get(hashlib.sha256(data).hexdigest(), "")
            if name.split("/")[0] in sources:
                found[name] = {*next(csv.reader([data.split(b"\n", 1)[0].decode("utf-8-sig").strip()]))} if name.endswith(".csv") else None
    return dict(sorted(found.items()))


def shares(row, name, columns, ours):
    """Can this other table have the fault of the row? Not if it has none of the columns that the row names, nor if it is the record of another tag"""
    named, tag = {*row["field"].split()}, re.search(r"(sw|pm)\d\d_\d{3}[a-z]", name)
    return (name.split("/")[0] in row["sources"].split() and not (columns and named & {*ours} and not named & columns)
            and not (tag and row["recordings"] != "all" and tag[0] not in row["recordings"].split()))


def short(names):
    """S01/DominicaCodas.csv, S06 (20 files)"""
    sources = collections.defaultdict(list)
    for name in names:
        sources[name.split("/")[0]].append(name)
    return ", ".join(f"{s} ({len(n)} files)" if len(n) > 2 else ", ".join(n) for s, n in sources.items())


def content(data):
    """The text of a file, or for a picture or a very long file a word that changes with it"""
    try:
        if len(data) < 5e6:
            return data.decode("utf-8")
    except UnicodeDecodeError:
        pass
    return "file " + hashlib.sha256(data).hexdigest().translate(str.maketrans("0123456789", "ghijklmnop"))


def flat(text):
    """A JSON text as one line for each value with the way to it in front, any other text as it is"""
    try:
        found = json.loads(text) if text.lstrip()[:1] in ("{", "[") else None
    except ValueError:
        found = None
    if not isinstance(found, (dict, list)):
        return text
    lines, open_still = [], [("", found)]
    while open_still:
        way, x = open_still.pop()
        if isinstance(x, dict) and x:
            open_still += [(f"{way}.{k}" if way else str(k), v) for k, v in reversed(x.items())]
        elif isinstance(x, list) and any(isinstance(v, (dict, list)) for v in x):
            open_still += [(f"{way}[{n}]", v) for n, v in reversed([*enumerate(x)])]
        else:
            lines.append(f"{way}: {json.dumps(x, ensure_ascii=False)}")
    return "\n".join(lines)


def last(r):
    return (r["err"].strip().splitlines() or ["it says nothing"])[-1][:200]


def differ(rerun, plain, new, again):
    """Pairs of lines that differ, and how many lines are left out because they differ between two runs on the published table as well"""
    pairs, chance, (a, b, c) = [], 0, (rerun.texts(r) for r in (plain, new, again))
    for name in sorted({*a, *b}):
        x, y, z = (rerun.lines(flat(t.get(name, ""))) for t in (a, b, c))
        if len(x) == len(y) == len(z):
            chance += sum(p != r for p, r in zip(x, z))
            pairs += [(p, q) for p, q, r in zip(x, y, z) if p != q and p == r]
            continue
        noise = {*x} ^ {*z}
        chance += len({*x} - {*z})
        for kind, i, j, k, m in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if kind != "equal":
                pairs += aligned(rerun, *([line for line in side if line not in noise] for side in (x[i:j], y[k:m])))
    return pairs, chance


def shape(rerun, line):
    """What a line says without its numbers and without the word of a verdict"""
    return " ".join(rerun.NUMBER.sub("#", rerun.WORD.sub("?", re.sub(r"(?i)\bnot\s", "", line.replace("_", " ")))).split())


def aligned(rerun, p, q):
    """Two pieces of text as pairs of lines: first those that say the same but for a number or a verdict, the others in their order"""
    pairs, shapes = [], ([shape(rerun, line) for line in side] for side in (p, q))
    for _, i, j, k, m in difflib.SequenceMatcher(None, *shapes, autojunk=False).get_opcodes():
        pairs += [(p[i + n] if i + n < j else "", q[k + n] if k + n < m else "") for n in range(max(j - i, m - k))]
    return pairs


def words(rerun, line):
    """The words of a verdict in a line, with every "not", or "not held" would be the same as "held" here"""
    line = line.replace("_", " ")
    return [w.lower() for w in rerun.WORD.findall(line)] + ["not"] * len(re.findall(r"(?i)\bnot\b", line))


def chances(rerun, line):
    """The p values in a line, also with longer names such as test.p_value: 0.03 or p_shift=0.2"""
    return rerun.P.findall(line) or re.findall(r"(?i)(?<![a-z0-9])p(?:[_-]?val(?:ue)?)?(?:_[a-z0-9_]+)?\s?[=:<≤]\s?(0?\.\d+|[01](?:\.0+)?(?![\d.])|[\d.]+e-\d+)", line)


def weigh(rerun, pairs):
    """What kinds of change there are, the largest change of a number that keeps its sign, as a share of the larger of the two, and the pairs of lines
    with the most telling first. Numbers are compared only between lines that say the same without them. The last value tells whether these are all, and
    every number that changes is a whole one"""
    every, order, whole = set(), [], True
    for p, q in pairs:
        kinds, size, numbers = set(), 0, [[float(n) for n in rerun.NUMBER.findall(line)] for line in (p, q)]
        if words(rerun, p) != words(rerun, q):
            kinds.add("word")
        if any((float(u) <= t) != (float(v) <= t) for u, v in zip(chances(rerun, p), chances(rerun, q)) for t in (.05, .025, .01)):
            kinds.add("p")
        if shape(rerun, p) == shape(rerun, q):
            size = max((abs(u - v) / max(abs(u), abs(v)) for u, v in zip(*numbers) if u != v and u * v >= 0), default=0)
            if any(u * v < 0 and max(abs(u), abs(v)) > 1e-4 for u, v in zip(*numbers)):
                kinds.add("sign")
            whole &= all(n.lstrip("+-").isdigit() for two in zip(*(rerun.NUMBER.findall(line) for line in (p, q))) if two[0] != two[1] for n in two)
        else:
            whole = False
        every |= kinds
        order.append((*(k in kinds for k in WHAT), size, (p, q)))
    order.sort(key=lambda o: o[:-1], reverse=True)
    return [k for k in WHAT if k in every], max(o[-2] for o in order), [o[-1] for o in order], whole


WHAT = dict(word="a word such as held or true", p="a p across .05, .025 or .01", sign="a sign")


def judge(rerun, plain, r, again):
    if r["code"] != 0:
        return dict(result="stops", note=last(r))
    pairs = [*dict.fromkeys(differ(rerun, plain, r, again)[0])]    # a line that is printed and also written to a file counts once
    if not pairs:
        return dict(result="same")
    kinds, size, order, whole = weigh(rerun, pairs)
    return dict(result="changes", kinds=kinds, size=size, whole=whole, lines=len(pairs), most=[[p.strip(), q.strip()] for p, q in order[:3]])


# ---- the report

def said(r):
    if r["result"] == "same":
        return "nothing changes"
    if r["result"] == "stops":
        return f"cannot tell, the program stops: {r['note']}"
    kind = "only whole numbers" if r["whole"] and not r["kinds"] else "numbers"
    numbers = [f"{kind} by up to {r['size']:.1%}" if r["size"] >= .0005 else f"{kind} in the last digits"] if r["size"] else []
    return f"changes {', '.join([WHAT[k] for k in r['kinds']] + numbers) or 'the text'}, in {r['lines']} line{'s' * (r['lines'] > 1)}"


def cut(p, q, most=150):
    """The two lines from shortly before the place where they part"""
    apart = next((n for n, (a, b) in enumerate(zip(p, q)) if a != b), 0)
    start = max(0, apart - 50) if max(len(p), len(q)) > most else 0
    return [("… " if start else "") + line[start:start + most] + (" …" if len(line) > start + most else "") for line in (p, q)]


def strength(r):
    """For the order of the report: the most telling change first, what stopped the program last"""
    return r["result"] == "changes", *(k in r.get("kinds", ()) for k in WHAT), not r.get("whole"), r.get("size", 0)


def report(program, run, seconds, whole, found, unused, elsewhere, known, notes):
    order = sorted(found, key=lambda f: strength(found[f]), reverse=True)
    print(f"{program}: {run} runs of about {seconds:.1f} s")
    for note in notes:
        print(f"NOTE: {note}")
    if whole:
        print(f"\nAll repairs together{', without those that stop the program' if whole['without'] else ''}: {said(whole)}")
        if whole["result"] == "changes":
            for pair in whole["most"]:
                print("    {}\n -> {}".format(*cut(*pair)))
    for title, doubt in (("One at a time", False), ("In doubt, changed only to see whether your program uses it", True)):
        if group := [f for f in order if (f in DOUBT) == doubt and found[f]["result"] != "same"]:
            print(f"\n{title}")
        for f in group:
            print(f"  {f}: {said(found[f])}")
            if not doubt and found[f]["result"] == "changes":
                print("      {}\n   -> {}".format(*cut(*found[f]["most"][0])))
            if "otherwise" in found[f]:
                print(f"      {OTHERWISE[f][0].upper()}{OTHERWISE[f][1:]}: {said(found[f]['otherwise'])}")
            print(f"      Do: {known[f]['do']}")
    quiet = {f: found[f]["why"] for f in order if found[f]["result"] == "same"} | dict.fromkeys(unused, "the program does not use who called")
    if still := [f for f in quiet if f in elsewhere]:
        print("\nNothing changes, but another table that your program opens has the same fault, and that table stayed as published")
        for f in still:
            print(f"  {f}: {short(elsewhere[f])}\n      Do: {known[f]['do']}")
    if settled := [f"# fault {f}: {why} (try_faults.py, {datetime.date.today()})" for f, why in quiet.items() if f not in elsewhere]:
        print("\nSettled. tools/answer_faults.py takes these lines as answers:")
        print("\n".join(settled))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--only", metavar="FAULTS", help="only these faults, with commas between them")
    p.add_argument("--limit", type=float, default=600, metavar="SECONDS", help="stop a run after this time, 600 if not given")
    p.add_argument("--json", type=Path, metavar="FILE", help="write the result to a file as well")
    p.add_argument("--list", action="store_true", help="what it can try, and what you have to read yourself")
    p.add_argument("program", nargs="?", help="your program, and after it whatever it needs")
    p.add_argument("arguments", nargs=argparse.REMAINDER)
    a = p.parse_args()
    if sys.version_info < (3, 11):
        sys.exit("Python 3.11 or later, please. In older versions pathlib would open the published table and not the copy.")
    listed = module("tools/known_faults.py").load()
    known = {r["id"]: r for r in listed if "S19A" in r["sources"].split()}
    able = [*RIGHT, *CALLED, *DOUBT]
    if a.list:
        for title, group in (("It puts these right", RIGHT), ("These too, if your program uses who called", CALLED), ("In doubt: it changes them to see whether your program uses them", DOUBT),
                             ("It cannot try these, please read them", [f for f in known if f not in able])):
            print("\n  ".join([title, *(f"{f}: {known[f]['fault']}" for f in group)]) + "\n")
        return
    if not a.program:
        p.error("name the program that you want to try, with its arguments")
    only = a.only.split(",") if a.only else able
    if wrong := [f for f in only if f not in able]:
        p.error(f"cannot be tried: {', '.join(wrong)}. These can: {', '.join(able)}")
    rerun = module("tools/rerun.py")
    with tempfile.TemporaryDirectory() as folder:
        folder = os.path.realpath(folder)
        run = Runs([a.program, *a.arguments], folder, a.limit)
        plain = run()
        if plain["code"] != 0:
            sys.exit(f"On the published table the program stops, so there is nothing to compare: {last(plain)}")
        copies = sorted({os.path.realpath(n) for n in plain["opened"] if os.path.isfile(n) and os.path.getsize(n) == SIZE
                         and hashlib.sha256(Path(n).read_bytes()).hexdigest() == SHA})
        if plain["seconds"] > 5:
            print(f"One run takes {plain['seconds']:.0f} s. There will be up to {len(only) + len(OTHERWISE.keys() & {*only}) + 5}.", file=sys.stderr, flush=True)
        if not copies:
            sys.exit("The program did not open the published table of S19A where this tool can see it, so nothing was tried. See tools/try-faults.md.")
        again = run(fast=True)
        if again["code"] != 0 and run.made:                        # it may refuse to write over what it wrote
            run.clear = True
            again = run(fast=True)
        if again["code"] != 0:
            sys.exit(f"The program ran once and stops when it runs again: {last(again)}")
        if not any(os.path.realpath(n) in copies for n in again["opened"]):
            sys.exit("The program did not open the table a second time. Does it keep a copy of its own? Remove that and switch it off, then try again.")
        table = Table(copies)
        change, notes = changes(table.rows), []
        if chance := differ(rerun, plain, again, again)[1]:
            notes.append(f"Lines that differ between two runs on the published table are left out, here {chance}: running times, or numbers drawn without a fixed seed.")
        if "[another program]" in plain["opened"]:
            notes.append("your program starts another program. What that one reads stays as published.")
        others = beside(plain["opened"], copies, listed)
        if others:
            sources = " ".join(sorted({n.split("/")[0] for n in others}))
            notes.append(f"your program also opens {short(others)}. What it takes from there stays as published. See tools/known_faults.py {sources}")
        found, ways, unused, whole, called = {}, {}, [], None, (*CALLED, "s19a-133b-focal", "coda-loudness-label")

        def attempt(*repairs, why=None):
            """why: the answer that goes into the report if nothing changes"""
            r = judge(rerun, plain, run(*table.write(repairs, folder)), again)
            return r | dict(why=why) if why and r["result"] == "same" else r
        try:
            if any(f in called for f in only) and attempt(callers)["result"] == "same":
                unused = [f for f in only if f in called]
            tried = [f for f in only if f not in unused]
            for f in tried:
                ways[f], *second = change[f]
                found[f] = attempt(ways[f], why="with other values there nothing changes" if f in DOUBT else "put right, it changes nothing here")
                if second and found[f]["result"] != "same":
                    other = attempt(*second, why=f"{OTHERWISE[f]}, nothing changes")
                    if f in EITHER and (other["result"] == "stops", strength(other)) < (found[f]["result"] == "stops", strength(found[f])):
                        ways[f] = second[0]                        # with the others together goes the way that changes less
                    found[f] = other if f in EITHER and other["result"] == "same" else found[f] | dict(otherwise=other)
            fixes = [f for f in able if f in tried and f not in DOUBT and found[f]["result"] != "stops"]       # one that stops the program would hide the others
            if len(fixes) > 1:
                whole = attempt(*(ways[f] for f in fixes)) | dict(without=[f for f in tried if f not in DOUBT and f not in fixes])
        finally:
            if plain["files"]:                                     # what the program writes is left as the published table gives it
                run()
    elsewhere = {f: names for f in (*found, *unused) if (names := [n for n, columns in others.items() if shares(known[f], n, columns, table.fields)])}
    report(a.program, run.n, plain["seconds"], whole, found, unused, elsewhere, known, notes)
    if not a.only:
        print(f"\nIt cannot try these, please read them with tools/known_faults.py S19A: {', '.join(f for f in known if f not in able)}")
    if a.json:
        a.json.write_text(json.dumps(dict(program=a.program, arguments=a.arguments, runs=run.n, seconds=plain["seconds"], notes=notes, together=whole, faults=found,
                                          unused=unused, elsewhere=elsewhere), indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--child"]:
        child(*sys.argv[2:])
    else:
        main()
