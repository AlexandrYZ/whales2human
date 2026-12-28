"""Are the waiting times of the rules long enough for sperm whales? plan-rules.md says what is counted

    python3 rules.py made            made-up whales whose answer is known, through the same counts
    python3 rules.py check FILES     do the tables fit together? Prints no length of any silence
    python3 rules.py count FILES     everything. Writes rules.csv: lengths of silences and of records, no time of any click
    python3 rules.py score           the first two questions again from rules.csv, without the tables

FILES, in this order: clall.txt, ListOfTagsUsed.txt and data_4_article_clickrates_deep_dive.rda (S429C), Manuscript_mtab_etab.Rd (S148M), Supplementary_data.Rdata (S160W), the folder of S06, the table of S19A.
Needs numpy and pandas, for FILES rdata and scipy too"""

import pathlib
import sys
import warnings

import numpy as np
import pandas as pd

import silence as S

HERE = S.HERE
WAIT = [20, 30, 45, 60, 90, 120, 180]  # min
SHALLOW = 15.0  # m, "at the surface"
FEW, OVER = 0.1, 5.0  # a dive cycle with under a tenth of its tag's usual clicks is a hole in the table. A silence that shares more than 5 min with a hole is left out
FAILED = {"pm10_230a": [(226.3, 287.1)]}  # min: no sound was recorded (Oliveira and others 2016, Fig. 2)
BARE = ("sw05_199a", "sw05_199b", "sw05_199c")  # the click table lacks much of these. Their minutes come from S148M
SEEN = ("sw05_196a", "sw09_153a", "sw10_147a", "sw10_149a", "sw10_150a", "sw16_131a", "sw16_134a", "sw19_253b", "sw19_259a")  # counted from depth by a reviewer before this plan
FAIS = (1, 2, 3, 4, 6, 7, 8)  # the seven whales of Fais and others 2016, by their place in ListOfTagsUsed.txt
DAYS = [{"sw14_119a": 0, "sw14_119b": 1870.17}, {"sw15_061b": 0, "sw15_061c": 3833.84}, {"sw15_078a": 0, "sw15_078b": 1224.22, "sw15_078c": 2466.84}, {"sw15_090a": 0, "sw15_090b": 1449.72},
        {"sw15_091a": 0, "sw15_091b": 2011.47}]  # seconds to add to the clock of each tag to get that of the first one (#429)


# ---- the counts themselves

def split(t, holes=(), since=-np.inf, until=np.inf):
    """Click times in seconds -> silences of six minutes or more as (start, end) and the lengths of the stretches of record between the silences that a hole spoils"""
    t = t[(t >= since) & (t <= until)]
    if len(t) < 2:
        return np.empty((0, 2)), []
    i = np.flatnonzero(np.diff(t) >= 60 * S.LEAST)
    g = np.column_stack([t[i], t[i + 1]])
    lost = np.array([sum(max(0, min(b, y) - max(a, x)) for x, y in holes) > 60 * OVER for a, b in g], bool) if len(g) else np.zeros(0, bool)
    edge = np.concatenate([[t[0]], g[lost].ravel(), [t[-1]]]).reshape(-1, 2)
    return g[~lost], (edge[:, 1] - edge[:, 0]).tolist()


def missed(d, stretch, watch):
    """A whale is there all the time. Of all watches of so many minutes, in what share does it not click once?"""
    w = np.asarray(watch, float)[..., None]
    return np.maximum(np.asarray(d, float) - w, 0).sum(-1) / np.maximum(np.asarray(stretch, float) - w, 0).sum(-1)


def covered(up, top, hold):
    """The short way: of the time at the surface inside silences, how much lies within so many minutes of the last click"""
    h = np.asarray(hold, float)[..., None]
    return np.minimum(np.maximum(h - up, 0), top).sum(-1) / top.sum()


def draws(k, unit, count, times=2000, seed=1):
    """Whole days drawn anew: `count` of each draw"""
    rng = np.random.default_rng(seed)
    by = [x for _, x in k.groupby(unit)]
    return np.array([count(pd.concat([by[i] for i in rng.integers(len(by), size=len(by))])) for _ in range(times)])


def line(name, value, low, high):
    print(f"   {name:<46}" + " ".join(f"{100 * v:3.0f} ({100 * a:3.0f}-{100 * b:3.0f})" for v, a, b in zip(value, low, high)))


