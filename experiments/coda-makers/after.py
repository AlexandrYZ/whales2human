#!/usr/bin/env python3
"""Checks that came after the score, after the comments of @lemonleks. They have no vote.

  after.py             reads results/sets.csv and the whales of experiments/whale-minutes, writes results/after.txt. Needs numpy and scipy

1. Do clear rows have the spacing of a sperm whale that hunts there? A row fits if a whale followed at its recorder within two hours (60 clicks, measured spacing) has a
   spacing at most 0.2 ms from its own. By chance: the same rows against the whales near the rows of other encounters of the group.
2. The share of clear rows over that of the hunting sets in the same recordings, with an interval from resampled encounters."""
import argparse, csv, datetime as dt, gzip, pathlib, sys
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import makers as M

NEAR, FITS = 2 * 3600, 0.2


def main():
    argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter).parse_args(); out = []; say = lambda x: (print(x), out.append(x))
    when = lambda s: dt.datetime.strptime(s, "%Y%m%dT%H%M%SZ").timestamp(); test = [r for r in M.read(HERE / "results/sets.csv") if r["split"] == "test"]; whales = {}
    for name in {r["recorder"] for r in test}: whales[name] = [(when(r["recording"]), float(r["pulses"])) for r in csv.DictReader(gzip.open(HERE.parent / f"whale-minutes/whales/{name}.csv.gz", "rt")) if int(r["clicks"]) >= 60 and r["pulses"]]
    say("1. Rows with the spacing of a sperm whale that hunts there within two hours")
    for g in ("blake", "near"):
        rows = [r for r in test if M.TESTED[r["group"]] == g and r["kind"] == "run"]; e = M.encounters(rows); size = [np.array([p for t, p in whales[r["recorder"]] if abs(t - when(r["recording"])) <= NEAR]) for r in rows]; ms = np.array([float(r["spacing"]) for r in rows])
        fit = lambda i, j: (abs(size[j] - ms[i]) <= FITS).any()
        for name, k in (("clear", [i for i, r in enumerate(rows) if r["clear"] == "1"]), ("not clear", [i for i, r in enumerate(rows) if r["clear"] != "1"])):
            own = np.mean([fit(i, i) for i in k]); by = np.mean([np.mean([fit(i, j) for j in range(len(rows)) if e[j] != e[i]]) for i in k]); say(f"  {M.NAMES[g] + ', ' + name:54s} {sum(fit(i, i) for i in k):3d} of {len(k):3d} = {own:4.0%}, against whales of other encounters {by:4.0%}; under 2.6 ms {np.mean(ms[k] < 2.6):4.0%}")
    say("2. Share of clear rows over that of the hunting sets in the same recordings"); rng = np.random.default_rng(0)
    for g in ("blake", "near"):
        rows = [r for r in test if M.TESTED[r["group"]] == g and r["kind"] in ("run", "hunting")]; e = M.encounters(rows); ok = np.array([int(r["clear"]) for r in rows]); run = np.array([r["kind"] == "run" for r in rows]); n = e.max() + 1; c = [np.bincount(e, w, n) for w in (ok * run, run, ok * ~run, ~run)]
        i = rng.integers(0, n, (M.TIMES, n)); a, b, x, y = (v[i].sum(1) for v in c)
        with np.errstate(divide="ignore", invalid="ignore"): q = (a / b) / (x / y)
        say(f"  {M.NAMES[g]:40s} {c[0].sum() / c[1].sum():.0%} over {c[2].sum() / c[3].sum():.0%} = {(c[0].sum() / c[1].sum()) / (c[2].sum() / c[3].sum()):.1f} times ({np.nanpercentile(q, 2.5):.1f} to {np.nanpercentile(q, 97.5):.1f})")
    (HERE / "results/after.txt").write_text("\n".join(out) + "\n")


if __name__ == "__main__": main()
