"""How many days would have a row of six by chance alone? From the authors' tables, without sound

    python3 chance.py TABLES.zip IN [PROCESSES]

Moves every find of a day by a random time of up to half a second to either side, 20 times, and applies the authors' rule each time. The finds stay as dense as they were, but nothing regular is left. Writes chance.csv
"""

import pathlib
import sys
from multiprocessing import Pool

import numpy as np
import pandas as pd

import count as c
import detector as d

HERE = pathlib.Path(__file__).resolve().parent
TIMES, SHIFT = 20, 0.5


def tables(path):
    global TABLES  # each process opens the archive for itself
    TABLES = c.Tables(path)


def one(day):
    k = d.OLD if day[:4] == "2016" else d.NEW
    t = d.begin(np.sort(TABLES.finds(day, k)[0]), k)
    r = np.random.default_rng([2016, int(day.replace("-", ""))])
    return day, len(t), sum(d.whales(np.sort(t + r.uniform(-SHIFT, SHIFT, len(t)))) > 0 for _ in range(TIMES)) / TIMES


if __name__ == "__main__":
    tables(sys.argv[1])
    with Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 4, tables, sys.argv[1:2]) as pool:
        q = pd.DataFrame(pool.imap(one, sorted(TABLES.names), chunksize=20), columns=["date", "finds", "by_chance"]).set_index("date")
    q["published"] = pd.read_csv(pathlib.Path(sys.argv[2]) / "presence.csv").set_index("date").yn
    q.to_csv(HERE / "chance.csv")
    print("year  days  whales as published  by chance: all days  days without whales  days with whales   finds a day, median")
    for y, g in q.groupby(q.index.str[:4]):
        no, yes = g[g.published == 0], g[g.published == 1]
        print(
            f"{y}  {len(g):4}  {100 * g.published.mean():16.1f}%  {100 * g.by_chance.mean():18.1f}%  {100 * no.by_chance.mean():18.1f}%  {100 * yes.by_chance.mean():15.1f}%  {g.finds.median():18,.0f}"
        )
