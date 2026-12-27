"""Do hunting clicks begin from the direction of a call within 30 s after it? Sea-floor recorders at Blake Escarpment, all rules in plan.md.

python3 callers.py make LIST          writes rows.csv from the public list of T-3198
python3 callers.py calls              the calls asked: how many, where, how much room beside them. Reads no clicks
python3 callers.py fetch FOLDER       gets the public click tables named in inputs.csv and checks them, 220 MB
python3 callers.py gate FOLDER        what the test can see. Reads only recordings in which nobody has found a call
python3 callers.py rehearse FOLDER N  the whole score with every recording exchanged for one without a call, N times
python3 callers.py hosts K            which recording stands in for which in rehearsal K, for second.py
python3 callers.py score FOLDER       the score, once. Refused before 28 December 2026, 12:00 UTC. Not to be run before the outputs of T-3198 are public"""
import collections, concurrent.futures, csv, datetime, gzip, hashlib, math, pathlib, sys, urllib.request
if "--help" in sys.argv or len(sys.argv) < 2: print(__doc__); raise SystemExit
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
import steady as rule
from steady import CONE, beside, cosd, steady, unit

BOUT = 60                                                 # s: rows from one direction so close together are one call
KHZ = 4.6                                                 # a click is centred below, as in T-3198
ROW = 6.0                                                 # degrees: clicks so close to a row, while it lasts, belong to it and are no hunting
MOVES, DRAWS, LEVEL = 999, 2000, 0.05
HALF = 0.087                                              # half of what the tags show beyond the usual: (18.9% - 1.6%) / 2
FEW = 60, 12                                              # fewer calls out of silence, or encounters, decide nothing
OPENS = datetime.datetime(2026, 12, 28, 12, tzinfo=datetime.timezone.utc)
SEED, WAIT = 2152, (3, 15)                                # planted hunts begin so many s after the call: off Dominica 5 to 10 for the middle half
PLACES, WHALES, TRIES = 24, 2, 400                        # gate: recordings without a call for each with calls, whales of each for hunts, and made-up studies
FIELDS = ["recorder", "recording", "seconds", "first", "last", "gap", "bearing", "height", "asked", "caller", "closed"]


# ------------------------------------------------------------------ calls
def make(path):
    closed = {(r["path"].split("amar")[1][:3], r["path"].split("/")[-1].split(".")[1]) for r in csv.DictReader(open(HERE.parent / "adeon-coupling-files.csv")) if r["split"] == "held"}
    with open(HERE / "rows.csv", "w", newline="") as f:
        out = csv.DictWriter(f, FIELDS, lineterminator="\n"); out.writeheader()
        for r in csv.DictReader(open(path)):
            gap = (float(r["last"]) - float(r["first"])) / (int(r["clicks"]) - 1); asked = not r["out"]
            out.writerow({**{k: r[k] for k in FIELDS if k in r}, "gap": f"{gap:.3f}", "asked": int(asked), "caller": r["caller"] if asked else "", "closed": int((r["recorder"][-3:], r["recording"]) in closed)})


def rows(): return list(csv.DictReader(open(HERE / "rows.csv")))


def calls():
    """Rows from one direction, each beginning less than 60 s after the last one ended and within 10 degrees of it, are one call. It counts if T-3198 asks one of its rows."""
    by, out = collections.defaultdict(list), []
    for r in rows(): by[r["recorder"], r["recording"]].append(r)
    for key, some in sorted(by.items()):
        here = []
        for r in sorted(some, key=lambda r: float(r["first"])):
            u, a, z = unit(float(r["bearing"]), float(r["height"])), float(r["first"]), float(r["last"])
            old = next((b for b in here if a - b["z"] < BOUT and b["way"][-1] @ u > cosd(CONE)), None)
            if old is None: here.append(old := dict(key=key, a=a, z=z, way=[], gap=0, end=float(r["seconds"] or 0), asked=False, pulses=False, closed=r["closed"] == "1"))
            old["z"] = max(z, old["z"]); old["way"].append(u); old["gap"] = max(old["gap"], float(r["gap"])); old["asked"] |= r["asked"] == "1"; old["pulses"] |= r["caller"] in ("own pulses", "as its neighbour")
        out += [b for b in here if b["asked"]]
    out.sort(key=lambda b: (b["key"][1], b["a"])); day = [datetime.datetime.strptime(b["key"][1][:8], "%Y%m%d").toordinal() for b in out]
    for b, e in zip(out, np.cumsum([0] + [y - x > 2 for x, y in zip(day, day[1:])])):                 # dates at most two days apart are one encounter
        b["encounter"], b["u"] = int(e), sum(b["way"]) / np.linalg.norm(sum(b["way"]))
    return out