def both(k):
    d, r = k.minutes[k.what == "silence"].to_numpy(), k.minutes[k.what == "record"].to_numpy()
    n = missed(d, r, np.arange(1, 1441))
    return np.concatenate([missed(d, r, WAIT), [(d > w).mean() if len(d) else 0.0 for w in WAIT], [1 + int(np.argmax(n <= 0.05))]])


def tell(name, k, short=False):
    v = both(k)
    low, high = np.nanpercentile(draws(k, "day", both), [2.5, 97.5], 0)
    m, r = len(WAIT), k[k.what == "record"]
    print(f"{name}: {k.tag.nunique()} tags on {k.day.nunique()} days, {r.minutes.sum() / 60:.0f} h of record, {(k.what == 'silence').sum()} silences")
    line("watches in which it does not click, %", v[:m], low[:m], high[:m])
    if not short:
        line("silences that go on after so many minutes, %", v[m : 2 * m], low[m : 2 * m], high[m : 2 * m])
        print(f"   fewer than one watch in twenty is silent from {v[-1]:.0f} min on ({low[-1]:.0f} to {high[-1]:.0f})")


def score(k=None):
    k = pd.read_csv(HERE / "rules.csv") if k is None else k
    a = k[k.kind == "main"]
    print("HOW LONG A WHALE THAT IS THERE ALL THE TIME CAN BE SILENT. Ranges of 95%, days drawn anew")
    print("   minutes" + " " * 39 + " ".join(f"{w:>13d}" for w in WAIT))
    for name, places in (("Places with groups of females (Dominica, Azores, Gulf of Mexico)", S.GROUPS), ("Grown males (Norway, Kaikoura, south of Georges Bank)", S.MALES)):
        tell(name, a[a.place.isin(places)])
    for place, x in a.groupby("place"):
        tell(place, x)
    x = a[(a.place == "Azores") & a.tag.isin(FAIS)]
    print(f"The seven whales of Fais and others 2016 in 43 min: {missed(x.minutes[x.what == 'silence'], x.minutes[x.what == 'record'], [43])[0]:.1%} silent. They give 8%")
    print("OTHER READINGS")
    for kind, name in (("kept", "nothing left out as a hole"), ("late", "without the first hour of each tag"), ("before", "Norway, before the first sonar run or playback")):
        for group, places in (("groups of females", S.GROUPS), ("grown males", S.MALES)):
            x = k[(k.kind == kind) & k.place.isin(places)]
            if len(x):
                tell(f"{group}, {name}", x, True)


# ---- the tables

def clock(u, depth, t, z):
    """Seconds to add to the minute marks of S148M or S160W to get the clock of the click table: where the two depths agree"""
    def apart(h):
        i = np.clip(np.searchsorted(t, u + h), 0, len(t) - 1)
        ok = np.abs(t[i] - h - u) < 3
        return np.nanmedian(np.abs(z[i[ok]] - depth[ok])) if ok.sum() > 30 else np.inf
    best = 0.0
    for grid in (np.arange(-1200, 4200, 5.0), np.arange(-6, 6.1, 0.5)):
        best += grid[int(np.argmin([apart(best + g) for g in grid]))]
    return best, apart(best)


def place_cycles(t, length, n):
    """The table of dive cycles has no times. Where along the record do its numbers of regular clicks fit?"""
    edge, best = np.concatenate([[0], np.cumsum(length)]), (np.inf, 0)
    for least in (0, 0.2, 0.25, 0.3, 0.35):  # s: some lists hold the clicks of buzzes too
        r = t[np.concatenate([[True], np.diff(t) >= least])]
        grid = np.arange(min(r[0], 0) - 3600, max(r[-1] - edge[-1], r[0]) + 3600, 2.0)
        cost = [np.abs(np.diff(np.searchsorted(r, g + edge)) - n).sum() for g in grid]
        best = min(best, (min(cost), grid[int(np.argmin(cost))]))
    return best[1] + edge, best[0] / n.sum()


