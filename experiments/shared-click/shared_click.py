"""Which published results depend on whose click it is, when one click of S19A stands in the rows of two whales?

  python3 shared_click.py make INPUTS OUT [seed]       OUT/whole, three repairs (first, second, drop) and two controls (clicks, rows)
  python3 shared_click.py find OUT WORK all [part] [min]   run published commands on whole and, if they print what is published, on the others
  python3 shared_click.py table WORK                   sort the runs into WORK/results.csv, one row for each program in scope

Start it in the root of a checkout. INPUTS is the folder that ../tag-off/late_codas.py (#4389) describes: S19A is needed, the other files are
linked if they are there. The runner, its sandbox and its CAUTION are those of that program: `find` starts programs of this repository by many
authors. The sandbox closes the network and lets them write only to a folder made for this run. IT DOES NOT STOP THEM FROM READING. Run it only
in an isolated environment without credentials and private files. macOS, Python 3.12, numpy, scipy, pandas, openpyxl, scikit-learn, matplotlib.
What each repair does, and what counts as changed, is in plan.md, which was written before any comparison.
"""
import csv
import hashlib
import io
import json
import os
import queue
import random
import re
import shutil
import sys
import tempfile
import threading
import time
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "tag-off"), str(HERE.parents[1] / "tools")]
import late_codas as lc  # noqa: E402
from shared_clicks import GAPS, marks, read, shared  # noqa: E402
audit = lc.audit

lc.LIMIT = float(os.environ.get("SHARED_LIMIT", 120))              # s for one run of one command
SEED = 2524
REPAIRS, CONTROLS = ("first", "second", "drop"), ("clicks", "rows")
S19A, S01, DOM = lc.S19A, lc.S01, "S01/DominicaCodas.csv"


# ---- the tables

def without(head, row, gone):
    """The row without the clicks in `gone` (from 0). Start, duration, count, gaps and pulse intervals follow, the coda types stay."""
    at, row, t = {k: n for n, k in enumerate(head)}, list(row), marks(head, row)
    keep = [k for k in range(len(t)) if k not in gone]
    new = [t[k] for k in keep]
    for k, name in enumerate(x for x in GAPS if x in at):
        same = k + 1 < len(keep) and keep[k + 1] == keep[k] + 1
        value = float(row[at[f"ICI{keep[k] + 1}"]]) if same else new[k + 1] - new[k] if k + 1 < len(new) else 0
        row[at[name]] = value
    row[at["nClicks"]] = str(int(float(row[at["nClicks"]])) - len(gone))
    if "TsTo" in at:
        row[at["TsTo"]] = repr(round(new[0], 4))
    row[at["Duration"]] = repr(round(new[-1] - new[0], 7))
    pulses = [f"IPI{k}" for k in range(1, 41) if f"IPI{k}" in at]
    left = [row[at[p]] for k, p in enumerate(pulses) if k not in gone]
    for p, x in zip(pulses, left + ["0.0"] * len(gone)):
        row[at[p]] = x
    for name in (x for x in GAPS if x in at):
        v = row[at[name]]
        row[at[name]] = v if isinstance(v, str) else repr(round(v, 7)) if v else "0.0" if pulses else "0"       # each table's own zero
    return row


