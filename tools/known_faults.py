"""What is already known to be wrong in a recording or table that you want to use? Read-only. Standard library only, Python 3.9 or later.

    python3 -I tools/known_faults.py S06                        the faults on the list for one source of SOURCES.md
    python3 -I tools/known_faults.py sw14_119a                  for one recording. sw119a and 119a work too
    python3 -I tools/known_faults.py experiments/mine/plan.md   for all that a plan, program, page or folder names
    python3 -I tools/known_faults.py --check                    has every row a source, advice and a page that exists?

The list is tools/known-faults.csv. Nothing on the list does not mean that the data are sound: nobody has reported a fault.
What the columns mean and how to add a row: tools/known-faults.md."""
import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LIST = ROOT / "tools" / "known-faults.csv"
COLUMNS = ["id", "sources", "recordings", "field", "fault", "do", "evidence", "found_by"]
TAG = re.compile(r"(sw|pm)(\d\d)_(\d{3})([a-z]{1,2})")
LANDER = re.compile(r"([A-Z]{3})(20\d\d)-(\d{3})")
# a tag as people write it: sw14_119a, 14_119a, sw119a, 119a, 119a/b, 119ab, sw14_119aprh10
WRITTEN = re.compile(r"(?<![0-9A-Za-z_.])(?:(?:sw|pm)?(\d\d)_|sw|pm)?(\d{3})([a-d](?:/?[a-d])*)(?=prh|[^0-9A-Za-z]|$)")


def load(path=LIST):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def word(name, text):
    return re.search(rf"(?<![A-Za-z0-9-]){re.escape(name)}(?![A-Za-z0-9-])", text) is not None


def tags_in(text):
    """{(year or None, day, letters)} of all tags that a text names"""
    out = set()
    for year, day, letters in WRITTEN.findall(text):
        for one in ([letters] if letters == "ad" else letters.replace("/", "")):
            out.add((year or None, day, one))
    return out


def names(row):
    """Recordings of a row that can be looked for by name, or None if one of them cannot, as in "2005 to 2010"."""
    found = row["recordings"].split()
    return found if all(TAG.fullmatch(x) or LANDER.fullmatch(x) for x in found) else None


def named(recording, text, tags):
    if m := LANDER.fullmatch(recording):
        return word(recording, text) or word("AMAR" + m[3], text) or word("AMAR-" + m[3], text)
    _, year, day, letters = TAG.fullmatch(recording).groups()
    return bool({(year, day, letters), (None, day, letters)} & tags)


def by_name(rows, name):
    """Rows for a source or a recording"""
    tags = tags_in(name)
    return [(r, [x for x in names(r) or [] if named(x, name, tags)]) for r in rows
            if name in r["sources"].split() or any(named(x, name, tags) for x in names(r) or [])]


def by_text(rows, text):
    """Rows for what a text names, and rows of the same sources whose recordings it does not name"""
    tags = tags_in(text)
    sources = {s for r in rows for s in r["sources"].split() if word(s, text)}
    hits, rest = [], []
    for r in rows:
        ours = [x for x in names(r) or [] if named(x, text, tags)]
        if sources and not sources & set(r["sources"].split()):
            continue
        if ours or sources and names(r) is None:
            hits.append((r, ours))
        elif sources:
            rest.append(r)
    return hits, rest


def slug(heading):
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", heading).replace(" ", "-")


def headings(path):
    return [line.lstrip("#").strip() for line in path.read_text(encoding="utf-8").splitlines() if re.match(r"#+ ", line)]


def problems(rows, root=ROOT):
    out, seen, pages = [], set(), {}
    known = {h.split()[0] for h in headings(root / "SOURCES.md") if h}
    for r in rows:
        if list(r) != COLUMNS or None in r.values():
            return [f"columns must be {', '.join(COLUMNS)}"]
        me = r["id"]
        out += [f"{me}: {k} is empty" for k in COLUMNS if not r[k].strip()]
        out += [f"{me}: two rows with this id"] if me in seen else []
        seen.add(me)
        out += [f"{me}: no entry {s} in SOURCES.md" for s in r["sources"].split() if s not in known]
        page, _, anchor = r["evidence"].partition("#")
        if page not in pages:
            pages[page] = {slug(h) for h in headings(root / page)} if page and (root / page).is_file() else None
        if pages[page] is None:
            out.append(f"{me}: no page {page}")
        elif anchor and anchor not in pages[page]:
            out.append(f"{me}: no heading #{anchor} in {page}")
    return out


def show(row, ours):
    many = row["recordings"].split()
    what = ", ".join(ours) or (f"{len(many)} recordings" if names(row) and len(many) > 8 else row["recordings"])
    print(f"{' '.join(row['sources'].split())} · {what} · {row['field']}\n  {row['fault']}\n  Do: {row['do']}\n  See: {row['evidence']}\n")


def read(path):
    files = sorted(p for p in path.rglob("*") if p.suffix in (".md", ".py")) if path.is_dir() else [path]
    return "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in files)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("what", nargs="*", help="a source, a recording, a file or a folder")
    a.add_argument("--check", action="store_true", help="check the list itself")
    a = a.parse_args()
    rows = load()
    if a.check:
        bad = problems(rows)
        print("\n".join(bad) or f"{len(rows)} rows OK")
        return bool(bad)
    if not a.what:
        print(__doc__)
        return 2
    for what in a.what:
        rest = []
        if Path(what).exists():
            hits, rest = by_text(rows, read(Path(what)))
        else:
            hits = by_name(rows, what)
        print(f"== {what}: {len(hits) or 'nothing'} on the list\n")
        for row, ours in hits:
            show(row, ours)
        if rest:
            print(f"{len(rest)} more for the same sources, on recordings that are not named there: {', '.join(r['id'] for r in rest)}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