def load(clall, known, cycles, s148m, s160w, *_):
    """tag -> place, day, number, clicks (seconds, depth), holes, and for Norway the minute marks of depth"""
    import rdata

    warnings.filterwarnings("ignore")
    c = pd.read_csv(clall, names=["row", "sss", "tag", "z"], usecols=["sss", "tag", "z"], skiprows=1, sep=" ").sort_values("sss")
    c = {tag: (x.sss.to_numpy(), x.z.to_numpy()) for tag, x in c.groupby("tag")}
    info = pd.read_csv(known, sep=" ")
    y = rdata.read_rda(cycles)["ddata1"].rename(columns=str)
    y = {str(tag): x for tag, x in y.groupby(y.tag.astype(str))}
    out, fit = {}, []
    for number, (tag, place) in enumerate(info[["tag", "location"]].itertuples(index=False), 1):
        t, z = c[tag]
        length, n = y[tag].durations.to_numpy(float), y[tag].nclick.to_numpy(float)
        at, off = place_cycles(t, length, n)
        fit.append(off)
        empty = np.flatnonzero(n < FEW * np.median(n[n > 0]))
        out[tag] = dict(place=place, number=number, t=t, z=z, holes=[(at[i], at[i + 1]) for i in empty] + [(60 * a, 60 * b) for a, b in FAILED.get(tag, [])])
    print(f"dive cycles placed on {len(fit)} tags, counts of clicks off by {np.median(fit):.1%} in the middle, {max(fit):.1%} at most")
    q = rdata.read_rda(s148m)["mtab"].rename(columns=str)
    j = rdata.read_rda(s160w)["mtab"].rename(columns=str)
    minutes = [(str(tag), x.sfromtot.to_numpy(float), x.depth_first.to_numpy(float), x.RC_prop.to_numpy(float), x.BUZZ_prop.to_numpy(float), (~x.Session.astype(str).isin(["Baseline", "Tagging", "Post Tagging"])).to_numpy())
               for tag, x in q.sort_values("sfromtot").groupby(q.Tag_ID.astype(str))]
    for tag, x in j.sort_values("datetime").groupby(j.ind.astype(str)):
        if str(tag) in c:
            loud = (x.SEL_max_incr.fillna(0) > 0).to_numpy() | x.NS.fillna(False).to_numpy(bool)
            minutes.append((str(tag), (x.datetime - x.datetime.min()).to_numpy(float), x.depth_first.to_numpy(float), np.where(x.BUZZ_pres.isna(), np.nan, 0.0), np.zeros(len(x)), loud))
    for tag, u, depth, rc, buzz, loud in minutes:
        t, z = c.get(tag, (np.empty(0), np.empty(0)))
        shift, off = clock(u, depth, t, z) if len(t) else (0.0, np.nan)
        u = u + shift
        table = t
        marked = (np.nan_to_num(rc) > 0) | (np.nan_to_num(buzz) > 0)
        listed = np.histogram(t, np.append(u, u[-1] + 60))[0] > 0 if len(t) else np.zeros(len(u), bool)
        add = np.flatnonzero(marked & ~listed)  # minutes that the field team marked as clicking and the click table lacks
        t = np.concatenate([t, (u[add, None] + np.arange(0, 60, 5)).ravel()])
        z = np.concatenate([z, np.repeat(depth[add], 12)])
        i = np.argsort(t, kind="stable")
        inside = (u >= table[0]) & (u <= table[-1]) if len(table) else np.zeros(len(u), bool)
        dark = np.isnan(rc) & ~inside  # nobody says whether it clicked
        out[tag] = dict(place="Norway", number=out.get(tag, {}).get("number", 200 + len(out)), t=t[i], z=z[i], holes=[(x, x + 60) for x in u[dark]], u=u, depth=depth, dark=dark, table=table, tz=c.get(tag, (0, np.empty(0)))[1],
                        first=u[loud][0] if loud.any() else np.inf, apart=off, added=len(add), before=not loud[0])
    return out


def speeds(folder, data):
    """Off Dominica, from the pressure: how fast does the whale come up after its last click, how fast does it go down before the first one?"""
    sys.path.insert(0, str(HERE.parents[1] / "tools"))
    import s06

    up, down, deep = [], [], {}
    for tag in S.DOMINICA:
        p = np.ravel(s06.loadmat(str(pathlib.Path(folder) / f"{tag}prh10.mat"))["p"]).astype(float)[::10]
        t, z = data[tag]["t"], data[tag]["z"]
        deep[tag] = p
        for i in np.flatnonzero(np.diff(t) >= 60 * S.LEAST):
            top = np.flatnonzero(p[int(t[i]) : int(t[i + 1])] < SHALLOW)
            if len(top) and z[i] > 100 and z[i + 1] > 30 and top[0] > 0:
                up.append((z[i] - SHALLOW) / top[0])
                down.append((z[i + 1] - SHALLOW) / max(int(t[i + 1]) - int(t[i]) - top[-1], 1))
    return float(np.median(up)), float(np.median(down)), deep