def has_room(b): return beside(np.zeros(max(int(b["end"] - rule.SPAN) + 1, 0), bool), b["a"], b["z"] - b["a"])[0, 0]


def number(x): return np.unique(np.array([str(k) for k in x]), return_inverse=True)[1]


# ------------------------------------------------------------------ clicks
def fetch(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for r in csv.DictReader(open(HERE / "inputs.csv")):
        path = folder / r["file"]
        if not path.exists(): urllib.request.urlretrieve(r["from"], path)
        print(r["file"], "as in inputs.csv" if hashlib.sha256(path.read_bytes()).hexdigest() == r["sha256"] else "IS ANOTHER FILE")


def clicks(folder, recorder, names):
    """Second, direction and whale number of every click, without surface echoes. Recordings that the first table lacks come from the second one."""
    import duckdb
    con = duckdb.connect(); con.sql("set memory_limit='400MB'"); con.sql("set threads=1"); out = {}
    for file, only in ((f"{recorder}.parquet", ""), ("blake-codas-clicks.parquet", f"recorder = '{recorder}' and ")):
        left = [n for n in names if n not in out]
        for i in range(0, len(left), 40):
            part = left[i:i + 40]
            q = con.execute(f"""select recording, second::double t, bearing::double b, height::double h, coalesce(whale, -1)::int w, khz < {KHZ} and not echo as good from '{folder / file}'
                where {only}recording in ({','.join('?' * len(part))}) order by recording, second""", part).fetchnumpy(); at, good = np.asarray(q["recording"]), np.asarray(q["good"]).astype(bool)
            for n in np.unique(at): k = (at == n) & good; out[str(n)] = np.asarray(q["t"])[k], unit(np.asarray(q["b"])[k], np.asarray(q["h"])[k]), np.asarray(q["w"])[k]
    return out


# ------------------------------------------------------------------ the count
def mover(flags, B, same):
    """The answers of every call where it is, and a function that moves the calls round the end of their recordings. Calls with one number in `same` move together."""
    table = [beside(f, (b["a"] + np.arange(int(b["end"]))) % b["end"], b["z"] - b["a"]) for f, b in zip(flags, B)]; end = np.array([len(x) for x in table]); start = np.r_[0, np.cumsum(end)[:-1]]; flat = np.concatenate(table); same = np.asarray(same)
    def moved(rng, n): return flat[start + 1 + (rng.random((n, same.max() + 1))[:, same] * (end - 1)).astype(int)]
    return flat[start].astype(int), moved


def most(k, n):
    """Upper end of the exact 95% interval of a share of k in n."""
    lo, hi = k / n, 1.0
    for _ in range(40): p = (lo + hi) / 2; lo, hi = (p, hi) if sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1)) > .025 else (lo, p)
    return hi


