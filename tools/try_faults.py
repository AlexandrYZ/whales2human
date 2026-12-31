#!/usr/bin/env python3
"""Which known faults of S19A move a number of your program? Put this in front of the command that runs it.

    python3 tools/try_faults.py experiments/mine/score.py S19A.csv out.json
    python3 tools/try_faults.py --only coda-two-dates,coda-second-tag experiments/mine/score.py S19A.csv out.json

It runs your program on the published table, then once for each known fault with that fault put right, and prints what moved. Neither your
program nor the table changes: when the program opens the table it is handed a repaired copy, and its check of the hash passes. The last run is on
the published table again, so the files that your program writes end as they should.

Run only a program that you would run anyway. What this tool cannot see is in tools/try-faults.md. Python 3.11 or later, standard library only."""
import argparse
import builtins
import collections
import csv
import difflib
import hashlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve()
ROOT = HERE.parents[1]
SHA = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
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
    """In the process of the program: whoever opens the table to read it gets the copy. The rest is what tools/rerun.py does for a corrected input."""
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


# ---- what puts a fault right. Each function takes the rows, "#" is the line in the published table, and changes them or returns the rows that stay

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
    """line 52: a click inside the gap of 205 ms, after 93. Line 129: one more click after 172 ms (T-2698)"""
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
    return lambda rows: [r for r in rows if r["#"] not in lines]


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
    at = {r["#"]: r for r in rows}
    for line, click in shared():
        r, last = at[line], int(at[line]["nClicks"])
        for k, change in ((click - 1, .004), (click, -.004)):
            if 1 <= k < last:
                r[f"ICI{k}"] = repr(float(r[f"ICI{k}"]) + change)
        if click == 1:
            r["TsTo"] = f"{float(r['TsTo']) + .004:.7f}"
        if click in (1, last):
            r["Duration"] = repr(float(r["Duration"]) + (.004 if click == last else -.004))


