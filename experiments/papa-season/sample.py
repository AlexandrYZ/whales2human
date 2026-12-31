"""A small sample to hold the ear against the sound of Ocean Station Papa: the first bytes of twelve files, 90 MB. None is kept

python3 sample.py         fetches the byte ranges of sample.csv and stops if one of them has another SHA-256. Only then read.py, as it is, decodes and reads them:
                          the eight rows of clicks that were laid into other sound, all pieces of the twelve files and the rows laid into them. Stops if one is not as in the tables here
python3 sample.py make    how sample.csv was made: the files of the eight laid rows, and for each season and instrument one file by lot, of those in the count with a marked piece,
                          an unmarked one and laid rows. Fetches the twelve files whole, 1 GB, holds them against the MD5 of the archive and seals the part that read.py takes
"""

import base64
import hashlib
import json
import pathlib
import sys
import tempfile

import numpy as np
import pandas as pd

# isort: split
import read
from season import HERE, LEARN, NEW, OLD, TEST, pieces

TABLES = {n: (pd.read_csv(HERE / f"pieces-{n}.csv.gz"), pd.read_csv(HERE / f"laid-{n}.csv.gz")) for n in (TEST, LEARN)}


def expected(begin):
    """The rows of one file in the tables: its pieces, the rows laid into them, and the name of the table"""
    for name, tables in TABLES.items():
        some, laid = (t[t.begin == begin] for t in tables)
        if len(some):
            return some.sort_values("piece"), laid.sort_values(["piece", "level"]), name


def make():
    q, rng, use = pieces(TEST)[0], np.random.default_rng(5170), {begin: "" for begin, _ in read.WHALES}
    q = q[q.begin.isin(TABLES[TEST][1].begin)]
    for instrument in (OLD, NEW):
        for season in ("summer", "winter"):
            marks = q[(q.deployment == instrument) & q.season.str.startswith(season)].groupby("begin").mark.agg(["size", "sum"])
            use[str(rng.choice(marks.index[(marks["size"] == read.PIECES) & marks["sum"].between(1, read.PIECES - 1)]))] = season
    rows, listed, whale = [], read.listed("02").set_index("begin"), {w: n for n, w in enumerate(read.WHALES)}
    for begin, season in use.items():
        f = listed.loc[begin]
        whole, taken = read.fetch(f["name"], f.generation, 0, f.bytes), []
        if base64.b64encode(hashlib.md5(whole).digest()).decode() != f.md5:
            raise SystemExit(f"{f['name']} is not the file of files/02.csv.gz")
        read.fetch, fetch = lambda name, generation, a, z: taken.append(z) or whole[a:z], read.fetch
        read.sound(f["name"], f.generation, f.bytes)
        read.fetch = fetch
        some, laid, table = expected(begin)
        for r in some.itertuples():
            marked = r.score >= 15 and r.clicks >= 10 and not r.clock and r.thump < -4
            rows.append(
                (
                    f.deployment,
                    season,
                    begin,
                    r.piece,
                    whale.get((begin, r.piece), ""),
                    "marked" if marked else "unmarked",
                    r.noise,
                    r.score,
                    r.clicks,
                    r.start,
                    r.end,
                    (laid.piece == r.piece).sum(),
                    f"pieces-{table}.csv.gz",
                    f["name"],
                    f.generation,
                    0,
                    taken[-1] - 1,
                    hashlib.sha256(whole[: taken[-1]]).hexdigest(),
                )
            )
    names = "deployment season begin piece whale mark noise score clicks start end laid table name generation first_byte last_byte sha256"
    pd.DataFrame(rows, columns=names.split()).to_csv(HERE / "sample.csv", index=False)


def same(begin, said):
    """Stops if one number is not the one of the tables"""
    some, laid, _ = expected(begin)
    for r in said:
        want = some[some.piece == r["piece"]].iloc[0]
        for k, v in r.items():
            if k != "laid" and (v != want[k] if isinstance(v, str) else abs(v - want[k]) > 1e-6):
                raise SystemExit(f"{begin}, piece {r['piece']}: {k} is {v} here and {want[k]} in the table")
    new = [(r["piece"], *one) for r in said for one in r.get("laid", [])]
    old = laid[["piece", "whale", "level", "score", "clicks", "clock", "thump", "own", "arrives"]].to_numpy(float)
    if len(new) != len(old) or (len(old) and np.abs(np.array(new, float) - old).max() > 1e-6):
        raise SystemExit(f"{begin}: the laid rows are {new} here and {old.tolist()} in the table")
    return len(said), len(new)


def main():
    q, held, n = pd.read_csv(HERE / "sample.csv", dtype=dict(generation=str)), {}, np.zeros(2, int)
    files = q.drop_duplicates("begin")
    for r in files.itertuples():
        held[r.name] = read.fetch(r.name, r.generation, r.first_byte, r.last_byte + 1)
        if hashlib.sha256(held[r.name]).hexdigest() != r.sha256:
            raise SystemExit(f"{r.name}: these bytes are not those of sample.csv")
    print(f"{len(files)} byte ranges, {sum(map(len, held.values())) / 1e6:.0f} MB, each with the SHA-256 of sample.csv. The rows that are laid in:")
    read.fetch = lambda name, generation, a, z: held[name][a:z]  # from here on nothing else can be decoded
    with tempfile.TemporaryDirectory() as work:
        read.whales(work)
        listed, out = read.listed("02"), pathlib.Path(work) / "said.json"
        for r in files.itertuples():
            read.day((out, listed[listed.begin == r.begin].to_dict("records"), pathlib.Path(work) / "whales.npz"))
            some = same(r.begin, json.loads(out.read_text()))
            n += some
            print(f"{r.begin}, {r.deployment}, {r.season if isinstance(r.season, str) else 'spring or autumn'}: {some[0]} pieces, {(q[q.begin == r.begin]['mark'] == 'marked').sum()} of them marked, and {some[1]} trials with a laid row, as in the tables")
    print(f"all {n[0]} pieces and {n[1]} trials are the same")


if __name__ == "__main__":
    make() if sys.argv[1:] == ["make"] else main()
