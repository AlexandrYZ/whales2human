"""What about the minutes of 2019 that no detailed page draws? Asked by @solucas1 in #2964, written after the score.

python3 -I rest.py CLALL PAGES.npz S160W S148M [FOLDER]

1. The report also draws whole days. How far does each circle on these pages stand from a marked minute?
2. Which dives of 10 minutes and 200 m or more have no mark, and what do the plots and the click lists show there?
3. How often does a click list start a buzz in a minute without a mark, on drawn and on undrawn minutes?

With FOLDER it writes FOLDER/third, the table that @solucas1 tried: sw19_255b gets its marks from its click list, and
the dives of sw19_244a that lost five marks or more leave the baseline. So no mark in it comes from a plot.

Inputs as in lists.py and plots.py. About a minute.
"""
import datetime as dt
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))     # python3 -I leaves this folder out
from lists import load, runs, second_zero  # noqa: E402
from plots import MINUTE, Plots, dives, hit_dives, save, tables  # noqa: E402

LONG, DEPTH = 10, 200                   # minutes and metres of a dive that counts in step 2


def say(x):
    return f"{dt.datetime.fromtimestamp(x, dt.UTC):%d %b %H:%M}"


def off(x, minutes):
    """Seconds from a moment to the nearest of these minutes, 0 inside one."""
    return np.clip(np.maximum(minutes - x, x - minutes - MINUTE), 0, None).min(initial=np.inf)


def on_page(plots, k, detail=None):
    """The minutes of a recording that its pages cover. Of all pages, or of one kind."""
    t = plots.tab[k][0]
    out = np.zeros(len(t), bool)
    for p in plots.pages:
        if p["tag"] == k and detail in (None, p["detail"]):
            out |= (t >= p["left"]) & (t + MINUTE <= p["right"])
    return out


def day_pages(plots, year):
    print("1. minutes with a value: recording, all, on a detailed page, on a day page only | circles in the last, "
          "outside a marked minute, 30 s or more from one | marked minutes in the last, 30 s or more from a circle | "
          "clock labels of the day pages off by up to")
    total = np.zeros(8, int)
    for k in year:
        t, z, y, base = plots.tab[k]
        value, fine = np.isfinite(y), on_page(plots, k, True)
        only, mark = on_page(plots, k) & ~fine & value, t[y > 0]
        circle = np.concatenate([p["buzz"] for p in plots.pages if p["tag"] == k and not p["detail"]] + [[]])
        i = np.clip(np.searchsorted(t, circle, "right") - 1, 0, None)
        here = circle[only[i] & (circle >= t[i]) & (circle < t[i] + MINUTE)]
        marked = t[only & (y > 0)]
        far = [np.clip(np.maximum(circle - m - MINUTE, m - circle), 0, None).min() for m in marked]
        away = [off(x, mark) for x in here]
        row = [value.sum(), (fine & value).sum(), only.sum(), len(here), sum(x > 0 for x in away),
               sum(x >= 30 for x in away), len(marked), sum(x >= 30 for x in far)]
        total += np.array(row, int)
        clock = [p["clock"] for p in plots.pages if p["tag"] == k and not p["detail"]]
        print("  ", k, *row[:3], "|", *row[3:6], "|", *row[6:], "|", f"{max(clock):.0f} s" if clock else "no day page")
    print("   all", *total[:3], "|", *total[3:6], "|", *total[6:])


def bare_dives(plots, year, lists):
    print(f"\n2. dives of {LONG} minutes and {DEPTH} m or more without a mark, a value in every minute")
    n = 0
    for k in year:
        t, z, y, base = plots.tab[k]
        page = on_page(plots, k)
        circle = np.concatenate([p["buzz"] for p in plots.pages if p["tag"] == k and p["detail"]] + [[]])
        for a, b in dives(z):
            if b - a < LONG or np.nanmax(z[a:b]) < DEPTH:
                continue
            n += 1
            if np.isnan(y[a:b]).any() or (y[a:b] > 0).any():
                continue
            inside = lambda s, a=t[a], b=t[b - 1] + MINUTE: int(((s >= a) & (s < b)).sum())
            heard = "no list"
            if k in lists:
                heard = f"{inside(lists[k][0][:, 0])} listed buzzes in {inside(lists[k][1])} clicks"
            print(f"   {k} {say(t[a])}, {b - a} min, {np.nanmax(z[a:b]):.0f} m, {page[a:b].mean():.0%} of it on a "
                  f"page: {inside(np.unique(circle.round()))} circles, {heard}")
    print("   of", n, "such dives with and without marks")


def heard_only(plots, year, lists):
    print("\n3. minutes without a mark: recording, drawn, of them with a listed buzz start | undrawn, the same | "
          "marked minutes, of them with a listed buzz | the undrawn starts without a mark: "
          "seconds to a marked minute, at most")
    for k in year:
        if k not in lists:
            print("  ", k, "no list")
            continue
        t, z, y, base = plots.tab[k]
        q, page = lists[k][0], on_page(plots, k)
        start = np.array([((q[:, 0] >= m) & (q[:, 0] < m + MINUTE)).any() for m in t])
        during = np.array([((q[:, 0] < m + MINUTE) & (q[:, 1] >= m)).any() for m in t])
        i = np.searchsorted(t, q[:, 0], "right") - 1
        lone = q[(i >= 0) & (q[:, 0] < t[i] + MINUTE) & (y[i] == 0) & ~page[i], 0]
        print("  ", k, *(int(s.sum()) for s in ((y == 0) & page, (y == 0) & page & start)), "|",
              *(int(s.sum()) for s in ((y == 0) & ~page, (y == 0) & ~page & start)), "|",
              *(int(s.sum()) for s in (y > 0, (y > 0) & during)), "|",
              f"{max(off(x, t[y > 0]) for x in lone):.0f}" if len(lone) else "none")


def third(plots, lists, new, folder):
    k = "sw19_255b"
    t, z, y, base = plots.tab[k]
    q = lists[k][0]
    heard = (y == 0) & np.array([((q[:, 0] >= m) & (q[:, 0] < m + MINUTE)).any() for m in t])
    save(new, folder, dict(third=({k: heard}, {"sw19_244a": hit_dives(plots, "sw19_244a")})))


def main(clall, npz, new, old, folder=None):
    plots = Plots(npz, tables(new, old))
    year = sorted(k for k in plots.tab if k.startswith("sw19"))
    lists = {}
    for k, c in load(clall).items():
        if k in year:
            zero = second_zero(c, plots.tab[k])[0]
            lists[k] = runs(c) + zero, c[:, 0] + zero
    day_pages(plots, year)
    bare_dives(plots, year, lists)
    heard_only(plots, year, lists)
    if folder:
        print()
        third(plots, lists, new, folder)


if __name__ == "__main__":
    if "--help" in sys.argv:
        print(__doc__)
        sys.exit()
    if len(sys.argv) not in (5, 6):
        sys.exit(__doc__)
    main(*sys.argv[1:])
