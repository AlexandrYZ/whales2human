"""Does tools/try_faults.py answer as the audits did? plan.md says what counts.

  python3 experiments/try-faults/check.py draw > experiments/try-faults/lot.csv     the commands
  python3 experiments/try-faults/check.py run NAMES OUT [1/2]                         the tool on each of them, one file for each in OUT
  python3 experiments/try-faults/check.py count OUT                                   the counts of the page, and results.csv

NAMES is the folder WORK/names that experiments/s19a-rows/replay.py makes of the published inputs. 1/2 takes every second command, for two runs
side by side, each in a checkout of its own. The programs write into the checkout, so use a copy. On a computer with a fence, put it around this."""
import collections
import csv
import json
import os
import random
import statistics
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SEEN = {"3", "4", "5", "10", "13", "14", "15", "16", "17"}           # commands of T-4592 that the tool had run before the plan
TRIED = ("s19a-click-twice", "s19a-joined-codas", "dialogue-lost-clicks", "coda-two-dates", "coda-second-tag", "s19a-hour-early", "coda-numbers-restart",
         "coda-two-wearers", "s19a-133b-focal", "coda-after-tag-off", "coda-loudness-label", "coda-ipi-of-others", "coda-shared-click", "s06-skipped-seconds")


def rows(name):
    with open(ROOT / name, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def draw():
    """A: 60 programs by lot. B: 30 more by lot whose output stayed the same with every click once. C and D: all that the audits of the dates and of the
    starting times found to change"""
    clicks = rows("experiments/s19a-rows/commands.csv")
    seen = {r["program"] for r in clicks if r["id"] in SEEN}
    first = {}
    for r in clicks:
        if (r["how"] == "page" and r["seconds"] and int(r["seconds"]) <= 5 and r["clicks"] not in ("", "slow")
                and not (r["needs"] or r["reads"] or r["prints_to"]) and r["program"] not in seen):
            first.setdefault(r["program"], r)
    lot = random.Random(5193)
    a = lot.sample(sorted(first), 60)
    b = lot.sample(sorted(p for p, r in first.items() if r["clicks"] == "same" and p not in a), 30)
    out = [("A", first[p], "", first[p]["clicks"]) for p in a] + [("B", first[p], "s19a-click-twice", "same") for p in b]
    out += [("C", r, "coda-two-dates", "other") for r in rows("experiments/one-day-two-names/commands.csv") if r["one"] in ("number", "label") and "S19A" in r["tables"]]
    changed = [r["program"] for r in rows("experiments/hour-early/programs.csv") if r["the hour"].startswith("numbers change")]
    out += [("D", next(r for r in clicks if r["program"] == p), "s19a-hour-early", "other") for p in changed if any(r["program"] == p for r in clicks)]
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["n", "lot", "program", "arguments", "only", "audit"])
    for n, (name, r, only, audit) in enumerate(out, 1):
        w.writerow([n, name, r["program"], r["arguments"], only, audit])


def run(names, out, part="1/1"):
    k, of = map(int, part.split("/"))
    out = Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    for r in rows("experiments/try-faults/lot.csv")[k - 1::of]:
        to = out / f"{r['n']}.json"
        if to.exists():
            continue
        folder = out / r["n"]
        folder.mkdir(exist_ok=True)
        arguments = [x.replace("$D", str(Path(names).resolve())).replace("$O", str(folder)) for x in r["arguments"].split()]
        only = ["--only", r["only"]] if r["only"] else []
        p = subprocess.run([sys.executable, "tools/try_faults.py", "--limit", "120", "--json", str(to), *only, r["program"], *arguments], cwd=ROOT,
                           env=os.environ | {"PYTHON_CPU_COUNT": "1"}, stdin=subprocess.DEVNULL, capture_output=True, text=True)
        if not to.exists():
            to.write_text(json.dumps(dict(program=r["program"], said=(p.stderr or p.stdout).strip()[-400:])), encoding="utf-8")
        print(r["n"], r["program"], p.returncode, flush=True)


def count(out):
    dates = {(r["program"], r["arguments"]): r["one"] for r in rows("experiments/one-day-two-names/commands.csv")}
    hours = {r["program"] for r in rows("experiments/hour-early/programs.csv") if r["the hour"].startswith("numbers change")}
    lot, agree, table = rows("experiments/try-faults/lot.csv"), collections.defaultdict(collections.Counter), []
    left, settled, seconds, only_together = [], collections.Counter(), [], []
    for r in lot:
        d = json.loads((Path(out) / f"{r['n']}.json").read_text(encoding="utf-8"))
        found = {f: x["result"] for f, x in d.get("faults", {}).items()} | dict.fromkeys(d.get("unused", ()), "not used")
        table.append([r["n"], r["lot"], r["program"], r["arguments"], r["audit"], *(found.get(f, "") for f in TRIED), (d.get("together") or {}).get("result", ""),
                      d.get("runs", ""), f"{d['seconds']:.1f}" if "seconds" in d else "", " ".join(d.get("said", "").split())[-160:]])
        if not found:
            agree[r["lot"]]["the tool did not run"] += 1
            continue
        if r["lot"] == "A":
            agree["A, clicks"][r["audit"], found["s19a-click-twice"]] += 1
            if one := dates.get((r["program"], r["arguments"])):
                agree["A, dates"][one, found["coda-two-dates"]] += 1
            agree["A, starting times"]["numbers change" if r["program"] in hours else "not listed", found["s19a-hour-early"]] += 1
            left.append(sum(x in ("changes", "stops") for x in found.values()))
            settled.update(f for f, x in found.items() if x in ("same", "not used"))
            seconds.append(d["runs"] * d["seconds"])
            deep = lambda x: {*x.get("kinds", ())} & {"word", "p"}
            if deep(d["together"] or {}) and not any(deep(x) for x in d["faults"].values()):
                only_together.append(r["program"])
        else:
            agree[r["lot"]][r["audit"], found[r["only"]]] += 1
    for name, c in agree.items():
        print(name)
        for what, n in c.most_common():
            print(f"  {n:3}  {what if isinstance(what, str) else 'audit: ' + what[0] + ', tool: ' + what[1]}")
    print(f"\nlot A: of the 14 faults that can be tried, {statistics.median(left):g} are left for the middle program ({min(left)} to {max(left)}). Settled, by fault:")
    print("  " + ", ".join(f"{f} {settled[f]}" for f in TRIED))
    print(f"seconds for one program: {statistics.median(seconds):.0f} in the middle, {max(seconds):.0f} at most, of {len(seconds)}")
    print(f"a word or a p across a limit changes only with all repairs together: {len(only_together)} {only_together}")
    with open(HERE / "results.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["n", "lot", "program", "arguments", "audit", *TRIED, "all together", "runs", "seconds a run", "said"])
        w.writerows(table)


if __name__ == "__main__":
    if sys.argv[1:2] == ["draw"]:
        draw()
    elif sys.argv[1:2] == ["run"] and len(sys.argv) in (4, 5):
        run(*sys.argv[2:])
    elif sys.argv[1:2] == ["count"] and len(sys.argv) == 3:
        count(sys.argv[2])
    else:
        print(__doc__)
