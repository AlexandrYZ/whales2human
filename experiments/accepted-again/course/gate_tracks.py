"""Track-level gate: 2,000 worlds of each kind on the real trains, with made-up drifts.

    python gate_tracks.py CLICK_DIR GEOMETRY.json --recorder AMAR705 [--worlds 2000] > OUT.txt

Kept from the real trains: times, azimuths, elevations, twin flags, stand-in
tables and the error of every drift. Made up: every velocity. The real drifts
are used for one number only, their typical size, and in the last test, where
each train meets a train of ANOTHER day. No real pair is scored here.
"""
import argparse, math, os
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np
from concurrent.futures import ProcessPoolExecutor
import trains as T, verdict as V, score as S

HEIGHT = 400.0                   # m of whale above lander; sets how range follows from elevation


def whales(trains):
    """Number the whales: trains of one direction (6 degrees) in one recording, carried on within a day to the
    nearest direction (15 degrees, 45 minutes). Two trains of a pair are never the same whale."""
    who, n = np.empty(len(trains), int), 0; by = {}
    for k, x in enumerate(trains):
        by.setdefault((x["start"], x["name"]), []).append(k)
    old = []                                       # (azimuth, start, day, number)
    for (start, _), members in sorted(by.items()):
        groups = []
        for k in members:
            az = T.at(trains[k], (trains[k]["t"][0] + trains[k]["t"][-1]) / 2)
            for g in groups:
                if abs(T.wrap(g[0] - az)) < 6:
                    g[1].append(k); break
            else:
                groups.append((az, [k]))
        latest = {o[3]: o for o in old if o[2] == trains[members[0]]["recorder"]}      # last place of every whale
        free = [o for o in latest.values() if start - o[1] < 2700]
        links = sorted((abs(float(T.wrap(g[0] - o[0]))), a, b) for a, g in enumerate(groups) for b, o in enumerate(free))
        mine, taken = {}, set()
        for d, a, b in links:
            if d < 15 and a not in mine and b not in taken:
                mine[a] = free[b][3]; taken.add(b)
        for a, g in enumerate(groups):
            if a not in mine:
                mine[a] = n; n += 1
            who[g[1]] = mine[a]; old.append((g[0], start, trains[members[0]]["recorder"], mine[a]))
    return who, n


class Worlds:
    def __init__(self, case):
        self.case, tr = case, case.trains
        mid = np.array([(x["t"][0] + x["t"][-1]) / 2 for x in tr]); az = np.radians([T.at(x, m) for x, m in zip(tr, mid)])
        self.round = np.c_[-np.sin(az), np.cos(az)]                      # unit vector the azimuth grows along
        el = np.radians(np.maximum(np.abs([x["el"] for x in tr]), 1.0))
        self.range = np.clip(HEIGHT / np.tan(el), 300, 5000)
        self.when = np.array([x["start"] for x in tr]) + mid
        self.who, self.n = whales(tr)
        whole = [T.drift(x["t"], x["az"], x["t"][0], x["t"][-1]) for x in tr]
        self.whole = np.array([w if w else (np.nan, np.nan) for w in whole])
        size = np.nanmedian(np.abs(self.whole[:, 0]))
        rng = np.random.default_rng(0)                                   # typical size of made-up drifts = that of the real ones
        self.scale = size / np.median(np.abs(rng.standard_normal((200, len(tr))) / self.range))
        gap = np.abs(self.when[:, None] - self.when) / 3600
        self.ou = np.linalg.cholesky(np.exp(-gap / 4.0) + 1e-9 * np.eye(len(tr)))

    def velocity(self, kind, share, rng):
        """One velocity per train; share = part of the variance that is common to the whales."""
        own = rng.standard_normal((self.n, 2))[self.who] if kind != "W1 trains" else rng.standard_normal((len(self.who), 2))
        if kind.startswith("W1"):
            return own
        if kind == "W4":
            common = self.ou @ rng.standard_normal((len(self.who), 2))
        else:
            turn = rng.uniform(0, 2 * math.pi) + (2 * math.pi * (self.when % 86400) / 86400 if kind == "W3" else 0 * self.when)
            common = math.sqrt(2) * np.c_[np.cos(turn), np.sin(turn)]
        return math.sqrt(share) * common + math.sqrt(1 - share) * own

    def zs(self, kind, share, rng):
        slope = (self.velocity(kind, share, rng) * self.round).sum(1) / self.range * self.scale
        c, r = self.case, self.case.rows; e = rng.standard_normal(len(slope))
        z = lambda who, se: np.clip(slope[who] / se + e[who], -T.CLIP, T.CLIP)
        column = lambda table: z(table[:, 1].astype(int), table[:, 4])
        return z(c.i, r[:, 4]), z(c.j, r[:, 6]), column(c.table), column(c.any), column(c.other)

    def mean_score(self, kind, share, n=200):
        out = []
        for w in range(n):
            za, zb = self.zs(kind, share, np.random.default_rng([99, w]))[:2]; t = self.case.cos * za * zb
            out.append(float(V.ratio(t.sum(), np.abs(t).sum())))
        return float(np.nanmean(out))

    def strength(self, kind, target):
        lo, hi = 0.0, 1.0
        if self.mean_score(kind, 1.0) < target:
            return 1.0
        for _ in range(10):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if self.mean_score(kind, m) < target else (lo, m)
        return (lo + hi) / 2


