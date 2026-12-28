"""From the outputs of score_once.py to the text for #3198: python3 report.py FOLDER > comment.md. Every reading has its words here since 27 December 2026, 22:45 UTC, before anybody saw a true moment"""
import hashlib, json, pathlib, re, sys

F = pathlib.Path(sys.argv[1])


def whole(folder):
    """Nothing is written about a run in which a step failed or a file is not the one that the run left"""
    log = json.loads((folder / "run.json").read_text())
    if [(s["step"], s["exit"]) for s in log] != [("answer", 0), ("second", 0), ("split", 0)]:
        sys.exit(f"NO REPORT, a step failed or is missing: {log}")
    files = dict(reversed(x.split("  ", 1)) for x in (folder / "SHA256").read_text().splitlines())
    if not {"answer.txt", "second.txt", "split.txt", "run.json"} <= files.keys():
        sys.exit("NO REPORT, the list of the files is not whole")
    for name, digest in files.items():
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != digest:
            sys.exit(f"NO REPORT, {name} is not the file of the run")


whole(F)
A, B, C = ((F / f"{n}.txt").read_text() for n in ("answer", "second", "split"))


X = r"(?:[\d.]+|nan|inf)"  # one encounter alone has no interval
NUMBERS = rf"\d+ cases, \d+ encounters: [+-]{X} \(95% [+-]{X} to [+-]{X}\) beside the usual [+-]{X}, p {X}"
FEW = "fewer than 10 cases"
Q = ("silent", "pace", "head", "course")
SETS = {"callers by the place": "place", "first coda of a bout": "bout", "moments never looked at before": "unseen"}  # the first program's name, the second's
SETS |= {x: x for x in ("rows with a slow end, the first list", "rows found without asking for a rhythm")}
SINGLE = {"a pause of T-2256, not longer than 12 s": "pause", "the listener makes a row like a coda within 30 s": "reply", "the same, of those that fall silent": "reply of silent"}
READINGS = r"cannot tell|no change larger than [^,]+, all rows together|already under way before the coda|a change that hangs on one encounter|a change only after callers known by the place and the hour|A CHANGE: .+"
# every line that a whole output has, by name, and what it must look like
WANTED = {(q, part): form for q in Q for part, form in (("main", NUMBERS + r", corrected [\d.]+"), ("reading", READINGS), ("closest", NUMBERS), ("together", NUMBERS), ("without", r"\d{8} [+-][\d.]+"), ("pulses", NUMBERS)) if (q, part) != ("pace", "together")}
WANTED |= {"no place": r"\d+ of \d+, \d+%, usually \d+%"} | dict.fromkeys(SINGLE.values(), f"{NUMBERS}|{FEW}|\\d cases, .*") | {(x, q): f"{NUMBERS}|{FEW}|\\d cases, .*" for x in SETS.values() for q in Q if (x, q) != ("bout", "pace")}


def lines(text, program):
    """Every line with a result under its name, the same name for both programs. A line that has no name stops the report, and so does a name that comes twice"""
    out, q, names = {}, None, SINGLE | {f"{a}, {x}": (b, x) for a, b in SETS.items() for x in Q}
    names |= {k: k for k in SINGLE.values()} | {f"{b} {x}": (b, x) for b in SETS.values() for x in Q}
    shape = "|".join(re.escape(k) for k in sorted(names, key=len, reverse=True))
    for x in text.splitlines():
        if not x.strip() or x.startswith(("REHEARSAL", "The true moments", "No vote", "Encounter by encounter")): continue
        if m := re.fullmatch(r"(silent|pace|head|course)(?: \([^)]*\))?: (.*)", x): q = m[1]; key, value = (q, "main"), m[2]
        elif m := re.fullmatch(r"  READING: (.*)", x): key, value = (q, "reading"), m[1]
        elif m := re.fullmatch(r"  before the coda, (the closest look|all looks together): (.*)", x): key, value = (q, "closest" if "closest" in m[1] else "together"), m[2]
        elif m := re.fullmatch(r"  without (\d{8}), the encounter that carries most of it: (.*)", x): key, value = (q, "without"), f"{m[1]} {m[2]}"
        elif m := re.fullmatch(r"  after callers with pulses: (.*)", x): key, value = (q, "pulses"), m[1]
        elif m := re.fullmatch(r"(?:Whales with a way up .*?no vote|No place after): (.*)", x): key, value = "no place", m[1]
        elif m := re.fullmatch(rf"(?:  )?({shape}):? (.*)", x): key, value = names[m[1]], m[2]
        elif m := re.fullmatch(r"(?:  )?(\d{8}) (silent .*)", x): key, value = m[1], m[2]
        else: sys.exit(f"NO REPORT, {program} printed a line that has no place here: {x}")
        if key in out: sys.exit(f"NO REPORT, {program} printed this twice: {key}")
        out[key] = value
    each = {k for k in out if isinstance(k, str) and k.isdigit()}
    bad = [k for k, form in WANTED.items() if not re.fullmatch(form, out.get(k, ""))] + [k for k in each if not re.fullmatch(r"silent \d+.*, pace \d+.*, head \d+.*, course \d+.*", out[k])]
    if bad or len(each) != 27 or out.keys() - each != WANTED.keys():
        sys.exit(f"NO REPORT, {program} is not whole: {bad}, {len(each)} encounters")
    return out