def surface(t, z, g, vup, vdown):
    """For each silence: minutes from the last click to the surface, and minutes at the surface"""
    i = np.searchsorted(t, g[:, 0], "right") - 1
    j = np.searchsorted(t, g[:, 1], "left")
    up = np.maximum(z[i] - SHALLOW, 0) / vup / 60
    return up, np.maximum((g[:, 1] - g[:, 0]) / 60 - up - np.maximum(z[j] - SHALLOW, 0) / vdown / 60, 0)


def rows(data, vup, vdown):
    out, days = [], {}
    for tag, x in data.items():
        day = days.setdefault(tag[:8], len(days) + 1)
        for kind in ("main", "kept", "late", "before"):
            if kind == "before" and not ("first" in x and x["before"]):
                continue
            since, until = (3600 if kind == "late" else -np.inf), (x["first"] if kind == "before" else np.inf)
            g, stretch = split(x["t"], () if kind == "kept" else x["holes"], since, until)
            up, top = surface(x["t"], x["z"], g, vup, vdown) if len(g) else ([], [])
            out += [(kind, x["place"], day, x["number"], "record", round(s / 60, 1), np.nan, np.nan) for s in stretch if s > 0]
            out += [(kind, x["place"], day, x["number"], "silence", round((b - a) / 60, 1), round(v, 1), round(w, 1)) for (a, b), v, w in zip(g, up, top)]
    return pd.DataFrame(out, columns=["kind", "place", "day", "tag", "what", "minutes", "up", "top"])


# ---- from measured depth

def ago(now, t):
    return (now - t[np.maximum(np.searchsorted(t, now, "right") - 1, 0)]) / 60


def measured(name, parts, holds, top=SHALLOW):
    """parts: (day, marks at the surface, how long ago the last click was at each). Prints the share within each hold and gives it back"""
    k = pd.DataFrame([(day, len(a), *[(a <= h).sum() for h in holds]) for day, a in parts])
    f = lambda x: x.iloc[:, 2:].to_numpy(float).sum(0) / x.iloc[:, 1].sum()
    b = draws(k[k[1] > 0], 0, f)
    low, high = np.nanpercentile(b, [2.5, 97.5], 0)
    line(name, f(k), low, high)
    return f(k), low, high


def norway(x, table=False, top=SHALLOW, until=np.inf, closed=False):
    """Minute marks above `top` after the first click and while the sound is known, and how long ago the last click was"""
    t = x["table"] if table else x["t"]
    k = (x["u"] > t[0]) & (x["depth"] < top) & (x["u"] < until) & ((x["u"] < t[-1]) if closed else ~x["dark"])
    return ago(x["u"][k], t)


