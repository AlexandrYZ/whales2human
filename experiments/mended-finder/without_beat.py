"""python3 without_beat.py HEARD.csv OUT-FOLDER: the count of T-4255 (../one-against-four) without the lines that are the sounder's beat.

HEARD.csv is the table of T-4601 (experiments/sounder-beat/heard.csv): in which recording the beat was heard, and its gap.
A line, turned line or tail within 3 ms of the gap goes, in recordings with the beat only. Then the page's own program counts, nothing in it is changed.
A recording is "clean" if it has at least 5 lines and few turned ones, so some recordings lose their place with their lines.
The cleaning cannot be counted again without the sound: a beat's lines stay in its row "lines gone".
"""
import contextlib, csv, io, pathlib, shutil, sys
sys.path.insert(0, "../one-against-four"); import count_four as c

heard, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); new = pathlib.Path("../one-against-four/new")
gap = {r["recording"]: 1000 * float(r["gap"]) for r in csv.DictReader(open(heard)) if float(r["strength"]) > 0}; key = lambda r: f"{r['recorder']}_{r['stamp']}"; beat = lambda r: key(r) in gap and abs(float(r["ms"]) - gap[key(r)]) <= 3


def write(name, R): w = csv.DictWriter(open(out / f"{name}.csv", "w", newline=""), R[0]); w.writeheader(); w.writerows(R)


for f in new.glob("*"): shutil.copy(f, out)
gone = {}
for name in ("lines", "back", "tails"): R = c.table(new, name); gone[name] = [r for r in R if beat(r)]; write(name, [r for r in R if not beat(r)]); print(f"{name}: {len(gone[name])} of {len(R)} rows are the beat")
R = c.table(new, "recordings")
for r in R:
    for column, name, look in (("lines", "lines", "1"), ("turned", "back", "1"), ("lines_twice", "lines", "2"), ("turned_twice", "back", "2")):
        if r[column]: r[column] = int(r[column]) - sum(key(q) == key(r) and q["look"] == look for q in gone[name])
write("recordings", R); text = []
for folder in (new, out):
    with contextlib.redirect_stdout(io.StringIO()) as s: c.main(folder)
    text.append(s.getvalue().splitlines())
    d = c.Tables(folder); print({True: "\nas on the page", False: "\nwithout the beat"}[folder == new]); [print("  tail against steepness (height over period squared, asked afterwards): %+.2f, chance %.5f" % c.waves(s)) for s in [c.sea(type("T", (), dict(tails=d.tails, clean=d.clean, weather={k: dict(v, steep=float(v["height"]) / float(v["period"]) ** 2) for k, v in d.weather.items()})), "steep")]]
print("\nEvery line of the count that changes, as on the page (-) and without the beat (+)")
for a, b in zip(*text):
    if a != b: print("-", a); print("+", b)
if len(text[0]) != len(text[1]): print("the two counts have not the same number of lines:", len(text[0]), len(text[1]))
