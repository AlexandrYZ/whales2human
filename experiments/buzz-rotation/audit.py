"""Which part of the T-1259 residual accounts for the rotation contrast?"""
import argparse
from statistics import fmean

import numpy as np
import pandas as pd


def verify(cell, loss):
    """Independent scalar computation. Each row sees every donor equally often."""
    donors = list(zip(cell.seconds, cell.expected))
    for row, actual in zip(cell.itertuples(), loss):
        def error(x, e):
            pred = min(60, max(0, row.c + (x - e) / 10))
            return (pred - row.y) ** 2

        direct = [fmean(error(x, e) for x, e in donors),
                  fmean(error(x, row.expected) for x, _ in donors),
                  fmean(error(row.seconds, e) for _, e in donors)]
        np.testing.assert_allclose(actual, direct, rtol=0, atol=1e-10)


def rotate(cell, rng):
    """Columns move both, observed only, expected only, using paired draws."""
    n = len(cell)
    x, e, c, y = (cell[k].to_numpy() for k in ["seconds", "expected", "c", "y"])
    donors = (np.arange(n) - np.arange(n)[:, None]) % n
    residuals = np.stack([x[donors] - e[donors], x[donors] - e, x - e[donors]])
    errors = (np.clip(c + .1 * residuals, 0, 60) - y) ** 2
    np.testing.assert_allclose(errors[0, 0], (cell.cue - y)**2, rtol=0, atol=1e-10)
    exact = errors.mean(axis=1).T
    verify(cell, exact)
    draws = rng.integers(n, size=999)
    return exact - errors[0, 0, :, None], errors.mean(axis=2)[:, draws]


def means(rows):
    return rows.groupby("a")[["both", "X", "E"]].mean().mean().to_numpy()


def fmt(seq):
    return " ".join(f"{v:+.6f}" for v in seq)


def audit(d, active):
    rng = np.random.default_rng(216)
    keys = ["a", "run", "starts"] + (["active"] if active else [])
    d = d.sort_values(["a", "br"]).assign(active=d.seconds > 0)
    d["cell"] = d.groupby(keys).ngroup()
    n_dir = d.groupby("a").size()
    assert len(n_dir) == 2
    draws = np.zeros((3, 999))
    for _, cell in d.groupby("cell"):
        assert cell.ar.is_monotonic_increasing
        excess, sampled = rotate(cell, rng)
        d.loc[cell.index, ["both", "X", "E"]] = excess
        d.loc[cell.index, "moves"] = cell.seconds.nunique() > 1
        draws += sampled * len(cell) / (2 * n_dir[cell.a.iloc[0]])

    observed = ((d.cue - d.y)**2).groupby(d.a).mean().mean()
    ranks = (draws <= observed + 1e-10).sum(axis=1)
    both, x, e = means(d)
    share = (x + both - e) / 2
    fixed = d[d.moves == False]  # noqa: E712
    fixed_excess = (fixed.both / fixed.a.map(n_dir)).sum() / 2
    movable = len(d) - len(fixed)
    status = ("insufficient" if movable < 20 else
              "survives" if ranks[1] < .05 * 999 and x > 0 else "fails")
    print("split" if active else "original", "cells", d.cell.nunique(),
          "movable X", movable, "observed", f"{observed:.6f}",
          "counts", *ranks, "excess", fmt([both, x, e]), status)
    print("  contributions X E", fmt([share, both-share]),
          "constant-X cells (joint)", fmt([fixed_excess]))
    for a, sub in d.groupby("a"):
        print(" ", a, len(sub), fmt(sub[["both", "X", "E"]].mean()))
    omissions = []
    for key in d.cell.unique():
        rest = d[d.cell != key]
        if rest.a.nunique() == 2:
            omissions.append(means(rest))
    print("  deletions", len(omissions), "min", fmt(np.min(omissions, axis=0)),
          "max", fmt(np.max(omissions, axis=0)))
    top = d.assign(magnitude=d.X.abs()).sort_values(
        ["magnitude", "br"], ascending=[False, True]).iloc[0]
    print("  largest |X|", top.a, top.ar, top.b, top.br, fmt([top.X]))
    return ranks[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cases", help="verified T-1259 seconds.csv")
    data = pd.read_csv(parser.parse_args().cases)
    assert len(data) == 1819 and not data.duplicated(["group", "shift", "br"]).any()
    for group, expected in [(182, 25), (186, 609)]:
        for shift in [0, -15, 15]:
            d = data[(data.group == group) & (data["shift"] == shift)]
            print(group, shift, len(d), "order: both X E")
            count = audit(d, False)
            if shift == 0:
                assert count == expected
            audit(d, True)


if __name__ == "__main__":
    main()
