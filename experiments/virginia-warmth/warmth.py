"""Does the double click of Virginia Canyons follow the temperature at the sea floor?

python3 warmth.py water WATER            temperature at 212 and 257 m from two moorings off North Carolina, 2024 and 2025, for the power
python3 warmth.py power TRAINS WATER     what the test finds when an effect is planted. No temperature of Virginia Canyons is read
python3 warmth.py check                  can the thermometer be read? Prints yes or no, no value
python3 warmth.py read OUT               the thermometer of every hour. Only after the plan is public
python3 warmth.py score TRAINS OUT       the planned test and what is told beside it

TRAINS holds virginia-measured.csv, listed-measured.csv and fresh-measured.csv of T-3654."""
import collections, csv, datetime as dt, io, json, pathlib, re, sys, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np

STATIONS = {"VAC2018-510": ("ar040-vac-55144", 212), "VAC2019-510": ("ar049-vac-5144", 257)}     # folder of the echosounder, depth in m
ARCHIVE, FOLDER = "https://noaa-wcsd-pds.s3.amazonaws.com/", "data/raw/Stationary_Recorder/ADEON/"
MOORINGS = "https://erddap.dataexplorer.oceanobservatories.org/erddap/tabledap/"
WEAK, STRONG = -0.030, -0.055       # change of a period per degree in the literature, weakest and strongest
BLOCK, DRAWS = 7, 2000              # nights in a block, blocks drawn again
CHANCE = 0.012                      # slope of pairs from one place that borrowed water reaches by chance in 5 of 100 trials, see `power`


def fetch(url, first=None):
    for k in range(5):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers={"Range": f"bytes=0-{first - 1}"} if first else {}), timeout=150).read()
        except urllib.error.HTTPError as e:
            if e.code == 404: return b""
        except OSError: pass
        time.sleep(2**k)
    raise OSError(url)


def days(text, form): return dt.datetime.strptime(text, form).replace(tzinfo=dt.timezone.utc).timestamp() / 86400


# ---- clicks

def trains(folder):
    """The double trains of March to July, each once, by recorder: time in days, night, hour from noon UTC, bearing, log of gap and pace"""
    seen, out = {}, {}
    for f in ("virginia", "listed", "fresh"):
        for r in csv.DictReader(open(pathlib.Path(folder) / f"{f}-measured.csv")):
            if r["role"] != "usual" and float(r["twin"]) > 0.2 and float(r["third"]) < 0.1 and "03" <= r["recording"][4:6] <= "07": seen[r["recorder"], r["recording"], r["first"], r["bearing"]] = r
    for n in STATIONS:
        x = [r for k, r in sorted(seen.items()) if k[0] == n]; t = np.array([days(r["recording"], "%Y%m%dT%H%M%SZ") + float(r["first"]) / 2880 for r in x]); noon = t - 0.5
        out[n] = dict(t=t, night=np.floor(noon) - np.floor(noon.min()), hour=noon % 1 * 24, bearing=np.array([float(r["bearing"]) for r in x]), gap=np.log([float(r["twin_ms"]) for r in x]), pace=np.log([float(r["interval"]) for r in x]))
    return out


# ---- the test