def same(a, b):
    """The first program says "fewer than 10 cases" where the second gives the number"""
    return a == b or (a == FEW and re.match(r"\d cases", b)) or (b == FEW and re.match(r"\d cases", a))


def split(text):
    """Near, far and those left out must be all listeners of the main question"""
    out = {}
    for q in ("silent", "head"):
        n = [re.search(rf"^{q} {x}: (\d+) cases, \d+ encounters, [+-]{X} \[[+-]{X}, [+-]{X}\]$", text, re.M) for x in ("near", "far")]
        d = re.search(rf"^{q}: dropped (\d+) of (\d+) \(no match (\d+), unknown distance (\d+)\)$", text, re.M)
        if not all((*n, d)): sys.exit(f"NO REPORT, the split has no whole {q}")
        near, far, dropped, total, match, unknown = map(int, (n[0][1], n[1][1], *d.groups()))
        if near + far + dropped != total or match + unknown != dropped or total != int(one[q, "main"].split()[0]): sys.exit(f"NO REPORT, the split does not add up for {q}")
        out[q] = total
    if len([x for x in text.splitlines() if x.strip()]) != 6: sys.exit("NO REPORT, the split has other lines than six")


rehearsal = A.startswith("REHEARSAL")
if rehearsal == A.startswith("The true moments") or (F.resolve().name == "scored") == rehearsal: sys.exit("NO REPORT, this is a rehearsal in the folder of the score, or the other way round")
one, two = lines(A, "answer.py"), lines(B, "second.py")
split(C)
TEXT = ["REHEARSAL, NOT A RESULT\n"] if rehearsal else []


def print(text=""):  # nothing leaves this program before the whole text is there
    TEXT.append(text)


def done():
    text = "\n".join(TEXT) + "\n"
    if len(text) > 65000: sys.exit(f"NO REPORT, {len(text)} characters are too many for one comment")
    sys.stdout.write(text)
    sys.exit()


def raw():
    for title, text in (("The first program, `answer.py`, everything it printed", A), ("The second program, `second.py`, everything it printed", B)):
        print(f"\n<details><summary>{title}</summary>\n\n```text\n{text.strip()}\n```\n\n</details>")


other = [(k if isinstance(k, str) else ", ".join(k), one.get(k, "nothing"), two.get(k, "nothing")) for k in dict.fromkeys((*one, *two)) if not same(one.get(k, ""), two.get(k, ""))]
if other:
    print(f"**{'Rehearsed' if rehearsal else 'Scored once, as agreed'}, from `b3a80b1bfc`. The two programs do not agree in {len(other)} of {len(one)} lines, so nothing is read from it yet.** Both outputs are below as they were printed.\n\n| Line | First program | Second program |\n| --- | --- | --- |")
    for n, a, b in other[:20]: print(f"| {n} | {a} | {b} |")
    raw()
    done()
