"""Where the rule comes from: tagged whales off Dominica. Does a hunt begin within 30 s after the wearer's own call? Counts only.

python3 tags.py CODAS.csv CLICKS.txt S06_FOLDER       codas of S19A, clicks of S429C, depths of S06
python3 tags.py CODAS.csv CLICKS.txt S06_FOLDER laid  what the test at Blake Escarpment would say if the callers there did as these whales, and if only depth and sinking mattered"""
import collections, csv, pathlib, re, sys
if "--help" in sys.argv or len(sys.argv) not in (4, 5): print(__doc__); raise SystemExit
import numpy as np
sys.path[:0] = [str(pathlib.Path(__file__).resolve().parent), str(pathlib.Path(__file__).resolve().parents[2] / "tools")]
import s06
from steady import SILENT, SPAN, beside, steady

YEAR = {106: 14, 114: 14, 119: 14, 61: 15, 78: 15, 85: 15, 90: 15, 91: 15, 97: 15, 100: 15, 103: 16, 115: 16, 133: 16, 134: 16}    # S19A names tags without the year
LISTED = {"sw16_134a": "sw16_134ad"}                      # another name in S429C
BOUT = 60                                                 # s: codas so close together are one call
FAR = 60, 600                                             # s: moved calls lie so far from the true ones
at_once = np.array([1.0, 0, 0])                           # a tag has no directions: every click of the list is the wearer's


def bouts(codas):
    out = []
    for a, z in sorted(codas):
        if out and a - out[-1][1] < BOUT: out[-1][1] = max(z, out[-1][1])
        else: out.append([a, z])
    return np.array(out).reshape(-1, 2)


codas = collections.defaultdict(list)                     # tag: first click, last click, is it the wearer's?
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")):
    if r["Focal"]: codas[f"sw{YEAR[int(r['Tag'][2:5])]}_{r['Tag'][2:]}"].append((float(r["TsTo"]), float(r["TsTo"]) + float(r["Duration"]), float(r["Focal"]) == 1))
want, clicks = {LISTED.get(t, t): t for t in codas}, collections.defaultdict(list)
with open(sys.argv[2]) as f:
    next(f)
    for line in f:
        _, t, tag, _ = line.split()[:4]
        if (tag := tag.strip('"')) in want: clicks[want[tag]].append(float(t))
flag, depth = {}, {}
for tag, rows in codas.items():
    t = np.sort(clicks[tag])
    if tag == "sw15_091a": t = np.concatenate([t[t < 6432], t[t > 6443.23] - 11.23])          # its codas and depths skip 11.23 s that the click list counts, T-429
    for a, z, _ in rows: t = t[(t < a - .05) | (t > z + .05)]                                # a coda is no hunting
    flag[tag] = steady(t, np.tile(at_once, (len(t), 1)), at_once, max(t[-1], max(z for _, z, _ in rows)))
    m = s06.loadmat(next(pathlib.Path(sys.argv[3]).glob(f"{tag}prh*.mat")), variable_names=["p", "fs"], repair=("faults", "end")); rate, p = float(m["fs"].ravel()[0]), m["p"].ravel().astype(float)
    p = p[np.round(np.arange(int((len(p) - 1) / rate)) * rate).astype(int)]; depth[tag] = p[:16346] if tag == "sw15_078c" else p     # 078c: seconds are missing there


def count(calls, name):
    """calls: tag, first and last click. The usual share comes from the same calls moved by every whole second from 60 to 600 s either way."""
    true, moved, on = np.zeros(5), np.zeros(5), []; far = np.r_[-np.arange(FAR[0], FAR[1] + 1), np.arange(FAR[0], FAR[1] + 1)]
    for tag, a, z in calls:
        x = beside(flag[tag], a, z - a)[0]; true += x; on.append(x); moved += beside(flag[tag], a + far, z - a).mean(0)
    print(f"{name:52s}{true[2]:4.0f} of {true[1]:3.0f} = {true[2] / true[1]:5.1%}  usual {moved[2] / moved[1]:4.1%} |{true[4]:4.0f} of {true[3]:3.0f} = {true[4] / true[3]:4.1%}  usual {moved[4] / moved[3]:4.1%}"); return np.array(on)


own, other = ({t: bouts([(a, z) for a, z, o in r if o == who]) for t, r in codas.items()} for who in (True, False)); calls = [(t, a, z) for t in sorted(own) for a, z in own[t]]
apart = lambda t, a, z, them: not any(x < z + BOUT and y > a - BOUT for x, y in them[t])
print(f"{len(calls)} calls of the wearers of {len(own)} tags\n{'':52s}a hunt begins within 30 s after    | a hunt had ended within 30 s before")
on = count(calls, "the wearer's own calls"); count([c for c in calls if apart(*c, other)], "  with no call of another whale within a minute")
others = [(t, a, z) for t in sorted(other) for a, z in other[t]]; count(others, "calls of other whales"); count([c for c in others if apart(*c, own)], "  with no call of the wearer within a minute")
day = collections.defaultdict(lambda: np.zeros(2, int))
for (t, _, _), x in zip(calls, on): day[t[:8]] += x[[1, 2]].astype(int)
print("\ndates with a hunt right after a call:", sum(b > 0 for _, b in day.values()), "of", len(day), "and at most", max(b for _, b in day.values()), "on one")
wait = np.array([np.flatnonzero(flag[t][int(np.ceil(z + 2)):])[0] + np.ceil(z + 2) - z for (t, a, z), x in zip(calls, on) if x[2]]); print("seconds from the call to the first steady 15 s, quartiles:", np.percentile(wait, [25, 50, 75]).round())


