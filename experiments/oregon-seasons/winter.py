"""The other half of the year: January to March against July to September. The plan is plan-winter.md. The programs are those of plan.md, with other lists and a rule of its own for the hearing

python3 winter.py files ARCHIVE.csv             winter.csv, the files of more.csv under the names of their seasons, and winter-pilot.csv, the order in which files are tried for the pilot. ARCHIVE.csv as for days.py
python3 winter.py lay RAW2024 RAW OUT [K N]     as pilot.py lay, and winter.py pilot OUT as pilot.py tell
python3 winter.py lay-heard RAW2024 RAW OUT2 [K N]    winter 2022 once more, files of a deaf instrument passed over. OUT2 holds the other seasons of OUT. winter.py pilot-heard OUT2 writes winter-heard-plants.csv
python3 winter.py power                         how often would the rule hold on made-up years?
python3 winter.py count                         the rule, once, from winter-files.csv (measure.py run and table with winter.csv)
python3 winter.py draw RAW OUT BLIND            as judges.py draw, and winter.py answers OUT A.csv B.csv as judges.py tell. OUT is another folder than that of the first plan
python3 winter.py judged                        the rule after the judges
python3 winter.py monterey MONTEREY.csv HOURS.csv    both places on the days that have an answer for Monterey (monterey.py), and on those with 23 recorded hours there (days.py hours IN SCAN winter.csv). Stops if a day with sound has no answer
"""

import pathlib
import sys

import numpy as np
import pandas as pd

import days
import pilot
import tell
from fetch import save
from more import STRETCHES

HERE = pathlib.Path(__file__).resolve().parent
SEASONS = {  # the parts of a summer before and after the seasons of plan.md, heard by the same hydrophone as the winter between them
    "2016 July to September": "summers 2016 and 2017",
    "2017 January to March": "winter 2017",
    "2017 July to August": "summers 2016 and 2017",
    "2021 August to September": "summers 2021 and 2022",
    "2022 January to March": "winter 2022",
    "2022 July to August": "summers 2021 and 2022",
    "2022 August to September": "summers 2022 and 2023",
    "2023 January to March": "winter 2023",
    "2023 July to August": "summers 2022 and 2023",
}
pilot.LIST, pilot.GATE = "winter-pilot", False
PAIRS = pilot.PAIRS = tell.PAIRS = (("winter 2017", "summers 2016 and 2017"), ("winter 2022", "summers 2021 and 2022"), ("winter 2023", "summers 2022 and 2023"))
tell.SLOTS, tell.HOURS, tell.JUDGED = "winter", None, "winter-judged.csv"


def files(archive):
    q = pd.read_csv(HERE / "more.csv")
    q = q.assign(season=q.season.map(SEASONS))
    save(q, "winter.csv")
    f = days.whole(archive)
    save(days.order(f[f.date.isin(q.date)], [(SEASONS[k], *v) for k, v in STRETCHES.items()], 521), "winter-pilot.csv")
    print(q.groupby("season").agg(days=("date", "nunique"), files=("file", "size")).to_string())


def verdict(low, high, before, after):
    """Shares in percent, one for each year. Summer above winter in all three and by more than 15 points in the mean, and each part of the summers above winter in the mean"""
    return tell.verdict(high - low) and (before - low).mean() > 0 and (after - low).mean() > 0


def rule(q, w, part=None):
    """Winter, summer, and the part of the summer before and after the winter, percent, with the winter's ears and after the judges"""
    a = tell.shares(q)
    middle = {b: q[q.season == x].date.min() for x, b in PAIRS}
    arm = q[q.season.isin(middle)]
    arm = tell.shares(arm.assign(season=np.where(arm.date < arm.season.map(middle), "before ", "after ") + arm.season))
    part = pd.Series(1.0, a.index) if part is None else part
    low, high, before, after = (np.array(v) for v in zip(*((a[x] * part[x], *(w[y] * part[y] * v for v in (a[y], arm["before " + y], arm["after " + y]))) for x, y in PAIRS)))
    for n, (x, y) in enumerate(PAIRS):
        print(f"{x} {low[n]:.1f}%, {y} {high[n]:.1f}% ({before[n]:.1f} before the winter, {after[n]:.1f} after it), {high[n] - low[n]:+.1f} points")
    held = np.isfinite(high).all() and verdict(low, high, before, after)
    print(f"mean {(high - low).mean():+.1f} points, the summers before {(before - low).mean():+.1f}, after {(after - low).mean():+.1f}:", "holds" if held else "does not hold")
    return held