def judge(true, moved, group, rng):
    """true: calls x the 5 answers of steady.beside. moved(rng, n): n x calls x 5. group: the encounter of each call."""
    share = lambda x, i: x[..., i + 1].sum(-1) / np.maximum(x[..., i].sum(-1), 1); m = moved(rng, MOVES); usual = share(m, 1).mean(); hits = np.bincount(group, true[:, 2]); far = group != hits.argmax()
    p = lambda k: (1 + (share(m[:, k], 1) >= share(true[k], 1)).sum()) / (1 + MOVES)
    r = dict(silent=true[:, 1].sum(), hunts=true[:, 2].sum(), share=share(true, 1), usual=usual, p=p(np.ones(len(true), bool)), alone=p(far), after=true[:, 3].sum(), ended=true[:, 4].sum(), usual_ended=share(m, 3).mean(),
             encounters=len(set(group[true[:, 1] > 0])), hunted=(hits > 0).sum())
    d = np.bincount(group, true[:, 2] - true[:, 4].astype(float)); d = d[d != 0]; r["more"] = (1 + (rng.choice([-1, 1], (9999, len(d))) @ d >= d.sum() - 1e-9).sum()) / 10000      # more begin than end?
    n = np.bincount(group, true[:, 1]); pick = rng.integers(0, len(n), (DRAWS, len(n))); r["low"], r["high"] = np.percentile(hits[pick].sum(1) / np.maximum(n[pick].sum(1), 1) - usual, [2.5, 97.5])
    r["high"] = max(r["high"], most(int(r["hunts"]), max(int(r["silent"]), 1)) - usual)               # encounters drawn anew know nothing of hunts nobody saw
    return r


def reading(r, pulses):
    """The first that applies."""
    if r["silent"] < FEW[0] or r["encounters"] < FEW[1]: return "too few calls"
    if r["p"] > LEVEL: return "at most half the excess of Dominica" if r["high"] < HALF else "cannot tell"
    if r["alone"] > LEVEL: return "it hangs on one encounter"
    if pulses["p"] > LEVEL: return "not shown for callers with pulses alone"
    if r["more"] > LEVEL: return "calls stand beside hunts, before or after we cannot tell"
    return "the rule of Dominica holds here" + (", with at most half the excess" if r["high"] < HALF else "")


def ask(true, moved, B, rng): return judge(true, moved, number(b["encounter"] for b in B), rng)


def answer(true, moved, B, rng):
    """All calls, and those of callers with pulses alone."""
    k = np.array([b["pulses"] for b in B]); return ask(true, moved, B, rng), ask(true[k], lambda r, n: moved(r, n)[:, k], [b for b in B if b["pulses"]], rng)


# ------------------------------------------------------------------ gate
def free():
    """Recordings of the tables in which a whale was followed and nobody has found a row like a coda: seconds of each."""
    known = {(r["recorder"], r["recording"]) for f in (HERE / "rows.csv", HERE.parent / "blake-calls" / "test.csv", HERE.parent / "blake-calls" / "open.csv") for r in csv.DictReader(open(f))}
    return {name: {r["recording"]: float(r["seconds"]) for r in csv.DictReader(gzip.open(HERE.parent / "whale-minutes" / "recordings" / f"{name}.csv.gz", "rt")) if r["whales"] != "0" and (name, r["recording"]) not in known}
            for name in sorted({b["key"][0] for b in calls()})}


def hosts(B, F, rng, n):
    """For every recording with calls, n others of the same recorder without a call and long enough. Its calls stay together."""
    G = collections.defaultdict(list)
    for i, b in enumerate(B): G[b["key"]].append(i)
    out = []
    for key, ids in sorted(G.items()): ok = sorted(k for k, s in F[key[0]].items() if s >= max(B[i]["z"] for i in ids) + rule.SILENT + 1); out.append((key, ids, list(rng.choice(ok, min(n, len(ok)), replace=False))))
    return out


def turn(u, degrees, rng):
    s = np.cross(u, rng.normal(size=3)); return cosd(degrees) * u + np.sin(np.radians(degrees)) * s / np.linalg.norm(s)


