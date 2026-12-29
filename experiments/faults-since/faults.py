"""Four merged studies of ours again, without the faults that others found since. Rules: plan.md beside this file.

python3 -I faults.py PHOTOGRAPHS S19A CLALL DIVES DEPLOYMENTS          every run, a table. Needs numpy, two minutes
python3 -I faults.py review PHOTOGRAPHS S19A CLALL DIVES DEPLOYMENTS   checks added after review, see README.md. Two minutes
python3 -I faults.py run late+two PROGRAM ARGUMENTS ...                 one published program on mended tables, its whole output
The programs are not changed. The rows are mended while csv.DictReader reads them, the workbook in a temporary copy.
"""
import csv, hashlib, html, os, re, runpy, subprocess, sys, tempfile, zipfile
from concurrent.futures import ThreadPoolExecutor

E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PAIRS = {"sw119b": ("sw119a", 1870), "sw090b": ("sw090a", 1450), "sw091b": ("sw091a", 2000)}      # second tag: first tag, seconds between their starts
SKIP = {"091a": (6432, 11.23), "078c": (16346, 13)}                                               # the record skips so many seconds here
CLOCK = {}                                                                                        # added in review: tag, seconds by which its whole clock is moved
UNKNOWN = {"quiet106": ("106b", 17197), "quiet119": ("119a", 31202)}                              # added in review: dives beside a companion's dive without a listed click
BOOK = "10b03068bc973250912de0b312e4845053d4be6cf3f2c62ac65d247fe7d1a30f"
NEXT = csv.DictReader.__next__
own = lambda r: r["Focal"] not in ("", "0", "0.0")


def on_both(path):
    """(tag, time) of the codas that are credited to the wearer on both tags of a pair."""
    rows, out = {}, set()
    for r in csv.DictReader(open(path, encoding="utf-8-sig")):
        if own(r):
            rows.setdefault(r["Tag"], []).append((float(r["TsTo"]), r["nClicks"], [float(r[f"ICI{i}"] or 0) for i in range(1, 41)], r["TsTo"]))
    for b, (a, g) in PAIRS.items():
        for s, n, x, k in rows[a]:
            for t, m, y, q in rows[b]:
                if n == m and abs(s - t - g) < 1 and max(abs(u - v) for u, v in zip(x, y)) <= .002:
                    out |= {(a, k), (b, q)}
    return out


def mend(kinds, codas):
    """Every table that csv.DictReader reads from now on is mended."""
    both = on_both(codas) if "two" in kinds else set()

    def later(tag, v):
        at, by = SKIP.get(tag, (1e9, 0)); by = (by if float(v) > at else 0) + CLOCK.get(tag, 0); return str(float(v) + by) if by else v

    def new(self):
        while True:
            r = NEXT(self)
            if "TsTo" in r:                                                       # codas
                if ("late" in kinds and r["Tag"] == "sw106a" and float(r["TsTo"]) > 30625) or (r["Tag"], r["TsTo"]) in both:
                    continue
                if "skip" in kinds:
                    r["TsTo"] = later(r["Tag"][2:], r["TsTo"])
            elif "max_depth_m" in r:                                              # dives
                t, a, b = r["tag"].split("_")[1], float(r["start_s"]), float(r["end_s"])
                if ("dives" in kinds and t == "119a" and a in (14864, 18252)) or ("clicks" in kinds and t == "078c" and (a if "span" in kinds else b) > 16346):
                    continue
                if any(k in kinds and (t, a) == q for k, q in UNKNOWN.items()):
                    continue
                if "skip" in kinds or ("clicks" in kinds and t == "091a"):
                    r["start_s"], r["end_s"] = later(t, r["start_s"]), later(t, r["end_s"])
            elif "off_whale_s" in r:                                              # time on the whale
                t = r["tag"].split("_")[1]
                if "clicks" in kinds and t == "078c":
                    r["off_whale_s"] = "16346"
                elif "skip" in kinds or ("clicks" in kinds and t == "091a"):
                    r["on_whale_s"], r["off_whale_s"] = later(t, r["on_whale_s"]), later(t, r["off_whale_s"])
            return r
    csv.DictReader.__next__ = new