def lay_heard(*a):
    pilot.PASS_DEAF, pilot.ONLY = True, ("winter 2022",)
    pilot.lay(*a)


def hearing(q):
    """Without the recordings of a deaf instrument, those in which the station's own ping is not found, and without a day that keeps fewer than two. And the ears of the winter from the test of hearing without them"""
    v, k, out = pd.read_csv(HERE / "winter-heard-plants.csv"), q[q.ping_s.notna()], q[q.ping_s.isna()]
    assert v.ping_s.notna().all()
    print("recordings of a deaf instrument in the count:", out.groupby("season").size().to_dict(), "from", out.date.min(), "to", out.date.max())
    return k[k.groupby("date").yes.transform("size") >= 2], pilot.ears(new=v)


def without_deaf(q, part=None):
    print("\nBeside it, no verdict, added after the test of hearing was read and before the count: without the recordings of a deaf instrument")
    k, w = hearing(q)
    print("as counted")
    rule(k, dict.fromkeys(w, 1), part)
    print("with the ears of the winter")
    rule(k, w, part)


def count():
    every, q = tell.heard()
    tell.counted(every, q)
    w = pilot.ears()
    print("as counted")
    rule(q, dict.fromkeys(w, 1))
    print("with the ears of the winter")
    held = rule(q, w)
    print("THE RULE:", "held, if it does after the judges too" if held else "open")
    without_deaf(q)
    tell.beside(every, q)


def judged():
    q, w = tell.heard()[1], pilot.ears(lambda *_: None)
    part = tell.confirmed(q)
    print("both judges say sperm whale:", {k: f"{v:.0%}" for k, v in part.items()})
    held = rule(q, w)
    print("and after the judges")
    print("THE RULE, before the judges and after them:", "held" if rule(q, w, part) and held else "open")
    without_deaf(q, part)


def monterey(name, hours):
    m, h, q = pd.read_csv(name).set_index("date").yes, pd.read_csv(hours).set_index("date").hours, tell.heard()[1]
    assert m.index.is_unique and m.isin([0, 1]).all() and h.index.is_unique and h.between(0, 24.01).all()
    late = [d for d in q.date.unique() if h[d] >= 23 and d not in m.index]
    assert not late, f"{len(late)} days with sound off Monterey have no answer, the first is {late[0]}"
    middle = {b: q[q.season == a].date.min() for a, b in PAIRS}
    part = [s if s not in middle else f"{s}, {'before' if d < middle[s] else 'after'} the winter" for s, d in zip(q.season, q.date)]
    q = q.assign(part=part, sea=q.date.map(h), there=q.date.map(m)).dropna(subset=["there"])
    for title, k in (("the days with an answer for Monterey", q), ("those of them with 23 recorded hours or more there", q[q.sea >= 23])):
        day = k.groupby(["season", "part", "date"]).agg(oregon=("yes", "mean"), monterey=("there", "first")).reset_index()
        t = pd.concat([day.groupby(by).agg(days=("date", "size"), oregon=("oregon", "mean"), monterey=("monterey", "mean")) for by in ("season", "part")]).sort_index()
        print(f"{title}: days, percent of the files off Oregon, percent of the days off Monterey")
        print(t.assign(oregon=(100 * t.oregon).round(1), monterey=(100 * t.monterey).round(1)).drop_duplicates().to_string())