def history(head, old, new, cut, gone):
    """The columns that point to other codas. Each keeps the partner that the authors gave it, with the new times: CI and CB are its start less
    the end of this coda, and a pair that no longer overlaps moves to the column of those that do not. Row numbers skip the dropped rows."""
    at = {k: n for n, k in enumerate(head)}
    if "CI" not in at:
        return
    kept = [n for n in range(len(old)) if n not in gone]
    place = {n: k for k, n in enumerate(kept)}
    t = [float(r[at["TsTo"]]) for r in old]
    end = [float(r[at["TsTo"]]) + float(r[at["Duration"]]) for r in old]
    start2 = {n: float(new[n][at["TsTo"]]) for n in kept}
    pairs = [k for k in at if k.endswith("overlap_pair")]
    for n in kept:
        r = new[n]
        for name in ("CI", "CB"):
            if old[n][at[name]]:
                s = end[n] + float(old[n][at[name]])
                partner = next((k for k in range(n + 1, min(n + 400, len(old))) if old[k][at["Tag"]] == old[n][at["Tag"]] and abs(t[k] - s) < 2e-4 and
                                (old[k][at["Whale"]] == old[n][at["Whale"]]) == (name == "CI")), None)
                if partner in gone:
                    r[at[name]] = ""
                elif partner is not None and (n in cut or partner in cut):
                    r[at[name]] = repr(start2[partner] - float(r[at["TsTo"]]) - float(r[at["Duration"]]))
        for name in pairs:
            if old[n][at[name]]:
                k = int(float(old[n][at[name]]))
                if not gone and not {n, k} & cut:
                    continue
                r[at[name]] = ""
                if k in gone:
                    r[at["pair_category"]] = ""
                    continue
                back = "reverse_" if name.startswith("reverse_") else ""
                over = start2[k] < float(r[at["TsTo"]]) + float(r[at["Duration"]])
                to = back + ("overlap_pair" if over else "non_overlap_pair")
                r[at[to]], r[at["pair_category"]] = f"{place[k]}.0", to
        if gone:
            for name in ("past_codas", "codas_history"):
                r[at[name]] = str([place[k] for k in json.loads(old[n][at[name]]) if k in place])


def write(lines, rows, new, gone):
    out = [lines[0]]
    for n, line in enumerate(lines[1:]):
        if n in gone:
            continue
        if new[n] != rows[n]:
            b = io.StringIO()
            csv.writer(b, lineterminator="\r\n" if line.endswith("\r\n") else "\n").writerow(new[n])
            line = b.getvalue()
        out.append(line)
    return "".join(out).encode("utf-8", "surrogateescape")


def sides(found):
    """{row: clicks to take out} if the click stays with the coda that starts first, the same if it stays with the second, all rows touched"""
    first, second = defaultdict(set), defaultdict(set)
    for m, j, n, k, _ in found:
        first[n].add(k)
        second[m].add(j)
    return first, second, {x for f in found for x in (f[0], f[2])}


def changes(head, rows, seed=SEED):
    """{version: (clicks to take out of each row, rows to drop)}"""
    found, pairs = shared(head, rows)
    at = {k: n for n, k in enumerate(head)}
    first, second, touched = sides(found)
    rng = random.Random(seed)
    over = sorted({x for p in pairs for x in p} - touched)
    clicks, taken = defaultdict(set), set()
    for m, n in sorted({(f[0], f[2]) for f in found}):             # a control for each pair: the same places in a coda that shares none
        row, gone = rng.choice([(m, second[m]), (n, first[n])])
        size = len(marks(head, rows[row]))
        fits = [x for x in over if x not in taken and rows[x][at["Tag"]] == rows[row][at["Tag"]] and len(marks(head, rows[x])) == size] or \
               [x for x in range(len(rows)) if x not in taken | touched and rows[x][at["Tag"]] == rows[row][at["Tag"]] and len(marks(head, rows[x])) == size] or \
               [x for x in range(len(rows)) if x not in taken | touched and len(marks(head, rows[x])) == size] or \
               [x for x in range(len(rows)) if x not in taken | touched and len(marks(head, rows[x])) > max(gone) + 2]
        x = rng.choice(fits)
        taken.add(x)
        clicks[x] = set(gone)
    lost = set()
    for tag, number in sorted(Counter(rows[x][at["Tag"]] for x in touched).items()):
        near = [x for x in over if rows[x][at["Tag"]] == tag]
        rest = [x for x in range(len(rows)) if rows[x][at["Tag"]] == tag and x not in touched and x not in set(near)]
        rng.shuffle(near), rng.shuffle(rest)
        lost |= set((near + rest)[:number])
    return dict(whole=({}, set()), first=(first, set()), second=(second, set()), drop=({}, touched), clicks=(clicks, set()), rows=({}, lost)), found, pairs