def work(job):
    """One lot of recordings without calls. The calls of a recording are laid into them as they are, and calls of their lengths just before a hunt that begins there or just after one that ends.
    Two more for a whale that is simply there: at any moment at which it does not hunt, and at any moment before its first hunt."""
    folder, name, long, todo, lengths, seed = job; rng, other = np.random.default_rng(seed), np.random.default_rng([*seed, 1]); C = clicks(folder, name, sorted(long)); out = []
    for rec, (t, v, w) in C.items():
        end = long[rec]; out += [("none", g, [(steady(t, v, b["u"], end), {**b, "end": end}) for b in B]) for g, B in todo.get(rec, ())]; whales = [k for k in np.unique(w[w >= 0]) if (w == k).sum() >= 60]
        for kind in ("begins", "ends"):
            for k in rng.permutation(whales)[:WHALES]:
                g = v[w == k][:20] if kind == "begins" else v[w == k][-20:]; g = g.mean(0) / np.linalg.norm(g.mean(0)); f = np.flatnonzero(steady(t, v, g, end))
                for x in rng.choice(lengths, 4) if len(f) else ():
                    a = f[0] - rng.uniform(*WAIT) - x if kind == "begins" else f[-1] + rule.SPAN + rng.uniform(*WAIT); b = dict(a=a, z=a + x, end=end)
                    if has_room(b): out.append((kind, None, [(steady(t, v, turn(g, rng.uniform(0, 4), rng), end), b)]))
                if len(f) and (f[0] >= rule.SILENT + rule.APART or f[-1] + rule.SPAN + rule.SILENT + rule.APART <= end):
                    for x in other.choice(lengths, 4):
                        a = other.uniform(rule.SILENT, max(end - rule.SILENT - x, rule.SILENT + 1)); b = dict(a=a, z=a + x, end=end)
                        if has_room(b) and not ((f + rule.SPAN > a - rule.APART) & (f < a + x + rule.APART)).any():
                            y = [(steady(t, v, turn(g, other.uniform(0, 4), other), end), b)]; out.append(("there", None, y)); out += [("before", None, y)] if a < f[0] else []
    return out


def gate(folder):
    B = [b for b in calls() if has_room(b)]; rng = np.random.default_rng(SEED); F = free(); H = hosts(B, F, rng, PLACES); lengths = np.array([b["z"] - b["a"] for b in B]); jobs = []
    for name in F:
        todo = collections.defaultdict(list)
        for g, (key, ids, there) in enumerate(H):
            if key[0] == name: [todo[n].append((g, [B[i] for i in ids])) for n in there]
        for part in (sorted(F[name])[k:k + 25] for k in range(0, len(F[name]), 25)): jobs.append((folder, name, {n: F[name][n] for n in part}, {n: todo[n] for n in part if n in todo}, lengths, [SEED, len(jobs)]))
    with concurrent.futures.ProcessPoolExecutor(4) as pool: got = [x for part in pool.map(work, jobs) for x in part]
    none, laid = collections.defaultdict(list), collections.defaultdict(list)
    for kind, g, q in got: none[g].append(q) if kind == "none" else laid[kind].extend(q)
    answers = lambda q: np.array([beside(f, b["a"], b["z"] - b["a"])[0] for f, b in q], float); x = answers([y for some in none.values() for q in some for y in q]).sum(0)
    print(f"{len(B)} calls of {len(H)} recordings laid into recordings without a call ({sum(len(f) for f in F.values())} there are), each up to {PLACES} times:"
          f"\n  a hunt begins within 30 s after {x[2]:.0f} of {x[1]:.0f} out of silence ({x[2] / x[1]:.1%}), had ended within 30 s before {x[4]:.0f} of {x[3]:.0f} ({x[4] / x[3]:.1%})")
    for kind, j in (("begins", 1), ("ends", 3)): n = answers(laid[kind]); print(f"  calls laid beside a hunt that {kind}: {len(n)}, silent on the other side {n[:, j].mean():.0%}, and then the hunt is found {n[:, j + 1].sum() / n[:, j].sum():.0%}")
    def studies(words, seed, kinds, some=0):
        """kinds: the share of the calls that are taken from each kind of the laid ones."""
        said, seen, top = collections.Counter(), [], np.cumsum(list(kinds.values()))
        for k in range(TRIES):
            r = np.random.default_rng([SEED, k, *seed]); f, b, same = [], [], []
            for g, (key, ids, _) in enumerate(H):
                for i, y in zip(ids, none[g][r.integers(len(none[g]))]):
                    d = r.random(); kind = next((q for q, x in zip(kinds, top) if d < x), "")
                    if kind: y = laid[kind][r.integers(len(laid[kind]))]
                    f.append(y[0]); b.append({**B[i], **{q: y[1][q] for q in ("a", "z", "end")}}); same.append(f"{g} {i if kind else ''}")
            if some: keep = np.sort(r.permutation(len(b))[:some]); f, b, same = ([x[i] for i in keep] for x in (f, b, same))
            x, y = answer(*mover(f, b, number(same)), b, r); said[reading(x, y)] += 1; seen.append((x["silent"], x["share"], x["usual"]))
        s = np.mean(seen, 0); print(f"  {words}: {s[0]:.0f} out of silence, seen {s[1]:.1%}, usual {s[2]:.1%} | " + ", ".join(f"{w} {c / TRIES:.1%}" for w, c in said.most_common()), flush=True)

    print(f"\n{TRIES} made-up studies each. Begins, ends: share of the calls that are laid just before a hunt that begins, or just after one that ends")
    for some, begins, ends in [(0, b, e) for b, e in ((0, 0), (.03, 0), (.05, 0), (.075, 0), (.10, 0), (.15, 0), (.19, .02), (.10, .10), (.19, .19))] + [(80, b, 0) for b in (0, .05, .10, .19)]:
        studies(f"{f'{some} calls, ' if some else ''}begins {begins:.1%} ends {ends:.1%}", (some, int(1000 * begins), int(1000 * ends)), {"begins": begins, "ends": ends}, some)
    n = {k: answers(laid[k]).sum(0) for k in ("there", "before")}
    print(f"\nThe caller is simply there: a whale that hunts at another time of the recording, and its call says nothing. {TRIES} made-up studies each")
    for kind, words in (("there", "it calls at any moment at which it does not hunt"), ("before", "it calls at any moment before its first hunt of the recording")):
        print(f" {words}. {n[kind][0]:.0f} such calls: a hunt begins within 30 s after {n[kind][2] / n[kind][1]:.1%} of those out of silence, had ended within 30 s before {n[kind][4] / max(n[kind][3], 1):.1%}")
        for q, share in enumerate((.25, .5, .75, 1)): studies(f"{share:.0%} of the calls", (0, 0, 0, q, len(kind)), {kind: share})