ASK = {"silent": "Do more or fewer of them stop being heard where they were?", "pace": "Do they click faster or slower?", "head": "Does their loudness change more or less?", "course": "Does their direction, as heard at the recorder, turn towards the caller's or away from it?"}
UNIT = {"silent": (100, "in 100 listeners", 1), "pace": (100, "%", 1), "head": (1, "dB", 2), "course": (1, "of the course score", 2)}
WORDS = {  # the reading as the plan calls it, and the rule behind it
    "already under way before the coda": "**“Already under way before the coda.”** The looks before the coda show a change of the same sign and at least half the size. This test cannot tell an answer from it",
    "a change that hangs on one encounter": "**“A change that hangs on one encounter.”** Without it less than half is left, or the sign turns",
    "a change only after callers known by the place and the hour": "**“A change only after callers known by the place and the hour.”** After callers with pulses alone less than half is left, or the sign turns",
}
CHANGE = {
    "falls silent more often": "more of them are no longer heard where they were, silent or gone to the side", "falls silent less often": "fewer of them fall silent or go to the side",
    "clicks more slowly": "they click more slowly", "clicks faster": "they click faster",
    "its loudness changes more": "their loudness changes more", "its loudness changes less": "their loudness changes less",
    "turns towards the caller": "their direction, as heard at the recorder, turns towards the caller's",
    "turns away from the caller": "their direction, as heard at the recorder, turns away from the caller's",
}
SHARED = {  # plan.md, "The strongest rival" and "Where codas stand close together"
    "silent": "If both whales shared a change of 10 in 100 that grows within the last half minute before the coda, it would be read as an answer in 58% of tries, in 77% if it sits only where codas stand close together",
    "pace": "If both whales went on for hours to click 6% slower from each quarter of a minute to the next, it would be read as an answer in 4% of tries. A shared change that begins in the last minutes was not tried",
    "head": "If both whales shared a change of 0.7 dB that grows within the last half minute before the coda, it would be read as an answer in 61% of tries, in 89% if it sits only where codas stand close together",
    "course": "If a quarter of the whales kept turning to the caller for hours, it would be read as an answer in 1% of tries, in 6% if it sits only where codas stand close together. A turn that begins in the last minutes was not tried",
}
DEAF = {  # chosen_again.txt in our fork, codas added to the sound, and detector.txt of the plan, the worst case
    "silent": "The detector alone gave +0.2 in 100 listeners when we added codas to the sound. If every coda made it 10 dB deafer for its seconds it would be +2.0, if it lost all other clicks of these seconds +6.9",
    "pace": "The detector alone gave 0.0% when we added codas to the sound. If every coda made it 10 dB deafer for its seconds it would be -0.2%, if it lost all other clicks of these seconds -1.0%",
    "head": "The detector alone gave 0.00 dB when we added codas to the sound. If every coda made it 10 dB deafer for its seconds it would be +0.3 dB",
    "course": "What the detector alone does to the course was not measured. The choice of the rows alone gives +0.004 (-0.010 to +0.018)",
}
num = lambda s: float(s)
line = re.compile(r"(\d+) cases, (\d+) encounters: ([+-][\d.]+) \(95% ([+-][\d.]+) to ([+-][\d.]+)\) beside the usual ([+-][\d.]+), p ([\d.]+)")


def part(q):
    m = re.search(rf"^{q} \([^\n]*?\): (.*?), corrected ([\d.]+)\n  READING: (.*?)\n(.*?)(?=^\S|\Z)", A, re.M | re.S)
    n, e, x, low, high, usual, p = map(num, line.match(m[1]).groups())
    return dict(n=int(n), e=int(e), x=x, low=low, high=high, usual=usual, p=p, corrected=num(m[2]), reading=m[3], rest=m[4])


def change(r):
    """A change in the words of the plan since 27 December, 03:01 UTC: the course is a direction, not a distance"""
    what, *rest = r[len("A CHANGE: "):].split(", ", 1)
    return ", ".join([CHANGE[what], *rest])


def words(j):
    r = j["reading"]
    if r == "cannot tell":  # three ways lead there
        if j["p"] <= .05: return f"**Cannot tell.** Alone its *p* is {j['p']:.3f}, but four questions were asked, and corrected for that it is no proof"
        if j["low"] <= 0 <= j["high"]: return "**Cannot tell.** The interval holds both no change and one that would matter"
        return f"**Cannot tell.** The interval leaves out no change, but *p* from the moved moments is {j['p']:.3f}"
    if r in WORDS: return WORDS[r]
    if r.startswith("no change larger than"): return f"**{r[0].upper()}{r[1:]}**"
    assert r.startswith("A CHANGE"), r
    return f"**A change: {change(r)}**"


def size(q, r):
    f, unit, d = UNIT[q]; g = lambda v: f"{v * f:+.{d}f}"
    return f"{g(r['x'])} {unit} ({g(r['low'])} to {g(r['high'])})"


def alone(q):
    m, (f, unit, d) = re.search(r"without (\S+), the encounter that carries most of it: ([+-][\d.]+)", got[q]["rest"]), UNIT[q]
    return f". The change itself without {m[1]}, the encounter that carries most of it: {num(m[2]) * f:+.{d}f} {unit}" if m else ""