def twins(head, rows, other, others):
    """{row of S19A: row of the other table} for the same coda, if all its gaps agree"""
    at, to = ({k: n for n, k in enumerate(h)} for h in (head, other))
    gaps = [k for k in GAPS if k in to]
    if "codaNUM2018" in to:
        place = {r[to["codaNUM2018"]].split(".")[0]: n for n, r in enumerate(others)}
        found = {n: place.get(r[at["codaNUM2018"]].split(".")[0]) for n, r in enumerate(rows)}
    else:
        place = defaultdict(list)
        for n, r in enumerate(others):
            place[r[to["REC"]][:6], *(round(float(r[to[k]]), 5) for k in gaps[:4])].append(n)
        found = {}
        for n, r in enumerate(rows):
            near = place.get((r[at["Tag"]], *(round(float(r[at[k]]), 5) for k in gaps[:4])), [])
            found[n] = min(near, key=lambda k: abs(float(others[k][to["TsTo"]]) - float(r[at["TsTo"]])), default=None)
    alike = lambda r, s: all(abs(float(r[at[k]] or 0) - float(s[to[k]] or 0)) < 2e-5 for k in gaps) and float(r[at["nClicks"]]) == float(s[to["nClicks"]])
    return {n: k for n, k in found.items() if k is not None and alike(rows[n], others[k]) and int(float(rows[n][at["nClicks"]])) <= len(gaps) + 1}


def make(inputs, out, seed=SEED, kinds=""):
    """With kinds="controls" only the two controls, for more draws of them"""
    inputs, out = Path(inputs).resolve(), Path(out).resolve()
    found = {f.name: f for f in sorted(inputs.rglob("*")) if f.is_file()}
    if out.exists() and any(out.iterdir()):
        sys.exit(f"{out} is not empty: name a new folder")
    raw = {name: found[Path(name).name].read_bytes() for name in (S19A, S01, DOM) if Path(name).name in found}
    head, rows, lines = read(raw[S19A])
    versions, clicks, pairs = changes(head, rows, int(seed))
    print(len({(f[0], f[2]) for f in clicks}), "pairs share a click, beside", len(pairs), "pairs that overlap,", len(clicks), "clicks,",
          len({x for f in clicks for x in (f[0], f[2])}), "of", len(rows), "rows")
    others = {name: read(raw[name]) for name in raw if name != S19A}
    same = {name: twins(head, rows, t[0], t[1]) for name, t in others.items()}
    own = {name: dict(zip(("first", "second", "drop"), sides(shared(t[0], t[1])[0]))) for name, t in others.items() if "TsTo" in t[0]}
    for kind, (gone, lost) in versions.items():
        if kinds == "controls" and kind not in CONTROLS:
            continue
        sums = {}
        for name in raw:
            if kind == "whole":
                new = raw[name]
            elif name == S19A:
                changed = [without(head, r, gone[n]) if n in gone else list(r) for n, r in enumerate(rows)]
                history(head, rows, changed, set(gone), lost)
                new, count = write(lines, rows, changed, lost), sum(a != b for a, b in zip(changed, rows))
                print(kind, name, sum(map(len, gone.values())), "clicks taken out of", len(gone), "rows,", len(lost), "rows dropped,", count, "rows differ")
            else:
                h, r2, l2 = others[name]
                here = {same[name][n]: g for n, g in gone.items() if n in same[name]}
                away = {same[name][n] for n in lost if n in same[name]}
                if name in own and kind in REPAIRS:                # S01 has a clock, so its own pairs count
                    here, away = ({}, own[name][kind]) if kind == "drop" else (own[name][kind], set())
                now = [without(h, r, here[n]) if n in here else r for n, r in enumerate(r2)]
                new = write(l2, r2, now, away)
                print(kind, name, len(here), "rows changed,", len(away), "rows dropped")
            for to in (name, *lc.NAMES[name]):
                (out / kind / to).parent.mkdir(parents=True, exist_ok=True)
                (out / kind / to).write_bytes(new)
            for h in ("sha256", "sha1", "md5"):
                sums[hashlib.new(h, new).hexdigest()] = hashlib.new(h, raw[name]).hexdigest()
        taken = {Path(x).name for name in raw for x in (name, *lc.NAMES[name])}
        for f in found.values():
            if f.name not in taken:
                for to in (out / kind / f.relative_to(inputs), out / kind / f.name, *([out / kind / "S06" / f.name] if "prh" in f.name else [])):
                    to.parent.mkdir(parents=True, exist_ok=True)
                    if not to.exists():
                        to.symlink_to(f)
        if kind != "whole":
            (out / kind / "sums.json").write_text(json.dumps(sums))