def season(s, how):
    """What is taken out before the slope: the hour, and the date as a curve or as a level of its own for every 14 nights"""
    hour, d = (s["hour"] - s["hour"].mean()) / 6, (s["night"] - s["night"].mean()) / 30
    if how == "curve": return np.c_[np.ones(len(d)), hour, d, d * d]
    return np.c_[np.eye(int(s["night"].max() // 14) + 1)[(s["night"] // 14).astype(int)], hour]


def rest(v, a): return v - a @ (np.linalg.pinv(a) @ v)


def slope(parts, rng):
    """One slope for both recorders, each weighted by its scatter, and 1.96 standard errors from drawing blocks of 7 nights again. parts: (clicks, temperature, season, night)"""
    xy, xx = [], []
    for y, c, a, night in parts:
        y, c = rest(y, a), rest(c, a); w = (len(y) - np.linalg.matrix_rank(a)) / (y @ y); b = (night // BLOCK).astype(int); xy.append(w * np.bincount(b, y * c)[np.unique(b)]); xx.append(w * np.bincount(b, c * c)[np.unique(b)])
    xy, xx = np.concatenate(xy), np.concatenate(xx); k = rng.integers(len(xy), size=(DRAWS, len(xy))); return xy.sum() / xx.sum(), 1.96 * (xy[k].sum(1) / xx[k].sum(1)).std()


def shifted(ys, s, series, how, b):
    """Share of wrong dates that give a slope as low: the temperature of both recorders moved by whole days, 7 or more, wherever the record still covers the trains"""
    each = []
    for n in s:
        a = season(s[n], how); y = rest(ys[n], a); w = (len(y) - np.linalg.matrix_rank(a)) / (y @ y); t, c = series[n]; v = []
        for d in range(-250, 251):
            at = s[n]["t"] + d
            if abs(d) >= 7 and at.min() >= t[0] and at.max() <= t[-1]: z = rest(np.interp(at, t, c), a); v.append((w * y @ z, w * z @ z))
        each.append(np.array(v))
    if min(map(len, each)) == 0: return np.nan, 0
    p, q = each; m = (p[:, None, 0] + q[None, :, 0]) / (p[:, None, 1] + q[None, :, 1]); return float((m <= b).mean()), m.size


def verdict(b, e, b14, e14, p):
    if b + e < 0 and b14 + e14 < 0 and p < 0.05: return "IT FOLLOWS, AS STRONGLY AS THE SOUNDS OF FISH" if b - e <= WEAK and b + e >= STRONG else "IT FOLLOWS, BUT WEAKER OR STRONGER THAN THE SOUNDS OF FISH"
    return "IT DOES NOT FOLLOW AS THE SOUNDS OF FISH DO" if b + e >= 0 and b - e > WEAK else "UNCLEAR"


def judge(ys, s, series, rng):
    r = [slope([(ys[n], np.interp(s[n]["t"], *series[n]), season(s[n], how), s[n]["night"]) for n in s], rng) for how in ("curve", "14")]
    p, _ = shifted(ys, s, series, "curve", r[0][0]); return r, p, verdict(*r[0], *r[1], p)


def same_place(ys, s, series, rng):
    """Slope over pairs of trains from one direction, at most 5 degrees apart, 1 to 7 nights apart: difference against difference"""
    a, b, block = [], [], []
    for m, n in enumerate(s):
        c, night, near = np.interp(s[n]["t"], *series[n]), s[n]["night"], abs((s[n]["bearing"][:, None] - s[n]["bearing"] + 180) % 360 - 180) <= 5; apart = night[:, None] - night
        i, j = np.nonzero(near & (apart >= 1) & (apart <= 7)); a.append(ys[n][i] - ys[n][j]); b.append(c[i] - c[j]); block.append(night[j] // BLOCK * 2 + m)
    a, b = np.concatenate(a), np.concatenate(b); _, i = np.unique(np.concatenate(block), return_inverse=True); xy, xx = np.bincount(i, a * b), np.bincount(i, b * b); k = rng.integers(len(xy), size=(DRAWS, len(xy)))
    return xy.sum() / xx.sum(), 1.96 * (xy[k].sum(1) / xx[k].sum(1)).std(), len(a)


# ---- power, with the water of another place and other years

def water(out):
    v = "sea_water_temperature_profiler_depth_enabled"; got = collections.defaultdict(list); jobs = [(m, z, y, a) for m in ("cp14nepm", "cp14sepm") for z in (212, 257) for y in (2024, 2025) for a in range(4, 12)]
    def one(j):
        m, z, y, a = j; return j, fetch(MOORINGS + f"ooi-{m}-wfp01-03-ctdpfk000.csv?" + urllib.parse.quote(f"time,z,{v}&z>={-z - 3}&z<={-z + 3}&time>={y}-{a:02d}-01&time<{y}-{a + 1:02d}-01", safe="=&,")).decode()
    with ThreadPoolExecutor(4) as pool:
        for (m, z, y, a), text in pool.map(one, jobs):
            per = collections.defaultdict(list)
            for r in list(csv.reader(io.StringIO(text)))[2:]:
                if r[2] != "NaN": per[r[0][:16]].append(float(r[2]))
            got[m, z, y] += [(days(k, "%Y-%m-%dT%H:%M"), float(np.mean(c))) for k, c in per.items()]
    pathlib.Path(out).mkdir(exist_ok=True); json.dump([[m, z, y, sorted(x)] for (m, z, y), x in got.items()], open(pathlib.Path(out) / "water.json", "w"))
    for (m, z, y), x in sorted(got.items()): print(m, z, "m", y, len(x), "profiles, spread inside a month", " ".join(f"{np.std(c):.2f}" for a in range(4, 12) for c in [[c for t, c in x if (dt.datetime(1970, 1, 1) + dt.timedelta(days=t)).month == a]] if len(c) > 60))


def borrowed(s, sea, rng, share):
    """For each recorder the record of a mooring, begun on a random day, moved to the dates of the trains"""
    series = {}
    for n in s:
        while n not in series:
            m, z, y, x = sea[rng.integers(len(sea))]; t, c = np.array(x).T; room = np.ptp(t) - np.ptp(s[n]["t"])
            if z != STATIONS[n][1] or room < 0: continue
            t = t - t[0] - rng.uniform(0, room) + s[n]["t"].min(); i = np.searchsorted(t, s[n]["t"]).clip(1, len(t) - 1)
            if (np.minimum(abs(t[i] - s[n]["t"]), abs(t[i - 1] - s[n]["t"])) < 1).mean() > 0.9: series[n] = t, c.mean() + share * (c - c.mean())
    return series


def trial(job):
    seed, folder, sea, what, share, effects = job; rng = np.random.default_rng(seed); s = trains(folder); out = []
    for _ in range(500):
        series = borrowed(s, sea, rng, share); row = []
        for e in effects:
            now, ys = {}, {}
            for n in s:
                c = np.interp(s[n]["t"], *series[n]); y = s[n][what] + e * (c - c.mean()); keep = (y >= np.log(1.5)) & (y < np.log(3)) if what == "pace" else np.ones(len(y), bool); now[n] = {k: v[keep] for k, v in s[n].items()}; ys[n] = y[keep]     # a train outside 1.5 to 3 s would not be in the list
            r, p, v = judge(ys, now, series, rng); row.append((r[0][0], r[0][1], v))
        out.append(row)
    return out


def power(folder, out):
    sea = json.load(open(pathlib.Path(out) / "water.json")); s = trains(folder); effects = (0, WEAK, -0.04, STRONG)
    for n in s: print(n, len(s[n]["t"]), "double trains from March to July on", len(set(s[n]["night"])), "nights")
    rng = np.random.default_rng(3); gap = {n: s[n]["gap"] for n in s}; r = [same_place(gap, s, borrowed(s, sea, rng, 1), rng) for _ in range(2000)]
    print(f"{r[0][2]} pairs from one place: by chance their slope lies within {100 * np.percentile([abs(b) for b, _, _ in r], 95):.1f}% per degree in 95 of 100 trials")
    for what in ("gap", "pace"):
        for share in (1, 0.6):
            with ProcessPoolExecutor(4) as pool: rows = [r for v in pool.map(trial, [(k, folder, sea, what, share, effects) for k in range(4)]) for r in v]
            print(f"\n{what}, spread of the borrowed water x {share}, {len(rows)} trials")
            for j, e in enumerate(effects):
                c = collections.Counter(r[j][2] for r in rows); print(f"  planted {100 * e:+.1f}% per degree: slope found {100 * np.median([r[j][0] for r in rows]):+.1f} +- {100 * np.median([r[j][1] for r in rows]):.1f} | " + ", ".join(f"{k} {v / len(rows):.0%}" for k, v in c.most_common()), flush=True)


# ---- the thermometer

def celsius(head):
    """Temperature from the head of the first ping of a file (ASL AZFP), after echosounder.py of T-2135"""
    if len(head) < 124 or head[:2] != b"\xfd\x02": return None
    v = 2.5 * int.from_bytes(head[118:120], "big") / 65535; r = np.log((525 + 3000 * v) / (1.874 - v)); return float(1 / (1.466e-3 + 2.38809e-4 * r + 1.00335e-7 * r**3) - 273.15)


def files(folder):
    out, token = [], None
    while True:
        q = {"list-type": "2", "prefix": f"{FOLDER}{folder}/AZFP/", **({"continuation-token": token} if token else {})}; x = fetch(ARCHIVE + "?" + urllib.parse.urlencode(q)).decode()
        out += re.findall(r"<Key>([^<]*/\d{8}\.01A)</Key>", x); m = re.search(r"<NextContinuationToken>([^<]*)", x)
        if not m: return sorted(out)
        token = m.group(1)


def check():
    for n, (folder, _) in STATIONS.items():
        k = files(folder); good = 0
        for f in k[100:2100:200]:
            h = fetch(ARCHIVE + urllib.parse.quote(f), 124); c = celsius(h); good += c is not None and 0 < c < 30 and "".join(f"{int.from_bytes(h[i:i + 2], 'big') % 100:02d}" for i in (12, 14, 16, 18)) == f[-12:-4]
        print(n, len(k), "files, one an hour;", good, "of 10 heads can be read, carry the hour of their name and give 0 to 30 degrees")


def read(out):
    pathlib.Path(out).mkdir(exist_ok=True)
    for n, (folder, _) in STATIONS.items():
        k = files(folder)
        with ThreadPoolExecutor(16) as pool: c = list(pool.map(lambda f: celsius(fetch(ARCHIVE + urllib.parse.quote(f), 124)), k))
        with open(pathlib.Path(out) / f"{n}-floor.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n"); w.writerow(["hour", "celsius"]); w.writerows((f"20{a[-12:-4]}", f"{b:.3f}") for a, b in zip(k, c) if b is not None)
        print(n, len(k), "files,", sum(b is None for b in c), "without a temperature")


def score(folder, out):
    s, rng, series = trains(folder), np.random.default_rng(1), {}
    for n in s:
        r = list(csv.DictReader(open(pathlib.Path(out) / f"{n}-floor.csv"))); series[n] = np.array([days(x["hour"], "%Y%m%d%H") for x in r]), np.array([float(x["celsius"]) for x in r]); c = np.interp(s[n]["t"], *series[n])
        print(f"{n}: {len(c)} double trains on {len(set(s[n]['night']))} nights, temperature 10/50/90% {np.percentile(c, 10):.1f}/{np.median(c):.1f}/{np.percentile(c, 90):.1f}, spread left after season and hour {rest(c, season(s[n], 'curve')).std():.2f}")
    calm = all(rest(np.interp(s[n]["t"], *series[n]), season(s[n], "curve")).std() < 0.4 for n in s)
    show = lambda b, e: f"{100 * b:+.1f}% per degree ({100 * (b - e):+.1f} to {100 * (b + e):+.1f})"
    for what in ("gap", "pace"):
        ys = {n: s[n][what] for n in s}; r, p, v = judge(ys, s, series, rng); v = "UNCLEAR, the water was too calm" if calm and v.startswith("IT DOES NOT") else v; print(f"\n{what}: {show(*r[0])}; every 14 nights with a level of their own {show(*r[1])}; wrong dates as low {p:.1%} of {shifted(ys, s, series, 'curve', r[0][0])[1]}"); print("  PLANNED TEST:" if what == "gap" else "  told beside it, too weak for a verdict:", v)
        for n in s: print(f"  {n} alone: {show(*slope([(ys[n], np.interp(s[n]['t'], *series[n]), season(s[n], 'curve'), s[n]['night'])], rng))}")
        b, e, m = same_place(ys, s, series, rng); print(f"  the same direction within 5 degrees, 1 to 7 nights apart, {m} pairs: {show(b, e)}" + (f"\n  SECOND TEST: {'ALSO' if b + e < 0 and b < -CHANCE else 'NOT SHOWN'} AT THE SAME PLACE" if what == "gap" else ""))

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("water", "power", "check", "read", "score"): sys.exit(__doc__)
    globals()[a[0]](*a[1:])