def depths(data, deep, vup, vdown, calls):
    holds = S.HOLD
    print("TIME ABOVE 15 m FROM MEASURED DEPTH, share within so many minutes of the last click. Ranges of 95%, days drawn anew")
    print("   hold, min" + " " * 37 + " ".join(f"{h:>13d}" for h in holds))
    dom = {}
    for tag, p in deep.items():
        t = data[tag]["t"]
        if tag in S.LOST:  # as in the first plan: the three dives that the table lacks are put back
            t = np.sort(np.concatenate([t, *(np.arange(a + 60 * S.DOWN, b - 60 * S.UP, 1.0) for a, b in S.LOST[tag])]))
        now = np.arange(len(p), dtype=float)
        dom[tag] = ago(now[(now > t[0]) & (p < SHALLOW)], t)
    measured(f"Dominica, {len(dom)} tags", [(k[:8], a) for k, a in dom.items()], holds)
    nor = {k: x for k, x in data.items() if "u" in x}
    fresh = {k: x for k, x in nor.items() if k not in SEEN}
    say = measured(f"Norway, the {len(fresh)} tags not seen before", [(k[:8], norway(x)) for k, x in fresh.items()], holds)
    i = holds.index(30)
    word = "yes" if say[1][i] >= 0.9 else "no" if say[2][i] < 0.9 else "cannot tell"
    measured(f"Norway, all {len(nor)} tags", [(k[:8], norway(x)) for k, x in nor.items()], holds)
    for top in (10, 20):
        measured(f"   above {top} m", [(k[:8], norway(x, top=top)) for k, x in nor.items()], holds)
    measured("   before the first sonar run or playback", [(k[:8], norway(x, until=x["first"])) for k, x in nor.items() if x["before"]], holds)
    whole = {k: x for k, x in nor.items() if len(x["table"]) and k not in BARE}
    true = measured(f"   {len(whole)} tags, by the click table alone, first to last click", [(k[:8], norway(x, True, closed=True)) for k, x in whole.items()], holds)[0]
    print(f"ANSWER: 30 minutes cover 90% for the males off Norway that were not seen before: {word}")
    print(f"THE BETTER SHORT WAY: up at {vup:.2f} m/s and down at {vdown:.2f} m/s, both from Dominica")
    est = []
    for k, x in whole.items():
        g, _ = split(x["table"])
        est.append(np.column_stack(surface(x["table"], x["tz"], g, vup, vdown)))
    est = np.concatenate(est)
    short = covered(est[:, 0], est[:, 1], holds)
    line("Norway by the short way", short, short, short)
    off = [abs(short[holds.index(h)] - true[holds.index(h)]) for h in (20, 30, 60)]
    print(f"   off by {', '.join(f'{100 * o:.0f}' for o in off)} points at 20, 30 and 60 min: {'it may be used elsewhere' if max(off) <= 0.05 else 'it is not to be used elsewhere'}")
    return max(off) <= 0.05


def elsewhere(k):
    print("BY THE BETTER SHORT WAY")
    a = k[(k.kind == "main") & (k.what == "silence")]
    f = lambda x: covered(x.up.to_numpy(), x.top.to_numpy(), S.HOLD)
    for name, x in [("groups of females, three places", a[a.place.isin(S.GROUPS)]), *a.groupby("place")]:
        low, high = np.nanpercentile(draws(x, "day", f), [2.5, 97.5], 0)
        line(name, f(x), low, high)


def group(data, calls):
    """Off Dominica: would a listener do better who also hears every call on the tag, or the clicks of another whale with a tag?"""
    coda = pd.read_csv(calls, low_memory=False, usecols=["Tag", "TsTo"])
    print("DOES THE GROUP GIVE IT AWAY? Watches without a sound, off Dominica, %")
    print("   minutes" + " " * 39 + " ".join(f"{w:>13d}" for w in WAIT))
    own, with_calls = [], []
    for tag in S.DOMINICA:
        t, s = data[tag]["t"], coda.TsTo[coda.Tag == tag[:2] + tag[5:]].to_numpy(float)
        if not len(s):
            continue
        for keep, x in ((own, t), (with_calls, np.sort(np.concatenate([t, s[(s > t[0]) & (s < t[-1])]])))):
            g, stretch = split(x, data[tag]["holes"])
            keep += [(tag[:8], "silence", (b - a) / 60) for a, b in g] + [(tag[:8], "record", s / 60) for s in stretch]
    pair, alone = [], []
    for day in DAYS:
        x = {tag: data[tag]["t"] + shift for tag, shift in day.items()}
        a, b = max(t[0] for t in x.values()), min(t[-1] for t in x.values())
        for tag, t in x.items():
            holes = [(p + day[tag], q + day[tag]) for p, q in data[tag]["holes"]]
            g, stretch = split(t, holes, a, b)
            alone += [(tag[:8], "silence", (q - p) / 60) for p, q in g] + [(tag[:8], "record", s / 60) for s in stretch]
        g, stretch = split(np.sort(np.concatenate(list(x.values()))), (), a, b)
        pair += [(tag[:8], "silence", (q - p) / 60) for p, q in g] + [(tag[:8], "record", s / 60) for s in stretch]
    f = lambda k: missed(k.minutes[k.what == "silence"], k.minutes[k.what == "record"], WAIT)
    for name, r in (("its clicks, tags with a list of calls", own), ("its clicks or any call listed on its tag", with_calls), ("its clicks, while companions wore tags too", alone), ("the clicks of any of the two or three", pair)):
        k = pd.DataFrame(r, columns=["day", "what", "minutes"])
        low, high = np.nanpercentile(draws(k, "day", f), [2.5, 97.5], 0)
        line(name, f(k), low, high)