# ---- which programs

READS = re.compile(r"17b37605|retag|S19A|dswp-2014")
CLICKS = re.compile(r"ICI|Duration")
VOICES = re.compile(r"overlap|(?:other|another|second|different|two|both)[ _-](?:voice|whale|caller)|\brepl(?:y|ies)\b|\banswer|\bturns?\b|chorus|duet|\bpartner|"
                    r"interrupt|simultaneous|\bjoin(?:s|ed|ing)?[ _-](?:in|coda|call|the)", re.I)
GUARDS = re.compile(r"shared?[ _-](?:a[ _-])?(?:click|mark)|same[ _-](?:click|mark)\b|coda-shared-click|marks?[ _-]in[ _-]both", re.I)
LISTS = re.compile(r"coda[_-]pairs|source[_-]row|row[_-]?(?:number|index|id)|enumerate\(\s*(?:csv|rows)", re.I)   # may name rows by number


def scope():
    """{program: (its own text or an import speaks of shared clicks, may name rows by number)} for all that read S19A and its clicks and speak
    of more than one voice in their own text"""
    text = {f: Path(f).read_text(errors="replace") for f in audit.tracked("*.py") if not f.startswith(("experiments/tag-off/", "experiments/shared-click/"))}
    named, uses = defaultdict(list), defaultdict(set)
    for f in text:
        named[Path(f).stem].append(f)
    for f, s in text.items():
        for m in re.finditer(r"^[ \t]*(?:from[ \t]+([\w.]+)[ \t]+import|import[ \t]+([\w., ]+))", s, re.M):
            for n in re.split(r"[, ]+", m[1] or m[2]):
                same = named.get(n.split(".")[-1], [])
                uses[f].update(g for g in same if len(same) == 1 or Path(g).parent == Path(f).parent)
    has = {f: [bool(x.search(s)) for x in (READS, CLICKS, GUARDS, LISTS)] for f, s in text.items()}
    out, count = {}, Counter()
    for f in text:
        whole, new = {f}, {f}
        while new := {g for x in new for g in uses[x]} - whole:
            whole |= new
        reads, clicks, guards, lists = (any(has[x][k] for x in whole) for k in range(4))
        voices = bool(VOICES.search(text[f]))
        count["read S19A"] += reads
        count["and its clicks"] += reads and clicks
        count["and speak of more than one voice"] += reads and clicks and voices
        if reads and clicks and voices:
            out[f] = guards, lists
    print("programs on main:", len(text), dict(count), "of these with a word on shared clicks:", sum(v[0] for v in out.values()))
    return out


def commands(work, wanted):
    """[(program, page, line, steps, number of the step)], the first published command of each program, kept in WORK/commands.json"""
    f = work / "commands.json"
    if not f.exists():
        todo, taken = [], set()
        for page, line, steps in audit.blocks(set(wanted), set(audit.tracked("*.py")))[0]:
            for k, s in enumerate(steps):
                if s["program"] in wanted and s["program"] not in taken and not {"--self-test", "--test", "--selftest"} & set(s["given"]):
                    taken.add(s["program"])
                    todo.append((s["program"], page, line, steps, k))
        f.write_text(json.dumps(todo))
    return json.loads(f.read_text())


# ---- running them

def chain(steps, k, names):
    """The step and those before it whose files it reads (from late_codas.py)"""
    need = [k]
    for i in range(k - 1, -1, -1):
        made = [(audit.tail(steps[j]) - set(names)) & audit.tail(steps[i]) for j in need]
        if any(made) or steps[need[-1]]["stdin"] == "|" and i == need[-1] - 1:
            need.append(i)
    return [steps[i] for i in reversed(need)]


def moved(runs, name):
    return any(runs["whole"][x] != runs[name][x] for x in ("out", "files", "code"))