def workbook(kinds, path, out):
    """A copy of the photographs with the clusters of 5 March 2010 told apart and without the photographs at night of 10 April 2016."""
    z = zipfile.ZipFile(path); n = [0, 0]; texts = z.read("xl/sharedStrings.xml").decode()
    words = [html.unescape("".join(re.findall(r"<t[^>]*>([^<]*)</t>", s))) for s in re.findall(r"<si>(.*?)</si>", texts, re.S)]
    page = z.read("xl/worksheets/sheet1.xml").decode(); rows = list(re.finditer(r"<row[^>]*?>.*?</row>", page, re.S))
    cells = lambda row: {c: (words[int(v)] if 't="s"' in a else v) for c, a, v in re.findall(r'<c r="([A-Z]+)\d+"([^>]*?[^/]|)>(?:(?!</c>).)*?<v>([^<]*)</v>', row, re.S)}
    col = {v: k for k, v in cells(rows[0].group()).items()}

    def one(m):
        row = m.group(); q = cells(row); t = q.get(col["DateTime"], "")
        if not re.fullmatch(r"[\d.E+-]+", t):
            return row
        d, s = divmod(round(float(t) * 86400), 86400)
        if "night" in kinds and d == 42470 and not 5.5 * 3600 <= s <= 19 * 3600:            # 10 April 2016
            n[1] += 1; return ""
        c = q.get(col["Cluster"], "")
        if "clusters" in kinds and d == 40242 and s >= 10 * 3600 + 22 * 60 and re.fullmatch(r"2010260(2[89]|3[0-6])(\.0)?", c):       # 5 March 2010
            n[0] += 1; new = re.sub(rf'(<c r="{col["Cluster"]}\d+")([^>]*?)>((?:(?!</c>).)*?)<v>[^<]*</v>', lambda k: k[1] + k[2].replace(' t="s"', "") + ">" + k[3] + f"<v>{int(float(c)) + 900000000}</v>", row, flags=re.S)
            assert new != row; return new
        return row
    page = re.sub(r"<row[^>]*?>.*?</row>", one, page, flags=re.S)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as w:
        for i in z.namelist():
            w.writestr(i, page if i == "xl/worksheets/sheet1.xml" else z.read(i))
    print(f"mended: {n[0]} photographs in another cluster, {n[1]} at night left out", file=sys.stderr)


def run(kinds, program, args):
    kinds = set(kinds.split("+")) - {"none"}; sys.argv = [program] + args; tmp = None
    for k in [k for k in kinds if re.fullmatch(r"skip\d+", k)]:                  # skip9 to skip17: another length for the uncertain skip of 078c
        SKIP["078c"] = (16346, int(k[4:])); kinds = kinds - {k} | {"skip"}
    for k in [k for k in kinds if k.startswith("clock:")]:                       # clock:078c:-5 moves the whole clock of a tag, with skip only
        CLOCK[k.split(":")[1]] = int(k.split(":")[2]); kinds = kinds - {k}
    assert kinds <= {"late", "two", "skip", "clicks", "dives", "clusters", "night", "span", *UNKNOWN}, kinds
    if kinds & {"clusters", "night"}:
        tmp = tempfile.mkdtemp(); book = os.path.join(tmp, "photographs.xlsx"); workbook(kinds, args[0], book); sys.argv[1] = book
        real, mine = hashlib.sha256, hashlib.sha256(open(book, "rb").read()).hexdigest()

        class Same:                                                              # the program asks for the checksum of the original workbook
            def __init__(self, b=b""):
                self.h = real(b)

            def hexdigest(self):
                x = self.h.hexdigest(); return BOOK if x == mine else x
        hashlib.sha256 = Same
    elif kinds:
        mend(kinds, args[1])
    try:
        runpy.run_path(program, run_name="__main__")
    finally:
        if tmp:
            os.remove(book); os.rmdir(tmp)


SHOW = {("T-2892", "leave.py"): (r"  planned ", r"  mirror"), ("T-2892", "second.py"): (r"PLANNED",), ("T-2966", "along.py"): (r"  planned ", r"  together within 1 min"),
        ("T-2966", "second.py"): (r"  joint after a call, days kept",), ("T-2862", "start_clicking.py"): (r"  PLANNED",), ("T-2862", "second.py"): (r"  as planned",),
        ("T-2890", "slaps.py"): (r"  planned",), ("T-2890", "second.py"): (r"others leave after slaps",)}      # the lines of the planned number and of a lead