got = {q: part(q) for q in ASK}
look = lambda m: dict(x=num(m[3]), low=num(m[4]), high=num(m[5]))
unseen = {q: line.search(re.search(rf"moments never looked at before, {q}: (.*)", A)[1]) for q in ASK if re.search(rf"moments never looked at before, {q}: \d", A)}
yes = [q for q in ASK if got[q]["reading"].startswith("A CHANGE")]
alike = lambda q: f"{q} {size(q, look(unseen[q]))}" if q in unseen else f"{q} fewer than 10 cases"
print(f"**{'Rehearsed' if rehearsal else 'Scored once, as agreed'}, from `b3a80b1bfc`.** " + ("**After another whale's coda the clicks of hunting whales are not as usual: " + "; ".join(change(got[q]["reading"]) for q in yes) + ". This is a link in time, no proof that they heard it.** At the 341 moments that the plan does not mark as looked at before: " + ", ".join(map(alike, yes)) + ". Whether that is enough, @sergey-nechaev's `unseen.py` says by the plan's rule, once, after this." if yes else "**No answer of a hunting whale to a coda is shown.**"))
print("\nBoth outputs are below as they were printed. The table is about all 445 moments. 341 of them are not marked in the plan as looked at before, they stand apart under it. 265 of these begin 140 s or more from every row that was looked at, asked here or not: @sergey-nechaev's second program gives them, once, after this.")
print(f"\n| After another whale's coda | Seen less the usual (95%) | *p*, corrected | By the rule |\n| --- | --- | ---: | --- |")
for q in ASK: print(f"| **{q}** · {ASK[q]} ({got[q]['n']} cases, {got[q]['e']} encounters) | {size(q, got[q])} | {got[q]['corrected']:.3f} | {words(got[q])} |")
print()
for q in yes:  # the four things that the plan promises beside a change
    m = line.search(re.search(r"after callers with pulses: (.*)", got[q]["rest"])[1])
    print(f"- **Beside the change of {q}, as the plan promises.** After callers with pulses alone: {size(q, look(m))}, p {m[7]}. {SHARED[q]}. {DEAF[q]}." + (" Whether the same rows change before the coda too: @sergey-nechaev's `same_rows.py`, once, after this." if q in ("silent", "head") else ""))
print(f"- **Two programs.** The second, written by another model from the text alone, gives the same in all {len(one)} lines that both print, to the last printed digit: numbers, readings, controls, each encounter.")
print("- **At the 341 moments alone:** " + ", ".join(map(alike, ASK)) + ".")
for q in ASK:
    first = got[q]["rest"].strip().split("\n")[0].strip(); m = line.search(first)
    print(f"- **{q}, before the coda** (the closest look): " + (size(q, look(m)) + f", p {m[7]}" if m else first) + alone(q))
print("\n**What this score could have found,** in 200 tries each with [planted answers](https://github.com/sergey-nechaev/whales2human/blob/be9fcb3ba34a8558bd3a6253c3b56cbff2c1d1bc/experiments/coda-answer/plan.md#what-could-this-study-detect): one listener in ten that falls silent in 72%, all clicking 10% slower in 76% (put right after @raphaelorlev in #3558), one in ten that changes by 10 dB in 68%, 40 of 100 whales that turn straight to the caller in 90%. If whales answer only the first coda of a bout, one in ten that falls silent is found in 16%.")
print("\nNear and far listeners, without a vote (rule of #3312):\n\n```text\n" + C.strip() + "\n```")
print("\n**Who was not asked.** A listener must be 15 degrees or more from the caller. @solucas1 [counted from our table](https://github.com/DenisSergeevitch/whales2human/pull/3198#issuecomment-8109910050), @sergey-nechaev and we get the same: of the whales less than 500 m from the caller 78% are nearer in direction than that, from 500 m to 1 km 55%, from 1 to 2 km 12%. So nothing here speaks about whales right beside the caller. The near part of our split has the same gap: 117 of 437 pairs under 2 km (27%) are not asked.")
print("\n**Silent, or gone to the side.** A whale that swims more than 3 degrees aside looks silent here, although every click of it is heard (@raphaelorlev in #3823). This score cannot tell the two apart. @sergey-nechaev's `aside.py` asks that by [the rule in the plan](https://github.com/sergey-nechaev/whales2human/blob/be9fcb3ba34a8558bd3a6253c3b56cbff2c1d1bc/experiments/coda-answer/plan.md#silent-or-gone-to-the-side), once, after this. It is a help and no proof: in his simulation whales that went aside pass for silent ones at 9 of 168 moves, and the clicks of a neighbour can hide a real silence (@raphaelorlev in #3948), there at 21 of 170 moves at most.")
print("\n**What the course is.** A direction heard at one recorder, not a distance. @abarsegov [worked out two paths](https://github.com/DenisSergeevitch/whales2human/pull/3198#issuecomment-8110347277) with the same directions and the same vote, one ends 9 m farther from the caller and the other 55 m closer.")
print("\n**Two looks at these recordings before the score.** On 27 December, for the page of #4066, we compared the times and directions of our lists of calls at the two later recorders with our table of quick rows of clicks. Five flagged rows lie within half a second of a call, two of them within 8 degrees of its direction. Of the 445 calls asked here two have a flagged row beside them, the same one, 26 degrees away. No listener and nothing that this score measures was read. And @crimeacs [says](https://github.com/DenisSergeevitch/whales2human/pull/4254) that 44 of the 129 recordings asked here were in a study of his of the echoes of each whale over a whole recording, at no call and at no moment. No row, rule or limit was changed after either: all of it was fixed on 26 December.")
raw()
done()