def find(out, work, which="all", part="", minutes="60"):
    """`whole`: only the published table. `all`: each program on the published table and, if it prints what is published, on the changed ones"""
    out, work, end = Path(out).resolve(), Path(work).resolve(), time.time() + 60 * float(minutes)
    (work / "runs").mkdir(parents=True, exist_ok=True)
    if not (work / "scope.json").exists():
        (work / "scope.json").write_text(json.dumps(scope()))
    todo = commands(work, json.loads((work / "scope.json").read_text()))
    result = pages(work, {job[0]: job[1] for job in todo})
    kinds = ("whole", *REPAIRS, *CONTROLS)
    names = {k: {} for k in kinds}
    for k, found in names.items():
        for f in sorted((out / k).rglob("*")):
            found.setdefault(f.name, f)
    at = lambda job: work / "runs" / f"{hashlib.sha1(job[0].encode()).hexdigest()[:12]}.json"
    before = {r["program"]: r["answer"] for r in csv.DictReader(open(HERE.parent / "tag-off/late-codas.csv"))}

    def rank(job):
        """Those that ran on the published table already, the fastest first, then those that ran in T-4389, the untried, the slow, those without input"""
        x = before.get(job[0], "")[:3]
        return json.loads(at(job).read_text())["sec"]["whole"] if at(job).exists() else 1e9, {"": 1, "too": 2, "inp": 3}.get(x, 0), next((n for n, d in enumerate(lc.PLACES) if result[job[0]].startswith(d)), 3)

    def done(job):
        if not at(job).exists():
            return False
        runs = json.loads(at(job).read_text())["runs"]
        return which == "whole" or "rows" in runs or bool(first_stage(job[0], result[job[0]], runs["whole"])[0])
    todo = sorted((job for job in todo if part in job[0] and not done(job)), key=rank)
    jobs, lock = queue.Queue(), threading.Lock()
    for job in todo:
        jobs.put(job)
    print(jobs.qsize(), "programs to run", flush=True)

    def one(w, program, page, line, steps, k):
        old = json.loads(at((program,)).read_text()) if at((program,)).exists() else dict(program=program, page=page, line=line, runs={}, sec={})
        runs, sec, to = old["runs"], old["sec"], w / "box/OUT"
        for name in (*kinds, "again"):
            if name in runs or name == "again" and not any(moved(runs, x) for x in kinds[1:]):
                continue
            if name == "first" and (which == "whole" or first_stage(program, result[program], runs["whole"])[0]):
                break
            if to.resolve() != to:
                raise RuntimeError(f"a program put a link in the place of {to}")
            shutil.rmtree(to, ignore_errors=True)                  # w is new, so this can only be the output of the version before
            to.mkdir()
            root, printed, start = out / ("whole" if name == "again" else name), "", time.time()
            for s in chain(steps, k, names["whole"]):
                try:
                    runs[name], printed = lc.once(s, root, names[root.name], to, w, printed)
                except (OSError, RuntimeError) as e:
                    runs[name] = dict(code="stdin", out="", err=repr(e), files={}, args="")
            sec[name] = round(time.time() - start, 1)
        at((program,)).write_text(json.dumps(old))

    def worker(i):
        w = Path(tempfile.mkdtemp(prefix=f"w{i}-", dir=work))      # never a folder that was there before
        (w / "box/home").mkdir(parents=True)
        while time.time() < end and shutil.disk_usage(work).free > 5e9:
            try:
                with lock:
                    job = jobs.get_nowait()
            except queue.Empty:
                return
            try:
                one(w, *job)
            except Exception as e:                                 # one odd program must not stop the others
                print(job[0], repr(e), flush=True)

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(int(os.environ.get("AUDIT_WORKERS", 3)))]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(jobs.qsize(), "left")



# ---- the main number

NUMBER = re.compile(r"(?<![\w.])[-+\u2212]?(?:\d{1,3}(?:,\d{3})+(?!\d)|\d+)?(?:\.\d+)?(?![\w])%?")
NOISE = re.compile(r"\]\([^)]*\)|`[^`]*`|https?://\S+|\b[TW]-?\d+\b|#\d+|\bS\d+\w*|\bsw\d+\w*|@[\w-]+|\b\d{4}-\d\d-\d\d\b|\b\d\d:\d\d\b|\b20\d\d\b|"
                   r"\b\d{1,2} (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w*|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w* \d{1,2}\b|"
                   r"(?:Opus|Sonnet|Codex|GPT-?|Python|Fable|gpt-)\s*\d+(?:\.\d+)*\S*|\b9\d(?:\.\d)?% (?:range|interval|CI)|\b[0-9a-f]{7,64}\b", re.I)