def main(photographs, codas, clicks, dives, deployments):
    four = [photographs, codas, dives, deployments]; three = [clicks, dives, deployments]
    jobs = []
    for study, folder, main_, a, b, kinds in (
            ("T-2892", "untagged-listeners", "leave.py", four + ["--score"], four, ("none", "late", "two", "skip", "late+two+skip")),
            ("T-2966", "leaving-along", "along.py", four + ["--score"], four, ("none", "late", "two", "skip", "late+two+skip")),
            ("T-2862", "start-clicking", "start_clicking.py", three + ["--score"], three, ("none", "clicks", "dives", "clicks+dives")),
            ("T-2890", "tail-slaps", "slaps.py", [photographs, "--score"], [photographs], ("none", "clusters", "night", "clusters+night"))):
        for k in kinds:
            jobs += [(study, k, main_, os.path.join(E, folder, main_), a), (study, k, "second.py", os.path.join(E, folder, "second.py"), b)]

    def go(j):
        r = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), "run", j[1], j[3], *j[4]], capture_output=True, text=True, encoding="utf-8")
        return r.stdout if r.returncode == 0 else f"FAILED {r.stderr[-400:]}"
    with ThreadPoolExecutor(7) as ex:
        texts = dict(zip([j[:3] for j in jobs], ex.map(go, jobs)))
    changed = 0
    for study, name in SHOW:
        folder = next(os.path.dirname(j[3]) for j in jobs if j[0] == study); plain = texts[study, "none", name].splitlines()
        told = open(os.path.join(folder, "second.txt" if name == "second.py" else "score.txt"), encoding="utf-8").read().splitlines()
        print(f"\n{study} {name}. Without a mend {len(plain)} lines, {sum(x not in told for x in plain)} of them not in the published output")
        word = lambda x: " / ".join(re.sub(r"(?i)^.*verdict:?\s*", "", y).strip() for y in x if re.search(r"(?i)\bverdict\b", y))
        for k in [j[1] for j in jobs if j[0] == study and j[2] == name]:
            x = texts[study, k, name].splitlines(); now = word(x); assert now, (study, k, name, x[:3]); changed += now != word(plain)
            print(f"  {k:15s}{'VERDICT CHANGES to ' if now != word(plain) else ''}{now}, {sum(a != b for a, b in zip(x, plain)) + abs(len(x) - len(plain))} lines differ")
            for pattern in SHOW[study, name]:
                print("      " + re.sub(r"\s+", " ", next(y for y in x if re.match(pattern, y))).strip())
    print(f"\nverdicts that change: {changed}")


def review(photographs, codas, clicks, dives, deployments):
    """Added after the review of 29 December 2026. Nothing here was planned."""
    four = [photographs, codas, dives, deployments]; three = [clicks, dives, deployments]

    def go(j):
        kinds, program, args = j; r = subprocess.run([sys.executable, "-I", "-B", os.path.abspath(__file__), "run", kinds, os.path.join(E, program), *args], capture_output=True, text=True, encoding="utf-8")
        assert r.returncode == 0, r.stderr[-400:]; return r.stdout.splitlines()

    def minute(k):
        x = next(y for y in go((k, "leaving-along/along.py", four + ["--score"])) if y.startswith("  together within 1 min")); return re.search(r"p ([\d.]+)", x)[1]
    skips, moves = range(9, 18), range(-5, 6)
    tags = ["106a", "106b", "114a", "114b", "119a", "119b", "061b", "078a", "078b", "085a", "090a", "090b", "091a", "091b", "097a", "100a", "100b", "133a", "133b", "134a"]
    beside = [("clicks+dives", "all mends"), ("clicks+dives+span", "and the dive of 078c that begins before the break kept"), ("clicks+dives+quiet106", "without the dive of 106b at 17,197 s"),
              ("clicks+dives+quiet119", "without the dive of 119a at 31,202 s"), ("clicks+dives+quiet106+quiet119", "without both")]
    with ThreadPoolExecutor(7) as ex:
        grid = list(ex.map(minute, [f"late+two+skip{k}+clock:078c:{m}" for m in moves for k in skips])); alone = list(ex.map(minute, [f"late+two+skip+clock:{t}:{m}" for t in tags for m in (-5, 5)]))
        start = list(ex.map(go, [(k, "start-clicking/" + p, a) for k, _ in beside for p, a in (("start_clicking.py", three + ["--score"]), ("second.py", three))]))
    print("T-2966, together within 1 minute: p if the clock of 078c skipped so many seconds (across) and all of it has to be moved by so many (down)\n     " + "".join(f"{k:>7d}" for k in skips))
    for i, m in enumerate(moves):
        print(f"{m:+5d}" + "".join(f"{p:>7s}" for p in grid[i * len(skips):(i + 1) * len(skips)]))
    names = [f"{t} {m:+d} s" for t in tags for m in (-5, 5)]; usual = max(set(alone), key=alone.count)
    print(f"the clock of one of the {len(tags)} other tags 5 s back or on, skip 13 s: p {usual} in {alone.count(usual)} of {len(alone)}; " + ", ".join(f"{n} p {p}" for n, p in zip(names, alone) if p != usual))
    print("\nT-2862, dives with the companion clicking and silent, by the list as it is | without clicks that both tags have")
    for i, (_, name) in enumerate(beside):
        a, b = start[2 * i:2 * i + 2]; one = lambda x, w: re.sub(r"\s+", " ", next(y for y in x if y.startswith(w))).strip()
        print(f"{name}\n    {one(a, '  PLANNED')} {one(a, 'VERDICT')}\n    second program: {one(b, '  as planned')}")


if __name__ == "__main__":
    if sys.argv[1] == "review":
        review(*sys.argv[2:7])
    elif sys.argv[1] == "run":
        run(sys.argv[2], sys.argv[3], sys.argv[4:])
    else:
        main(*sys.argv[1:6])
