"""How much does restoring previous files matter on identical reconstructed rows?"""
from collections import Counter
import csv
import datetime as dt
import gzip
from pathlib import Path
import runpy
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
analysis = runpy.run_path(str(HERE / "compare.py"))
start, read, fmt = (analysis[x] for x in ("start", "read", "fmt"))


def contributors(minutes):
    """A prior file counts if a single track has at least two usable minutes."""
    base = HERE.parent / "adeon"
    short = {Path(r["file"]).name.replace(".1.", ".")
             for r in read(base / "season-files.csv")
             if r["file"].startswith("ble/") and ".1." in r["file"]}
    assert len(short) == 96
    rebuilt = {f for (f, _, kind), tracks in minutes.items()
               if kind == "all" and any(len(w) >= 2 for w in tracks.values())}
    for folder in (base, base / "corrected"):
        count = Counter((r["recording"], r["whale"]) for r in read(folder / "season-windows.csv"))
        old = {f for (f, _), n in count.items() if n >= 2 and f.startswith(("AMAR501.", "AMAR508."))}
        forecasts = Counter(r["recording"] for r in read(folder / "season-forecasts.csv"))
        assert forecasts.keys() <= short
        used, affected = set(), 0
        for f, rows in forecasts.items():
            earlier = {g for g in old if 0 < (start(f) - start(g)).total_seconds() <= 5400}
            used |= earlier
            if earlier - short:
                affected += rows
        print(folder.name, "published earlier files", len(used),
              "outside short inventory", len(used - short), "affected rows", affected,
              "restored outside short at these file starts", len((used - short) & rebuilt))


def intervals(z, cases, short=None):
    dates = [start(key[0]).date() for key, *_ in cases]
    days = sorted(set(dates))
    run = {}
    for day in days:
        prev = day - dt.timedelta(days=1)
        run[day] = run.get(prev, day)

    def stats(ids):
        split, once, diff = analysis["both"](z[ids])
        values = [split, once, diff]
        if short is not None:
            values.append(split - analysis["partial"](short[ids], [3]))
        return values

    print("split once once-minus-split", "restored-minus-short-split" if short is not None else "(full)")
    print("all", len(z), fmt(stats(np.arange(len(z)))))
    omit = [i for i, d in enumerate(dates) if not dt.date(2018,9,9) <= d <= dt.date(2018,9,11)]
    print("omit Sep9-11", len(omit), fmt(stats(omit)))
    for kind, labels in [("day", dates), ("run", [run[d] for d in dates])]:
        groups = [np.flatnonzero(np.array(labels) == d) for d in sorted(set(labels))]
        n = len(groups)
        draws = np.random.default_rng(1522).integers(0, n, size=(10000, n))
        samples = np.array([stats(np.concatenate([groups[i] for i in r])) for r in draws])
        valid = np.isfinite(samples).all(axis=1)
        low, high = np.quantile(samples[valid], [.025, .975], axis=0)
        print(kind, n, "sizes", [len(g) for g in groups], "omitted draws", sum(~valid))
        print("2.5%", fmt(low))
        print("97.5%", fmt(high))


def quality(cases):
    """Post hoc inventory of the published direction-quality warning. No refit."""
    fit = {}
    for site in ("BLE2017-501", "BLE2018-508"):
        path = HERE.parent / "whale-minutes/recordings" / (site + ".csv.gz")
        with gzip.open(path, "rt") as stream:
            for r in csv.DictReader(stream):
                name = "AMAR" + site[-3:] + "." + r["recording"] + ".flac"
                fit[name] = r["fit"]
    focal = [key[0] for key, *_ in cases]
    prior = [{g for g, i in old} - {key[0]} for key, _, _, old, _ in cases]
    for label, test in (("under 70", lambda x: bool(x) and float(x) < 70),
                        ("missing", lambda x: not x)):
        a = {f for f in focal if test(fit[f])}
        b = {f for group in prior for f in group if test(fit[f])}
        print("fit", label, "focal files/rows", len(a), sum(f in a for f in focal),
              "previous files/rows", len(b), sum(bool(group & b) for group in prior))


def main(directory):
    original, restored = [], []
    for folder, save in [(directory, original), (directory / "history", restored)]:
        minutes, edges = analysis["inputs"](folder)
        if folder != directory:
            contributors(minutes)
        cases = analysis["assemble"](minutes, edges)
        if not analysis["coverage"](cases):
            print("STOP at coverage")
            return
        quality(cases)
        save.extend([cases, analysis["estimates"](cases, folder)])
    first, z0 = original
    second, z1 = restored
    index = {key: i for i, (key, *_) in enumerate(second)}
    assert len(index) == len(second)
    fixed = z1[[index[key] for key, *_ in first]]
    keep = [0, 1, 4, 5]
    np.testing.assert_allclose(fixed[:, keep], z0[:, keep], rtol=0, atol=1e-10)
    print("Preserved keys, own inputs, neighbour projection and follow-up", len(first))
    print("Newly eligible rows", len(second) - len(first))
    print("Fixed keys with extra earlier tracks",
          sum(old.keys() < second[index[key]][3].keys() for key, _, _, old, _ in first))
    print("Short inventory, consecutive-date sensitivity")
    intervals(z0, first)
    print("Restored history, entire sample")
    intervals(z1, second)
    print("Restored history, fixed subset")
    intervals(fixed, first, z0)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
