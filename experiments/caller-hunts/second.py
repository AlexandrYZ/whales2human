"""A second count of the calls, the silence around them and the hunts beside them. Written from the rules of plan.md in plain loops, it shares nothing with callers.py but its tables.

python3 second.py FOLDER HOSTS.csv     the calls laid into other recordings (columns recorder, recording, host, seconds; `callers.py hosts` writes such a file)
python3 second.py FOLDER               the calls where they are. Refused before 28 December 2026, 12:00 UTC"""
import csv, datetime, math, pathlib, statistics, sys
if "--help" in sys.argv or len(sys.argv) not in (2, 3): print(__doc__); raise SystemExit
import duckdb
HERE, FOLDER = pathlib.Path(__file__).resolve().parent, pathlib.Path(sys.argv[1])


def way(bearing, height): b, h = math.radians(bearing), math.radians(height); return math.cos(h) * math.cos(b), math.cos(h) * math.sin(b), math.sin(h)
def length(v): return math.sqrt(sum(x * x for x in v))
def norm(v): return tuple(x / length(v) for x in v)
def angle(u, v): return math.degrees(math.acos(max(-1.0, min(1.0, sum(x * y for x, y in zip(u, v))))))


# rule 1
calls, last = [], None
for r in sorted(csv.DictReader(open(HERE / "rows.csv")), key=lambda r: (r["recorder"], r["recording"], float(r["first"]))):
    where, u, a, z = (r["recorder"], r["recording"]), way(float(r["bearing"]), float(r["height"])), float(r["first"]), float(r["last"])
    for c in calls:
        if c["where"] == where and a - c["z"] < 60 and angle(c["rows"][-1], u) < 10: c["z"] = max(c["z"], z); c["rows"].append(u); c["asked"] |= r["asked"] == "1"; break
    else: calls.append(dict(where=where, a=a, z=z, rows=[u], asked=r["asked"] == "1", seconds=float(r["seconds"] or 0)))
calls = [c for c in calls if c["asked"]]; print(len(calls), "calls")
if len(sys.argv) == 3: host = {(r["recorder"], r["recording"]): (r["host"], float(r["seconds"])) for r in csv.DictReader(open(sys.argv[2]))}; calls = [c for c in calls if c["where"] in host]
elif datetime.datetime.now(datetime.timezone.utc) < datetime.datetime(2026, 12, 28, 12, tzinfo=datetime.timezone.utc): raise SystemExit("Not before 28 December 2026, 12:00 UTC, and only after the outputs of T-3198 are public.")
else: host = {c["where"]: (c["where"][1], c["seconds"]) for c in calls}


# rule 2
def heard(where):
    recorder, name = where[0], host[where][0]; con = duckdb.connect(); con.sql("set memory_limit='400MB'"); con.sql("set threads=1")
    for file, only in ((recorder, "true"), ("blake-codas-clicks", f"recorder = '{recorder}'")):
        got = con.execute(f"select second, bearing, height, khz, echo from '{FOLDER / file}.parquet' where recording = ? and {only} order by second", [name]).fetchall()
        if got: break
    else: return None
    rows = [(float(r["first"]), float(r["last"]), way(float(r["bearing"]), float(r["height"]))) for r in csv.DictReader(open(HERE / "rows.csv")) if (r["recorder"], r["recording"]) == where]; out = []
    for t, b, h, khz, echo in got:
        if khz < 4.6 and not echo:
            u = way(b, h)
            if not any(a - .01 <= t <= z + .01 and angle(u, w) < 6 for a, z, w in rows): out.append((float(t), u))
    return out


# rules 3 and 4
def is_steady(clicks, u, s):
    here = [(t, v) for t, v in clicks if s <= t < s + 15 and angle(v, u) < 13]; others = [sum(angle(v, w) < 3 for _, w in here) - 1 for _, v in here]; left = list(range(len(here)))
    while left:
        k = max(left, key=lambda i: (others[i], -i))
        if others[k] < 8: return False
        near = [w for _, w in here if angle(here[k][1], w) < 3]; whale = norm([statistics.median(w[j] for w in near) for j in range(3)])
        if angle(whale, u) < 10:
            times = [t for t, v in here if angle(v, whale) < 3]; times = [t for i, t in enumerate(times) if i == 0 or t - times[i - 1] > .12]; gaps = [y - x for x, y in zip(times, times[1:])]; good = 0
            for i, g in enumerate(gaps): m = statistics.median(gaps[max(0, i - 5):i + 6]); good += .3 < m < 2 and abs(g / m - 1) < .25
            if good >= 8: return True
        left = [i for i in left if i != k and angle(here[i][1], whale) >= 6]
    return False


# rules 5 to 7
count = dict.fromkeys(("with room", "out of silence", "a hunt begins", "silent after", "a hunt had ended"), 0); known = {}
for c in calls:
    a, z, end = c["a"], c["z"], int(host[c["where"]][1])
    if a < 45 or z + 45 > end: continue
    if c["where"] not in known: known[c["where"]] = heard(c["where"])
    if known[c["where"]] is None: continue
    u = norm([sum(r[j] for r in c["rows"]) for j in range(3)]); steady = [s for s in range(int(a) - 46, int(z) + 47) if a - 45 <= s and s + 15 <= z + 45 and is_steady(known[c["where"]], u, s)]; count["with room"] += 1
    if not any(s + 15 <= z + 2 for s in steady): count["out of silence"] += 1; count["a hunt begins"] += any(z + 2 <= s <= z + 30 for s in steady)
    if not any(s >= a - 2 for s in steady): count["silent after"] += 1; count["a hunt had ended"] += any(s + 15 <= a - 2 for s in steady)
print(", ".join(f"{k} {v}" for k, v in count.items()))