# ------------------------------------------------------------------ score
def report(folder, B, names, rng, brief=False):
    """names: for the recording of a call, the one whose clicks are read."""
    C, R = {}, collections.defaultdict(list)
    for name in sorted({k[0] for k in names}): got = clicks(folder, name, sorted({n for k, n in names.items() if k[0] == name})); C.update({k: got[n] for k, n in names.items() if k[0] == name and n in got})
    for r in rows(): R[r["recorder"], r["recording"]].append((float(r["first"]), float(r["last"]), unit(float(r["bearing"]), float(r["height"]))))
    for k, (t, v, _) in C.items():
        keep = np.ones(len(t), bool)
        for a, z, u in R[k]: keep &= ~((t >= a - .01) & (t <= z + .01) & (v @ u > cosd(ROW)))
        C[k] = t[keep], v[keep]
    lost = sum(b["key"] not in C for b in B); B = [b for b in B if b["key"] in C]
    if not brief: print(lost, "calls lie in recordings that are in none of the tables and are left out")
    flags = lambda B: [steady(*C[b["key"]], b["u"], b["end"]) for b in B]

    def line(words, B, f=None, **other):
        keep = {k: getattr(rule, k) for k in other}; [setattr(rule, k, x) for k, x in other.items()]; f = f or flags(B); true, moved = mover(f, B, number(b["key"] for b in B)); r = ask(true, moved, B, rng); [setattr(rule, k, x) for k, x in keep.items()]
        print(f"{words:34s}{r['hunts']:3d} of {r['silent']:3d} = {r['share']:5.1%}  usual {r['usual']:5.1%}  more by {100 * (r['share'] - r['usual']):+5.1f} ({100 * r['low']:+5.1f} to {100 * r['high']:+5.1f})  p {r['p']:.3f}, {r['alone']:.3f} without the strongest encounter"
              f" | {r['ended']:2d} of {r['after']:3d} ended before, usual {r['usual_ended']:4.1%} | more begin than end p {r['more']:.4f} | {r['hunted']} of {r['encounters']} encounters"); return r, true
    f = flags(B); part = lambda k: ([b for b in B if k(b)], [y for y, b in zip(f, B) if k(b)])
    if brief: return reading(*answer(*mover(f, B, number(b["key"] for b in B)), B, rng))
    r, true = line("all calls", B, f); q, _ = line("callers with pulses alone", *part(lambda b: b["pulses"])); print("\nREADING:", reading(r, q), "\n\nNo vote:")
    for words, k in (("not in recordings T-1545 closed", lambda b: not b["closed"]), ("calls of one row", lambda b: len(b["way"]) == 1), ("calls of several rows", lambda b: len(b["way"]) > 1), ("no row slower than 250 ms", lambda b: b["gap"] <= .25),
                     *((name, lambda b, name=name: b["key"][0] == name) for name in sorted({b["key"][0] for b in B}))): line(words, *part(k))
    for words, other in (("within 15 s, out of 30 s", dict(SILENT=30)), ("within 60 s, out of 75 s", dict(SILENT=75)), ("within 120 s, out of 135 s", dict(SILENT=135))): line(words, B, f, **other)
    for words, other in (("within 6 degrees", dict(CONE=6.0)), ("within 15 degrees", dict(CONE=15.0)), ("6 regular intervals", dict(LEAST=6)), ("10 regular intervals", dict(LEAST=10))): line(words, B, **other)
    print("\nEvery call after which a hunt begins: seconds from its end to the first steady 15 s, and seconds of silence before it")
    for b, x, y in zip(B, true, f):
        if x[2]: s = np.flatnonzero(y); old = s[s + rule.SPAN <= b["a"]]; print(f"  {' '.join(b['key'])} {s[s >= b['z'] + rule.APART][0] - b['z']:5.1f} {b['a'] - (old[-1] + rule.SPAN if len(old) else 0):6.0f}{'' if len(old) else ' or more'}  encounter {b['encounter']}{'  pulses' if b['pulses'] else ''}")
    return reading(r, q)