COLUMNS = ("S", "interval", "p", "p_alone", "p_published", "p_day", "stands", "five", "falls", "five_old", "five_published",
           "opposite", "halves", "no_twins", "no_two", "size")


def judge(case, za, zb, zt, zu, zo):
    """One world through the whole test. five_old: with the plan's p only; five_published: with the published strangers only."""
    g = case.tests(za, zb); share = float(case.twins.mean())
    p, alone, published = (case.chance(d, t, za, zb, z)[2] for d, t, z in
                           ((case.draws, case.table, zt), (case.single, case.table, zt), (case.published, case.any, zu)))
    p_day = case.against_days(za, zb, zt, zo)[2]
    word, five = V.verdict(g, p, p_day, share)
    return [g["S"], g["ci"][0] > 0, p < 0.05, alone < 0.05, published < 0.05, p_day < V.DAY_CUT, word == "stands", five, word == "falls",
            V.verdict(g, alone, 0.0, share)[1], V.verdict(g, published, 0.0, share)[1],
            g["opposite"] < 0, min(g["halves"]) > 0, g["ci_no_twins"][0] > 0, g["ci_no_two"][0] > 0, g["S"] >= V.PUBLISHED / 2]


WEIGHTS = {}                     # bootstrap weights by number of days, kept between worlds


class Wrong:
    """Real trains, each beside a real train of another day at the same hour. All drifts are real; whole trains are used."""

    def __init__(self, w):
        tr = w.case.trains; n = len(tr); self.z = V.clip(w.whole[:, 0], w.whole[:, 1]); ok = np.isfinite(self.z)
        az = np.array([T.at(x, (x["t"][0] + x["t"][-1]) / 2) for x in tr]); date = np.array([math.floor(x["start"] / 86400) for x in tr])
        rec = np.array([x["recorder"] for x in tr])
        away = np.abs(date[:, None] - date); hour = np.abs((w.when[:, None] - w.when + 43200) % 86400 - 43200)
        self.fit = (rec[:, None] == rec) & (away >= V.DAY_LOW) & (away <= V.DAY_HIGH) & (hour <= V.HOUR * 3600) & ok & ok[:, None]
        gap = np.abs(T.wrap(az[:, None] - az)); self.fit &= gap >= T.APART
        self.near = gap <= V.NEAR; self.cos = np.cos(np.radians(az[:, None] - az)); self.date = date

    def run(self, k):
        rng = np.random.default_rng([7, k]); a, b = [], []
        for d in np.unique(self.date):                       # one partner day for all trains of a day: days stay whole
            mine = np.flatnonzero((self.date == d) & self.fit.any(1))
            if not len(mine):
                continue
            days = np.unique(self.date[self.fit[mine].any(0)]); take = days[rng.integers(len(days))]
            for i in mine:
                c = np.flatnonzero(self.fit[i] & (self.date == take))
                if len(c):
                    a.append(i); b.append(c[rng.integers(len(c))])
        a, b = np.array(a), np.array(b); used = np.unique(self.date[a]); day = np.searchsorted(used, self.date[a])
        stand_ins = lambda keep, gone: np.array([(p, c, self.cos[i, c]) for p, (i, j) in enumerate(zip(keep, gone))
                                                 for c in np.flatnonzero(self.fit[i] & self.near[j] & (self.date != self.date[j]))]).reshape(-1, 3)
        table, other = stand_ins(a, b), stand_ins(b, a)
        z = self.z; cos = self.cos[a, b]; n = len(used)
        g = V.tests(cos, z[a], z[b], day, n, np.zeros(len(a), bool), WEIGHTS.setdefault(n, V.boot_weights(n)), WEIGHTS)
        if not len(table):
            return [g["S"], g["ci"][0] > 0, False, False, False, False, len(a), n]
        d = V.Draws(table, day, self.date, k); u = d.use
        t = cos[u] * z[a][u] * z[b][u]; seen = float(V.ratio(t.sum(), np.abs(t).sum()))
        p = V.p_of(seen, d.scores(z[a], table[:, 2], z[table[:, 1].astype(int)]))
        x, sx = V.expected(table, z[a], z[table[:, 1].astype(int)], len(a)); y, sy = V.expected(other, z[b], z[other[:, 1].astype(int)], len(a))
        p_day = V.day_difference(cos * z[a] * z[b], x + y, sx + sy, day, n, WEIGHTS[n])[2]
        word, five = V.verdict(g, p, p_day, 0.0)
        return [g["S"], g["ci"][0] > 0, p < 0.05, p_day < V.DAY_CUT, word == "stands", five, len(a), n]