LIMITS = {.05, .01, .95, .025, .975, .1, .2, .5, .001, .005, .02, .25, .8, .9, 1.0, 0.0, 2.0, 1.5, 5.0, 10.0, 95.0, 90.0, 50.0, 100.0}


def tokens(text):
    """[(as printed, size, decimals, digits that count, percent)] of the numbers in a text"""
    out = []
    for m in NUMBER.finditer(text):
        x = m[0]
        if not re.search(r"\d", x):
            continue
        body = x.replace(",", "").replace("\u2212", "-").lstrip("+-").rstrip("%")
        out.append((x, float(body), len(body.partition(".")[2]), len(body.replace(".", "").lstrip("0")), x.endswith("%")))
    return out


def flat(text):
    """Lines of an output. JSON becomes one line for each value, with its path."""
    try:
        j = json.loads(text) if text.lstrip()[:1] in "{[" else None
    except ValueError:
        j = None
    if j is None:
        return audit.lines(text)
    out = []

    def walk(x, path):
        if isinstance(x, dict):
            for k, v in x.items():
                walk(v, f"{path}.{k}")
        elif isinstance(x, list):
            for k, v in enumerate(x):
                walk(v, f"{path}[{k}]")
        else:
            out.append(f"{path} = {float(f'{x:.9g}') if isinstance(x, float) else x}")
    walk(j, "")
    return out


def output(run):
    """{file: lines}, the printed text first"""
    return {"": flat(run["out"]), **{k: flat(v) for k, v in sorted(run["files"].items()) if not k.endswith((".py", ".svg", ".html"))}}