# ------------------------------------------------------------------ is it only the depth?
def way(tag, s):
    s, p = int(s), depth[tag]; return (p[s], (p[s] - p[s - 10]) / 10) if 10 <= s < len(p) else (np.nan, np.nan)


def quiet(tag, seconds=False):
    """Every fifth second without steady clicks for 45 s and without an own call for a minute, between the first and the last listed call: depth, sinking, does a hunt begin?"""
    lo, hi = min(a for a, _, _ in codas[tag]), max(a for a, _, _ in codas[tag]); s = np.arange(np.ceil(lo), hi, 5.0); x = beside(flag[tag], s, 0)
    ok = x[:, 1] & np.array([not any(a - 5 < q < z + BOUT for a, z in own[tag]) for q in s], bool); return s[ok] if seconds else [(*way(tag, q), b) for q, b in zip(s[ok], x[ok, 2])]


still = np.array([r for t in sorted(own) for r in quiet(t)]); mine = np.array([(*way(t, z), x[2]) for (t, a, z), x in zip(calls, on) if x[1]]); mine = mine[np.isfinite(mine[:, 0])]
print(f"\n{len(mine)} calls out of silence with a depth, {len(still)} silent moments")
for name, a, b in (("above 100 m", -9, 100), ("100 to 200 m", 100, 200), ("200 m and deeper", 200, 9999)):
    for how, lo, hi in (("sinking faster than 0.5 m/s", .5, 99), ("not", -99, .5)):
        i, j = ((x[:, 0] >= a) & (x[:, 0] < b) & (x[:, 1] >= lo) & (x[:, 1] < hi) for x in (mine, still)); print(f"  {name:18s}{how:30s}after a call {mine[i, 2].sum():3.0f} of {i.sum():3d}, at silent moments {still[j, 2].mean():6.1%}")
like = [(m[2], still[j, 2].mean()) for m in mine if (j := (abs(still[:, 0] - m[0]) < 15) & (abs(still[:, 1] - m[1]) < .3)).sum() >= 20]
print(f"beside silent moments of the same depth within 15 m and the same sinking within 0.3 m/s: {len(like)} calls, a hunt begins after {sum(a for a, _ in like):.0f}, expected {sum(b for _, b in like):.1f}")


# ------------------------------------------------------------------ and what would the test at Blake Escarpment say?
def laid(name, draw, heard, tries=400):
    """Every call of the test is exchanged for a moment of a tagged whale, with what that whale did around it, cut at random to the length of the recording, 45 s or more on both sides. `heard`: the share of the callers whose clicks reach the recorder."""
    said, more = collections.Counter(), []
    for k in range(tries):
        rng, f, b = np.random.default_rng([callers.SEED, k, int(100 * heard), len(name)]), [], []
        for q in asked:
            n = int(q["end"]) - SPAN + 1
            while True:
                tag, a, z = draw(rng); start = int(np.floor(a - rng.uniform(SILENT, max(q["end"] - SILENT - (z - a), SILENT + 1)))); x = dict(a=a - start, z=z - start)
                if start >= 0 and start + n <= len(flag[tag]) and callers.has_room({**x, "end": q["end"]}): break
            f.append(flag[tag][start:start + n] if rng.random() < heard else np.zeros(n, bool)); b.append({**q, **x})
        r, pulses = callers.answer(*callers.mover(f, b, np.arange(len(b))), b, rng); said[callers.reading(r, pulses)] += 1; more.append((r["share"], r["usual"], r["share"] - r["usual"]))
    m = np.array(more); print(f"{name:44s}{heard:4.0%} heard: seen {m[:, 0].mean():5.1%}, usual {m[:, 1].mean():4.1%}, more by {m[:, 2].mean():5.1%}, in 9 of 10 studies {np.percentile(m[:, 2], 5):.1%} to {np.percentile(m[:, 2], 95):.1%} | " + ", ".join(f"{w} {c / tries:.0%}" for w, c in said.most_common()), flush=True)


if len(sys.argv) == 5:
    import callers
    asked = [b for b in callers.calls() if callers.has_room(b)]; print(f"\nThe {len(asked)} calls of the test exchanged for moments of these whales, 400 made-up studies each")
    moments = [(tag, s, *r) for tag in sorted(own) for s, r in zip(quiet(tag, True), quiet(tag))]; D = np.array([m[2:4] for m in moments])
    alike = [(z - a, np.flatnonzero((abs(D[:, 0] - d) < 15) & (abs(D[:, 1] - v) < .3))) for (t, a, z), x in zip(calls, on) if x[1] for d, v in [way(t, z)] if np.isfinite(d)]; alike = [(n, j) for n, j in alike if len(j) >= 20]
    def same_depth(rng): n, j = alike[rng.integers(len(alike))]; tag, s = moments[j[rng.integers(len(j))]][:2]; return tag, s - n, s
    for heard in (1, .5, .25): laid("the wearer's own calls", lambda rng: calls[rng.integers(len(calls))], heard)
    laid("calls of other whales", lambda rng: others[rng.integers(len(others))], .5)
    for heard in (1, .5): laid("silent moments, same depth and sinking", same_depth, heard)
    laid("any silent moments", lambda rng: (lambda m: (m[0], m[1], m[1]))(moments[rng.integers(len(moments))]), 1)