def many(job):
    kind, share, ks = job
    if kind == "wrong":
        return [WRONG.run(k) for k in ks]
    code = ["W1", "W1 trains", "W2", "W3", "W4", "W4 +0.33"].index(kind)
    return [judge(WORLDS.case, *WORLDS.zs(kind, share, np.random.default_rng([code, k]))) for k in ks]


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("clicks"); p.add_argument("geometry"); p.add_argument("--recorder", required=True)
    p.add_argument("--worlds", type=int, default=2000)
    p.add_argument("--as-planned", action="store_true", help="trains with the constants as first written")
    a = p.parse_args()
    case = S.sample(a.clicks, a.geometry.split(","), a.recorder.split(","), how=T.PLANNED if a.as_planned else None)
    WORLDS = Worlds(case); WRONG = Wrong(WORLDS)
    print("program gate_tracks.py;", a.worlds, "worlds of each kind")
    print(f"skeleton: {len(case.trains)} trains, {WORLDS.n} whales by the linking rule, {len(case.rows)} pairs on {len(case.days)} station-days, twins flagged {case.twins.mean():.1%}")
    print(f"pairs that can be scored: true partner {len(case.rows)}; with a stranger of the same hour {len(case.draws.use)} on {len(np.unique(case.day[case.draws.use]))} station-days; with a stranger of any hour {len(case.published.use)}")
    size = np.abs(np.r_[case.rows[:, 3] / case.rows[:, 4], case.rows[:, 5] / case.rows[:, 6]])
    zt = np.abs(case.table[:, 3] / case.table[:, 4])
    print(f"size of drift over its error, median: true partners {np.median(size):.2f}, strangers {np.median(zt):.2f}")
    print(f"pairs with a stranger for one of the two whales (added test): {len(np.union1d(case.table[:, 0], case.other[:, 0]))}")
    ks = np.array_split(np.arange(a.worlds), 24); rate = {}
    with ProcessPoolExecutor(3) as pool:                      # started after the globals exist, so that workers inherit them
        for kind, target in (("W1", None), ("W1 trains", None), ("W2", 0.30), ("W3", 0.30), ("W4", 0.33)):
            f = WORLDS.strength(kind, target) if target else 0.0
            r = np.array([x for part in pool.map(many, [(kind, f, k) for k in ks]) for x in part], float)
            m = rate[kind] = dict(zip(COLUMNS, r.mean(0)))
            print(f"{kind}: common share of variance {f:.2f}, S mean {np.nanmean(r[:, 0]):+.3f}, sd {np.nanstd(r[:, 0]):.3f}")
            print(f"   'stands' {m['stands']:.1%}; its five conditions alone {m['five']:.1%}; 'falls' {m['falls']:.1%}")
            print(f"   one by one: interval above 0 {m['interval']:.1%}, p<.05 {m['p']:.1%}, p_day<{V.DAY_CUT} {m['p_day']:.1%}, opposite below 0 {m['opposite']:.1%}, both halves above 0 {m['halves']:.1%}, "
                  f"above 0 without twins {m['no_twins']:.1%}, without two heaviest {m['no_two']:.1%}, S at least 0.165 {m['size']:.1%}")
            print(f"   five conditions with the plan's p alone (each pair draws its stranger by itself, p<.05 in {m['p_alone']:.1%}): {m['five_old']:.1%}")
            print(f"   five conditions with the published strangers (any other day, any hour, p<.05 in {m['p_published']:.1%}): {m['five_published']:.1%}", flush=True)
        r = np.array([x for part in pool.map(many, [("wrong", 0, k) for k in ks]) for x in part], float); m = r.mean(0)
        print(f"real wrong partners: {m[6]:.0f} pairs on {m[7]:.0f} station-days, S mean {np.nanmean(r[:, 0]):+.3f}, sd {np.nanstd(r[:, 0]):.3f}, "
              f"interval above 0 {m[1]:.1%}, p<.05 {m[2]:.1%}, p_day {m[3]:.1%}, 'stands' {m[4]:.1%}, five conditions {m[5]:.1%}")
    for kind in ("W1", "W1 trains", "W2", "W3"):
        worst = max(rate[kind]["stands"], rate[kind]["five"])
        print(f"REQUIRED at most 5% 'stands' in {kind}: {worst:.1%} (the larger of the two readings)", "pass" if worst <= 0.05 else "FAIL")
    print(f"REPORTED W3 fools the published scheme: {rate['W3']['five_published']:.1%}")
    print(f"REQUIRED at least 80% 'stands' in W4: {rate['W4']['stands']:.1%}", "pass" if rate["W4"]["stands"] >= 0.8 else "FAIL",
          f"(five conditions alone {rate['W4']['five']:.1%}", "pass)" if rate["W4"]["five"] >= 0.8 else "FAIL)")
    print(f"REQUIRED at most 5% 'stands' with real wrong partners: {max(m[4], m[5]):.1%}", "pass" if max(m[4], m[5]) <= 0.05 else "FAIL")