VALUE = re.compile(r"(?<![\w.])[-+\u2212]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
value = lambda x: float(x.replace("\u2212", "-"))
shape = lambda x: re.sub(r"\s+", " ", VALUE.sub("#", x))


def main_number(page, run):
    """(number on the page, file, line, number of the line among those of its shape, place in the line, value) or None"""
    text = re.sub(r"(?ms)^\s*(```|~~~).*?^\s*\1", "", Path(page).read_text(errors="replace"))
    text = re.sub(r"^# [^\n]*", lambda m: re.sub(r"^# \S+ [\u00b7.:]", "", m[0]), text)
    top = re.split(r"(?m)^##+ ", text)[0]
    parts = [" ; ".join(re.findall(r"\*\*(.+?)\*\*", top, re.S)), top, text]
    lines = {f: x for f, x in output(run).items() if len(x) < 20000}
    every = [(abs(value(m[0])), "." in m[0], f, n, k) for f, x in lines.items() for n, y in enumerate(x) if not re.search(r"[0-9a-f]{40}", y)
             for k, m in enumerate(VALUE.finditer(y))]
    together = defaultdict(set)                                    # {(file, line): sizes of its numbers}
    for size, _, f, n, _ in every:
        together[f, n].add(size)
    clean = [NOISE.sub(" ", x) for x in parts]

    def take(x, hit):
        _, _, f, n, k = hit
        line = lines[f][n]
        return x, f, line, sum(shape(y) == shape(line) for y in lines[f][:n]), k, value(VALUE.findall(line)[k])
    for digits_wanted in (3, 2):
        for part in clean:
            for x, size, places, digits, percent in tokens(part):
                if not places or min(digits, 3) != digits_wanted or size in LIMITS:
                    continue
                near = .5 * 10 ** -places + 1e-9
                hits = [e for e in every if e[1] and (abs(e[0] - size) <= near or percent and abs(e[0] * 100 - size) <= near)]
                if hits and (digits_wanted == 3 or len(hits) <= 6):
                    return take(x, hits[0])
    for part in clean:
        for m in re.finditer(r"([\d,]+)(?: of (?:the |her |all )?| ?/ ?)([\d,]+)\b", part):
            i, j = (float(y.replace(",", "") or 0) for y in m.groups())
            if j >= 5 and (hits := [e for e in every if e[0] == i and j in together[e[2], e[3]]]):
                return take(m[0], hits[0])
    for part in clean:
        for x, size, places, digits, percent in tokens(part):
            if not places and digits > 2 and (hits := [e for e in every if e[0] == size]):
                return take(x, hits[0])
    return None


def same_place(run, main, whole):
    """The number at the place of the main number in another run, or None if its line is not there"""
    _, f, line, nth, k, _ = main
    a, b = ([y for y in output(r).get(f, []) if shape(y) == shape(line)] for r in (whole, run))
    if len(a) != len(b):
        words = shape(line).split("#")[0].strip()
        if len(words) < 4:
            return None
        a, b = ([y for y in output(r).get(f, []) if shape(y).startswith(words)] for r in (whole, run))
        nth = a.index(line) if line in a else nth
        if len(a) != len(b):
            return None
    found = VALUE.findall(b[nth])
    return value(found[k]) if k < len(found) else None


def saved(program):
    """Tracked outputs beside a program: all of its folder, or in experiments/ itself those that carry its name"""
    f, plain = Path(program), lambda x: re.sub(r"[-_]", "", x)
    names = audit.tracked(f"{f.parent}/*")
    if str(f.parent) == "experiments":
        names = [x for x in names if x.count("/") == 1 and plain(Path(x).stem).startswith(plain(f.stem)[:14])]
    return [x for x in names if x.endswith((".txt", ".json", ".log", ".out", ".csv", ".md", ".tsv")) and Path(x).stat().st_size < 3e6]


def agreement(program, run):
    """(lines of the printed text that a saved file has too, lines whose words it has with these or other numbers)"""
    lines = [x for x in (re.sub(r"\s+", " ", y).strip() for y in flat(run["out"])) if VALUE.search(x) and len(x) > 12]
    exact, words = set(), set()
    for f in saved(program):
        for y in flat(Path(f).read_text(errors="replace")):
            y = re.sub(r"\s+", " ", y).strip()
            exact.add(y), words.add(shape(y))
    known = [x for x in lines if shape(x) in words]
    return sum(x in exact for x in known), len(known)



# ---- sorting them

def pages(work, programs):
    """{program: its page}: the result page that links it, else one that links its folder, else the README of its folder, else the page of its command"""
    f = work / "pages.json"
    if not f.exists():
        exact, folder = defaultdict(list), defaultdict(list)
        for page in (p for d in lc.PLACES[:3] for p in audit.tracked(f"{d}/*.md")):
            if Path(page).name != "README.md" and not page.endswith("-summary.md"):
                for x in set(re.findall(r"experiments/[\w./-]*\w", Path(page).read_text(errors="replace"))):
                    exact[x].append(page)
                    folder[str(Path(x).parent) if "." in Path(x).name else x].append(page)
        folder.pop("experiments", None)
        out = {}
        for p, where in programs.items():
            own = str(Path(p).parent / "README.md")
            out[p] = (exact[p] or folder[str(Path(p).parent)] or [own if Path(own).exists() and own != "experiments/README.md" else where if where != "experiments/README.md" else ""])[0]
        f.write_text(json.dumps(out))
    return json.loads(f.read_text())


def last(run):
    return (run["err"].strip().splitlines() or run["out"].strip().splitlines() or [""])[-1][:120]


def first_stage(program, page, run):
    """(reason not to go on or "", main number)"""
    if run["code"] == "time":
        return f"too slow, over {lc.LIMIT:.0f} s", None
    if lc.broken(run):
        what = re.sub(r"\$[DO]/\S*/|REPO/\S*/|/\S+/", "", last(run))
        return "input missing or error: " + what, None
    main = main_number(page, run) if page else None
    if main is None:
        return "prints no number of its page", None
    exact, known = agreement(program, run)
    if known >= 5 and exact < .9 * known:
        return f"prints other numbers than its saved output ({exact} of {known} lines alike)", main
    return "", main


def words(run):
    return Counter(re.sub(r"\s+", " ", audit.NUMBER.sub("#", x)) for t in (run["out"], *run["files"].values()) for x in t.splitlines() if lc.WORDS.search(x))


def crossed(a, b, c):
    """Numbers that change their sign, or cross .01, .025, .05 or .1 on a line that speaks of a p. Lines are paired as in late_codas.crossings."""
    n, texts = [], [output(r) for r in (a, b, c)]
    for f in set(texts[0]) & set(texts[1]):
        x, y, z = (defaultdict(list) for _ in texts)
        for t, found in zip(texts, (x, y, z)):
            for line in t.get(f, []):
                found[shape(line)].append(line)
        for w in x:
            if len(x[w]) == len(y[w]) == len(z[w]) and len(x[w]) < 2000:
                for p, q in ((p, q) for p, q, r in zip(x[w], y[w], z[w]) if p == r != q):
                    for i, j in zip(map(value, VALUE.findall(p)), map(value, VALUE.findall(q))):
                        limit = any((i - t) * (j - t) < 0 for t in (.01, .025, .05, .1)) and 0 <= min(i, j) <= max(i, j) <= 1
                        if i * j < 0 or limit and re.search(r"\bp\b|p=|p_|_p\b|sided|chance", p, re.I):
                            n.append((f, p, q))
    return n


def table(work):
    work = Path(work).resolve()
    wanted, runs = json.loads((work / "scope.json").read_text()), {}
    where = {job[0]: job[1] for job in commands(work, wanted)}
    page = pages(work, where)
    for f in (work / "runs").glob("*.json"):
        j = json.loads(f.read_text())
        runs[j["program"]] = j
    go, rows, more = 0, [], REPAIRS + CONTROLS
    for p in sorted(wanted):
        row = dict(program=p, page=page.get(p, ""), speaks_of_shared_clicks=int(wanted[p][0]), row_numbers=int(wanted[p][1]))
        rows.append(row)
        if p not in where:
            row.update(compared="no", reason="no published command")
        elif p not in runs:
            row.update(compared="no", reason="not reached")
        else:
            r = runs[p]["runs"]
            reason, main = first_stage(p, page[p], r["whole"])
            if main:
                row.update(main_number=main[0], line=re.sub(r"\s+", " ", main[2]).strip()[:140], whole=f"{main[5]:.6g}")
            if reason:
                row.update(compared="no", reason=reason)
                continue
            go += 1
            if "rows" not in r:
                row.update(compared="no", reason="not reached on the changed tables")
                continue
            again, stops, moves, talk, cross = r.get("again", r["whole"]), [], [], [], []
            for k in more:
                if r[k]["code"] != r["whole"]["code"]:
                    stops.append(k)
                    row[k] = "slow" if r[k]["code"] == "time" else "stops"
                    continue
                if audit.moved(r["whole"], r[k], again):
                    moves.append(k)
                    if words(r[k]) != words(r["whole"]) == words(again):
                        talk.append(k)
                    if n := len(crossed(r["whole"], r[k], again)):
                        cross.append(f"{k}:{n}")
                new = same_place(r[k], main, r["whole"])
                row[k] = "?" if new is None else f"{new:.6g}"
            done = [k for k in REPAIRS if k not in stops]
            row.update(compared="yes" if len(done) == 3 else "in part" if done else "no", reason="" if done else "stops on every repaired table: " + last(r["first"])[:80],
                       moves=" ".join(moves) or "no", stops=" ".join(stops), verdict_words=" ".join(talk) or "same", crossings=" ".join(cross))
    names = ("program page speaks_of_shared_clicks row_numbers compared reason main_number line whole first second drop clicks rows moves stops verdict_words crossings").split()
    with open(work / "results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, names, lineterminator="\n")
        w.writeheader(), w.writerows(rows)
    print(len(rows), "programs in scope,", len(where), "with a command,", len(runs), "tried,", go, "print what is published")
    print(dict(Counter(x["compared"] for x in rows)), dict(Counter(re.sub(r"[:(,].*", "", x.get("reason", "")) for x in rows if x.get("reason"))))


if __name__ == "__main__":
    what, rest = (sys.argv[1:2] or [""])[0], sys.argv[2:]
    if what == "make" and len(rest) in (2, 3, 4):
        make(*rest)
    elif what == "find" and len(rest) in (2, 3, 4, 5):
        find(*rest)
    elif what == "table" and len(rest) == 1:
        table(*rest)
    else:
        print(__doc__)