def shared():
    with open(ROOT / "tools/shared-clicks.csv", encoding="utf-8", newline="") as f:
        return [(int(r["other_line"]), int(r["other_click"])) for r in csv.DictReader(f) if r["table"] == "S19A"]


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
        self.rows = [{**r, "#": n} for n, r in enumerate(reader, 2)]
        self.fields, self.links = reader.fieldnames, module("experiments/s19a-rows/links.py")

    def write(self, changes, folder):
        """A copy of the table with these changes, with its links from coda to coda worked out again. Lists of lines follow the rows.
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


# ---- the runs and what moved

def run(command, folder, limit, swap=None, hashes=None):
    """One run of the program: how it ended, what it printed, the files that it opened and the text of those that it wrote"""
    folder = Path(folder)
    for name, content in (("log", ""), ("hashes.json", json.dumps(hashes or {})), ("swap.json", json.dumps(swap or {}))):
        (folder / name).write_text(content, encoding="utf-8")
    isolated, stamp, start = ["-I"] if sys.flags.isolated else [], (folder / "swap.json").stat().st_mtime_ns, time.monotonic()
    try:
        r = subprocess.run([sys.executable, *isolated, "-B", str(HERE), "--child", *(str(folder / n) for n in ("log", "hashes.json", "swap.json")), *command],
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, errors="replace", timeout=limit)
        code, out, err = r.returncode, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        code, out, err = "time", "", ""
    noted = set((folder / "log").read_text(encoding="utf-8", errors="replace").splitlines())
    files = {}
    for p in (Path(n) for n in sorted(noted) if n.startswith(os.sep) and not n.startswith("/dev/")):
        if folder not in p.parents and p.is_file() and p.stat().st_mtime_ns > stamp and p.stat().st_size < 5e6 and p.suffix != ".pyc":
            data = p.read_bytes()
            try:
                files[str(p)] = data.decode("utf-8")
            except UnicodeDecodeError:
                files[str(p)] = f"a picture or packed file, SHA-256 {hashlib.sha256(data).hexdigest()}"
    return dict(code=code, out=out, err=err, opened=noted, files=files, seconds=time.monotonic() - start)


def moved(rerun, plain, new, again):
    """Pairs of lines that differ, without those that differ between two runs on the published table"""
    pairs, (a, b, c) = [], (rerun.texts(r) for r in (plain, new, again))
    for name in sorted({*a, *b}):
        x, y, z = (rerun.lines(t.get(name, "")) for t in (a, b, c))
        if len(x) == len(y):
            pairs += [(p, q) for n, (p, q) in enumerate(zip(x, y)) if p != q and (len(z) != len(x) or z[n] == p)]
            continue
        chance = set(x) ^ set(z)
        for kind, i, j, k, m in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
            if kind != "equal":
                p, q = ([l for l in side if l not in chance] for side in (x[i:j], y[k:m]))
                pairs += [(p[n] if n < len(p) else "", q[n] if n < len(q) else "") for n in range(max(len(p), len(q)))]
    return pairs


def weight(rerun, pairs):
    """How much moved: a word of a verdict, a p across .05, .025 or .01, a sign, and the largest change of a number with the pair of lines that shows it"""
    words, largest, shown = set(), 0, pairs[0] if pairs else None
    for p, q in pairs:
        if [w.lower() for w in rerun.WORD.findall(p)] != [w.lower() for w in rerun.WORD.findall(q)]:
            words.add("word")
        if any((float(u) <= t) != (float(v) <= t) for u, v in zip(rerun.P.findall(p), rerun.P.findall(q)) for t in (.05, .025, .01)):
            words.add("p")
        numbers = [[float(n) for n in rerun.NUMBER.findall(line)] for line in (p, q)]
        for u, v in zip(*numbers) if len(numbers[0]) == len(numbers[1]) else ():
            if u * v < 0 and max(abs(u), abs(v)) > 1e-4:
                words.add("sign")
            if u != v and (change := abs(u - v) / max(abs(u), abs(v))) > largest:
                largest, shown = change, (p, q)
    return [w for w in ("word", "p", "sign") if w in words], largest, shown


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--only", metavar="FAULTS", help="only these faults, with a comma between them")
    p.add_argument("--limit", type=float, default=600, metavar="SECONDS", help="for one run, 600 if not given")
    p.add_argument("--json", type=Path, metavar="FILE", help="write the result to a file as well")
    p.add_argument("program")
    p.add_argument("arguments", nargs=argparse.REMAINDER)
    a = p.parse_args()
    command, rerun = [a.program, *a.arguments], module("tools/rerun.py")
    listed = {r["id"]: r for r in module("tools/known_faults.py").load() if "S19A" in r["sources"].split()}
    with tempfile.TemporaryDirectory() as folder:
        folder = os.path.realpath(folder)
        plain = run(command, folder, a.limit)
        if plain["code"]:
            sys.exit(f"On the published table the program ends with {plain['code']}, so there is nothing to compare.\n{plain['err'][-1500:]}")
        copies = sorted({os.path.realpath(n) for n in plain["opened"] if os.path.isfile(n) and hashlib.sha256(Path(n).read_bytes()).hexdigest() == SHA})
        if not copies:
            sys.exit("The program did not open the published table of S19A where this tool can see it, so nothing was tried. See tools/try-faults.md.")
        table = Table(copies)
        right, called, doubt = faults(table.rows)
        only = set(a.only.split(",")) if a.only else {*right, *called, *doubt}
        if wrong := only - {*right, *called, *doubt}:
            sys.exit(f"cannot be tried: {', '.join(sorted(wrong))}. These can: {', '.join([*right, *called, *doubt])}")
        results, unused = {}, []

        def attempt(name, *changes):
            results[name] = run(command, folder, a.limit, *table.write(changes, folder))
            return results[name]
        try:
            who = attempt("who called", callers)
            if who["code"] == 0 and not moved(rerun, plain, who, plain):
                unused = [f for f in (*called, "coda-loudness-label") if f in only]
            fixes = {f: c for f, c in {**right, **called}.items() if f in only and f not in unused}
            if len(fixes) > 1:
                attempt("all at once", *fixes.values())
            for f, c in {**fixes, **doubt}.items():
                if f in only and f not in unused:
                    attempt(f, c)
        finally:
            again = run(command, folder, a.limit)
    report(a, rerun, plain, again, results, unused, listed, doubt, right | called)


def report(a, rerun, plain, again, results, unused, listed, doubt, fixes):
    out = {}
    for name, r in results.items():
        if r["code"] != 0:
            out[name] = dict(result="slow" if r["code"] == "time" else "stops", note=(r["err"].strip().splitlines() or [""])[-1][:200])
        elif not (pairs := moved(rerun, plain, r, again)):
            out[name] = dict(result="same")
        else:
            kind, size, shown = weight(rerun, pairs)
            out[name] = dict(result="moves", kind=kind, size=size, lines=len(pairs), was=shown[0].strip(), now=shown[1].strip())
    out.pop("who called")
    whole = out.pop("all at once", None)
    say = lambda r: r["note"] if r["result"] in ("stops", "slow") else f"{r['was'][:150]}\n      -> {r['now'][:150]}"
    size = lambda r: r["result"] if r["result"] != "moves" else " ".join([f"{r['size']:.1%}" if r["size"] >= .001 else "< 0.1%", *r["kind"]])
    print(f"{a.program}: {len(results) + 2} runs, about {plain['seconds']:.1f} s each")
    if whole:
        print("\nEverything put right at once: " + ("nothing moves" if whole["result"] == "same" else f"{size(whole)}\n      {say(whole)}"))
    for title, group in (("Put right, one at a time", fixes), ("In doubt, changed only to see whether your program uses it", doubt)):
        hits = sorted((f for f in out if f in group and out[f]["result"] != "same"), key=lambda f: (-len(out[f].get("kind", "stops")), -out[f].get("size", 1)))
        if hits:
            print(f"\n{title}")
        for f in hits:
            print(f"  {f}: {size(out[f])}\n      {say(out[f])}\n      Do: {listed[f]['do']}")
    print()
    for title, group in (("Nothing moves", [f for f in out if out[f]["result"] == "same"]), ("Your program does not use who called", unused),
                         ("Cannot be tried, please read them (tools/known_faults.py S19A)", [f for f in listed if f not in fixes and f not in doubt])):
        if group:
            print(f"{title}: {', '.join(group)}")
    if a.json:
        a.json.write_text(json.dumps(dict(program=a.program, arguments=a.arguments, seconds=plain["seconds"], whole=whole, faults=out, unused=unused), indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--child"]:
        child(*sys.argv[2:])
    else:
        main()
