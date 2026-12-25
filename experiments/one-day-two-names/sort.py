"""Sort the commands that again.py has run into classes, by the outputs on the five copies of the table.

  python3 -I experiments/one-day-two-names/sort.py WORK[,WORK2 ...] OUT.csv [PROGRAMS.csv]     one row for each command, one for each program
  python3 -I experiments/one-day-two-names/sort.py WORK --show PART [COPY]    the lines that differ on a copy (`one`), dates in one spelling

not tested   ended in an error or too slow on the published table (the note says why)
no table     opened neither table
same         prints the same when each day has one name
label only   only the spelling of a date or the order of lines moved: the same once dates are written in one way and lines are sorted
two names    a number moves, also with the other name for the whole day (`other`), and not when the two names change places (`swap`)
spelling     a number moves, and it moves under `swap` too: the order or the text of the names matters, for example to a seeded random draw or
             to a program that drops names it cannot read. It may count a day twice as well: `swap` shows the size of the silly part. Read by hand
other        a number moves under `one` alone. Read by hand
stops        runs on the published table and stops on both corrected ones. If it cannot read the spelling of `one` only, `other` decides
"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path("tools").resolve()))
import rerun  # noqa: E402

MONTH = {"מרץ": "03", "מאי": "05", "\\u05de\\u05e8\\u05e5": "03", "\\u05de\\u05d0\\u05d9": "05"}
COPIES = ("one", "other", "swap", "slash", "split", "nothing")
SIGN = r"dswp|retag|roles|codas\.csv|[Ss]19[Aa]\.csv"                   # names of S19A in the folder of inputs


def plain_dates(run):
    """The lines of an output, sorted, with every date in numbers."""
    found = []
    for name, text in sorted(rerun.texts(run).items()):
        for word, n in MONTH.items():
            text = text.replace(word, n)
        text = re.sub(r"\b(\d\d)/(\d\d)/(20\d\d)\b", r"\1-\2-\3", text)
        text = re.sub(r"\d+\.\d+ ?s(?=\))", "s", text)             # how long a step took
        found += [f"[{name}] " + re.sub(r"\s+", " ", re.sub(r"-{3,}", "---", x)).strip() for x in rerun.lines(text)]
    return sorted(found)


def moves(work, row, name):
    """'no', 'label', 'number', 'stops' or 'slow' for one command on one copy."""
    passes = json.loads((work / "runs" / row["file"]).read_text())["passes"]
    if name not in passes:                                         # see fewer() in again.py
        return ""
    if any(x[row["step"]]["code"] == -9 for x in passes.values()):  # our guard ended it for its memory, now here and now there
        return "slow"
    if row["result"] in ("same", "not read"):
        return "no"
    if row["result"] == "stops":
        return "stops"
    if row["result"] != "differs":
        return "slow"
    a, b = (plain_dates(passes[n][row["step"]]) for n in ("plain", name))
    return "label" if a == b else "number"


def classes(work):
    have = json.loads((work / "changed.json").read_text())
    tables = {n: {(r["program"], r["arguments"]): r for r in rerun.results(work, n)} for n in COPIES if n in have}
    for key, r in sorted(tables["one"].items()):
        out = dict(program=key[0], arguments=key[1], page=r["page"], note=r["note"], tables=" ".join(t for t, sign in (("S19A", SIGN), ("S01", "DominicaCodas")) if re.search(sign, r["opened"])))
        if r["result"] in ("error", "too slow", "not known"):
            yield out | {"class": "not tested", "note": f'{r["result"]}: {r["note"]}'}
            continue
        if r["result"] == "not read":
            yield out | {"class": "no table"}
            continue
        m = {n: moves(work, t[key], n) for n, t in tables.items() if key in t}
        if "slow" in m.values():
            yield out | {"class": "not tested", "note": "too much memory or time"}
            continue
        m["read"] = "other" if m["one"] == "stops" and m["other"] in ("no", "label", "number") else "one"      # the copy that decides
        kind = {"no": "same", "label": "label only", "stops": "stops"}.get(m[m["read"]])
        if not kind:
            kind = "spelling" if m["swap"] not in ("", "no", "label") else "two names" if m["other"] not in ("", "no", "label") else "other"
        yield out | m | {"class": kind}


ORDER = ("two names", "spelling", "other", "stops", "label only", "same", "not tested", "no table")      # the strongest of its commands stands for a program


def main():
    if sys.argv[2] == "--show":
        work = Path(sys.argv[1]).resolve()
        copy = (sys.argv[4:] or ["one"])[0]
        for r in rerun.results(work, copy):
            if sys.argv[3] in r["program"] and r["result"] in ("differs", "stops"):
                passes = json.loads((work / "runs" / r["file"]).read_text())["passes"]
                a, b = (Counter(plain_dates(passes[n][r["step"]])) for n in ("plain", copy))
                print("##", r["program"], r["arguments"], "|", r["page"], "|", r["result"], r["note"])
                print("\n".join(sorted([f"- {x}" for x in (a - b).elements()] + [f"+ {x}" for x in (b - a).elements()], key=lambda x: x[2:])))
        return
    rows, seen = [], set()
    for w in sys.argv[1].split(","):                               # a later folder adds commands, and replaces those not tested before
        for r in classes(Path(w).resolve()):
            key = r["program"], r["arguments"]
            old = next((x for x in rows if (x["program"], x["arguments"]) == key), None) if key in seen else None
            if old and old["class"] == "not tested" and r["class"] != "not tested":
                rows.remove(old)
            elif old:
                continue
            r["note"] = re.sub(r"'~[^']*python'", "'python'", r["note"])
            seen.add(key)
            rows.append(r)
    rows.sort(key=lambda r: (r["program"], r["arguments"]))
    with open(sys.argv[2], "w", newline="") as f:
        w = csv.DictWriter(f, ("program", "arguments", "class", *COPIES, "read", "tables", "note", "page"), lineterminator="\n", restval="")
        w.writeheader()
        w.writerows(rows)
    if len(sys.argv) > 3:
        with open(sys.argv[3], "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(("program", "commands", "class", "page"))
            for p in sorted({r["program"] for r in rows}):
                mine = [r for r in rows if r["program"] == p]
                best = min(mine, key=lambda r: ORDER.index(r["class"]))
                w.writerow((p, len(mine), best["class"], best["page"]))
    print(len(rows), "commands,", len({r["program"] for r in rows}), "programs")
    for k, n in Counter(r["class"] for r in rows).most_common():
        print(f"{n:6} {k:12} {len({r['program'] for r in rows if r['class'] == k})} programs")
    tested = [r for r in rows if "one" in r]
    print("commands that move a number under `split` (they group by the text of the date):", sum(r["split"] in ("number", "stops") for r in tested))
    twice = [r["nothing"] for r in tested if r["nothing"]]
    print("commands that move on the same bytes:", sum(x != "no" for x in twice), "of", len(twice))


if __name__ == "__main__":
    main()