def runs(r, old, n, part, block, kept=1.0):
    """A share for each of the days of n, the files of each day: runs of days, a part of them from the second season of old and the rest from the first. Of the files with a whale a part is kept"""
    p = []
    while len(p) < len(n):
        v = old[int(r.random() < part)]
        p += v[(r.integers(len(v)) + np.arange(block)) % len(v)].tolist()
    return r.binomial(n, kept * np.array(p[: len(n)])) / n


def recovered(r, chance, files=24):
    """A pilot: two trains at each level in each file, found with this chance, and some files are louder than others"""
    return r.binomial(2, np.clip(r.beta(4, 4, (files, 1)) * 2 * chance, 0, 1)) / 2


FOUND = np.array([0.1, 0.45, 0.8, 0.95])  # chance at 50, 54, 58 and 62 dB, about as in three files of 2024
MADE_UP = (  # part of the days taken from the second season, in the first and in the second of a pair, the part of the whales that is heard in the first, and if it is another one, the part of the trains that we lay in
    ("no difference, half and half", 0.5, 0.5, 1),
    ("no difference, both like the second season", 1, 1, 1),
    ("no difference, but a quarter of the files with a whale missed in the first season", 1, 1, 0.75),
    ("no difference, but half of them missed", 1, 1, 0.5),
    ("half of the difference of 2023 to 2024", 0.25, 0.75, 1),
    ("the difference of 2023 to 2024", 0, 1, 1),
    ("the same, and a quarter missed in the first season", 0, 1, 0.75),
    ("no difference, but half of the whales missed in the first season, and none of the trains that we lay in", 1, 1, 0.5, 1),
    ("the same, and a quarter of the trains", 1, 1, 0.5, 0.75),
)


def before(first, last):
    """T-1778's shares day by day between two dates, hydrophone 105 alone"""
    f = pd.read_csv(HERE.parent / "oregon-pair" / "files.csv")
    f = f[(f.seconds >= pilot.WHOLE) & f.date.between(first, last)]
    v = (f.train_105 * (1 - f.knocking_105)).groupby(f.date).mean().to_numpy()
    print(f"T-1778 from {first} to {last}: {100 * v.mean():.1f}% on {len(v)} days")
    return v


def power(times=2000):
    """How often does the rule hold, before the judges? Days and files as many as in winter.csv"""
    old = before("2023-10-01", "2023-12-31"), before("2024-07-01", "2024-08-31")
    q, arms = pd.read_csv(HERE / "winter.csv"), []
    for x, y in PAIRS:
        n, m = (q[q.season == v].groupby("date").size() for v in (x, y))
        arms.append((n.to_numpy(), m[m.index < n.index[0]].to_numpy(), m[m.index > n.index[0]].to_numpy()))
    for name, a, b, kept, *trains in MADE_UP:
        held = []
        for block in (5, 10, 20):
            r, k = np.random.default_rng([521, block]), 0
            for _ in range(times):
                v = []
                for x, y, z in arms:
                    low, one, two = runs(r, old, x, a, block, kept), runs(r, old, y, b, block), runs(r, old, z, b, block)
                    w = pilot.handicap(recovered(r, (trains or [kept])[0] * FOUND), recovered(r, FOUND))
                    v.append((low.mean(), w * np.r_[one, two].mean(), w * one.mean(), w * two.mean()))
                v = 100 * np.array(v)
                k += np.isfinite(v).all() and verdict(*v.T)
            held.append(100 * k / times)
        print(f"{name}: holds in " + ", ".join(f"{h:.1f}" for h in held) + "% with runs of 5, 10 and 20 days", flush=True)


if __name__ == "__main__":
    import judges

    todo = {
        "files": files,
        "lay": pilot.lay,
        "pilot": pilot.tell,
        "lay-heard": lay_heard,
        "pilot-heard": lambda out: pilot.tell(out, "winter-heard-plants.csv"),
        "power": power,
        "count": count,
        "draw": judges.draw,
        "answers": judges.answers,
        "judged": judged,
        "monterey": monterey,
    }
    todo[sys.argv[1]](*[pathlib.Path(a) for a in sys.argv[2:5]], *sys.argv[5:])