def check(*files):
    data = load(*files)
    vup, vdown, _ = speeds(files[5], data)
    k = rows(data, vup, vdown)
    print(len(data), "tags,", {p: sum(x["place"] == p for x in data.values()) for p in sorted({x["place"] for x in data.values()})})
    n = lambda kind: ((k.kind == kind) & (k.what == "silence")).sum()
    print(f"silences left out because of a hole in the table: {n('kept') - n('main')} of {n('kept')}")
    for tag, x in data.items():
        if "u" in x:
            print(f"  {tag}: depths {x['apart']:.2f} m apart, {x['added']} minutes of clicking added, {int(x['dark'].sum())} minutes unknown")


def count(*files):
    data = load(*files)
    vup, vdown, deep = speeds(files[5], data)
    k = rows(data, vup, vdown)
    k.to_csv(HERE / "rules.csv", index=False)
    score(k)
    group(data, files[6])
    if depths(data, deep, vup, vdown, files[6]):
        elsewhere(k)


def made():
    """Whales that click for 40 min on average and then fall silent for 9 min and a rest: 8 min on average, one time in twenty two hours longer. All shares have a formula"""
    rng = np.random.default_rng(4)
    rest = lambda n: rng.exponential(8, n) + np.where(rng.random(n) < 0.05, 120, 0)
    over = lambda w: np.array([0.95 * (8 * np.exp(-(x - 9) / 8) if x > 9 else 17 - x) + 0.05 * (8 * np.exp(-(x - 129) / 8) if x > 129 else 137 - x) for x in w])  # mean of what goes beyond x
    true = over(WAIT) / (40 + 9 + 8 + 6)
    d, stretch = [], []
    for _ in range(300):  # tags of some 40 days, so that the ends do not matter
        s, c = 9 + rest(1000), rng.exponential(40, 1000)
        on = np.cumsum(np.concatenate([[0], (s + c)[:-1]]))
        t = np.sort(np.concatenate([on, on + c])) * 60  # first and last click of each stretch of clicking: a long one must not count as a silence
        t = np.unique(np.concatenate([t, *(np.arange(a, a + b, 5) * 60 for a, b in zip(on, c) if b > 5)]))
        g, r = split(t)
        d += ((g[:, 1] - g[:, 0]) / 60).tolist()
        stretch += [x / 60 for x in r]
    print("watches, put in", np.round(100 * true, 1), "\nwatches, read  ", np.round(100 * missed(d, stretch, WAIT), 1))
    g, r = split(np.array([0, 60, 4000, 4100, 9000, 9100.0]), [(4200, 8000)])
    print("a silence with a hole in it is left out and the record is cut there:", (g / 60).round(1).tolist(), [round(x / 60, 1) for x in r])
    p, t, z = [], [], []  # a depth record: down at 1.3 m/s to 800 m, first click at 150 m, up at 1.5 m/s from the last click at 600 m
    now = 0
    for top in 60 * rest(4000):
        for depth, click in ((np.zeros(int(top)), 0), (np.arange(0, 800, 1.3), 1), (np.full(1200, 800.0), 1), (np.arange(800, 0, -1.5), 2)):
            on = depth >= (150 if click == 1 else 600)
            if click:
                t.append(now + np.flatnonzero(on))
                z.append(depth[on])
            p.append(depth)
            now += len(depth)
    p, t, z = np.concatenate(p), np.concatenate(t).astype(float), np.concatenate(z)
    now = np.arange(len(p), dtype=float)
    k = (p < SHALLOW) & (now > t[0])
    a = ago(now[k], t)
    g, _ = split(t)
    print("time above 15 m within so many minutes of the last click\n   second by second", *[f"{100 * (a <= h).mean():5.1f}" for h in S.HOLD])
    print("   one mark a minute", *[f"{100 * (a[::60] <= h).mean():5.1f}" for h in S.HOLD])
    print("   the short way    ", *[f"{100 * v:5.1f}" for v in covered(*surface(t, z, g, 1.5, 1.3), S.HOLD)])


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    todo = {("made", 0): made, ("score", 0): score, ("check", 7): check, ("count", 7): count}.get((step, len(rest)))
    todo(*rest) if todo else sys.exit(__doc__)