def stand_ins(B, F, k): rng = np.random.default_rng([SEED, int(str(k))]); return {key: there[0] for key, _, there in hosts(B, F, rng, 1)}, rng


def write_hosts(k):
    F = free(); print("recorder,recording,host,seconds"); [print(*key, n, F[key[0]][n], sep=",") for key, n in stand_ins([b for b in calls() if has_room(b)], F, k)[0].items()]


def rehearse(folder, n):
    B, F = [b for b in calls() if has_room(b)], free(); said = collections.Counter()
    for k in range(int(str(n))):
        H, rng = stand_ins(B, F, k); said[report(folder, [{**b, "end": F[b["key"][0]][H[b["key"]]]} for b in B], H, rng, brief=int(str(n)) > 1)] += 1
    print(f"{n} times the whole score with every recording of a call exchanged for one without a call:", ", ".join(f"{w} {c}" for w, c in said.most_common()))


def score(folder):
    if datetime.datetime.now(datetime.timezone.utc) < OPENS: raise SystemExit("Not before 28 December 2026, 12:00 UTC, and only after the outputs of T-3198 are public.")
    B = calls(); print(len(B), "calls,", end=" "); B = [b for b in B if has_room(b)]; print(len(B), "with room on both sides"); report(folder, B, {b["key"]: b["key"][1] for b in B}, np.random.default_rng(SEED))


if __name__ == "__main__":
    what, rest = sys.argv[1], [pathlib.Path(x) for x in sys.argv[2:]]
    if what == "calls":
        B = calls(); R = [b for b in B if has_room(b)]; n = np.bincount(number(b["encounter"] for b in R)); at = lambda B: len({b["key"] for b in B})
        print(f"{len(B)} calls in {at(B)} recordings. {len(R)} have {rule.SILENT} s on both sides, in {at(R)} recordings and {len(n)} encounters, the largest with {n.max()} calls")
        print("by recorder", dict(collections.Counter(b["key"][0] for b in R)), "| callers with pulses", sum(b["pulses"] for b in R), "| in recordings T-1545 closed", sum(b["closed"] for b in R), "| of one row", sum(len(b["way"]) == 1 for b in R),
              "| of more than a minute", sum(b["z"] - b["a"] > 60 for b in R), "| longest", f"{max(b['z'] - b['a'] for b in R):.0f} s")
    else: {"make": make, "fetch": fetch, "gate": gate, "rehearse": rehearse, "hosts": write_hosts, "score": score}[what](*rest)
