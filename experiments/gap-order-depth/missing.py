"""Bounds on completions of the two nominal transfer comparisons, not imputation."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_transfer
import score
import transfer


def bounds(rows):
    keys = sorted(rows)
    s, d, h, f, y = np.array([rows[k] for k in keys]).T
    missing = ~np.isfinite(y)
    w, rotated = np.empty_like(f), s.copy()
    for a in "ab":
        m = np.array([k[0] == a for k in keys])
        w[m] = 0.5 / m.sum()
        rotated[m] = np.roll(s[m], 1)
    wm = w[missing]
    cap = (d - f)[missing]
    residual = np.where(missing, 0, y - f)
    rivals = np.array([f, h, f - s / 2, f + rotated / 2])
    discount = np.array([0.01, 0.01, 0, 0])

    def margins(r):
        truth = np.where(missing, f, y)
        truth[missing] += r
        step = w @ ((truth - f - s / 2) ** 2)
        return (1 - discount) * (((truth - rivals) ** 2) @ w) - step

    print(
        "issued, missing, observed RMS, margins at capped history",
        len(y),
        len(cap),
        np.sqrt(w @ residual**2 / (1 - wm.sum())),
        margins(np.minimum(cap, 0)),
    )

    # The history comparison alone supplies the sharp lower bound here.
    assert np.all(abs(s[missing]) == 1)
    c = -margins(np.zeros_like(cap))[0] / wm.sum()
    assert 0 < c < 25
    lo = 2 * c / (1 + np.sqrt(1 - 0.04 * c))
    hi = lo + 1e-6
    r = hi * s[missing]
    m = margins(r)
    assert np.all(r <= cap) and min(m) > 0
    # Dual certificate. The minimum of Q - lambda*M_history over r
    # occurs at r = lambda*s / (2 + .02*lambda). All other multipliers are zero.
    lam = 2 * lo / (1 - 0.02 * lo)
    optimum = np.minimum(cap, lam * s[missing] / (2 + 0.02 * lam))
    lower_sq = (wm @ (optimum**2) - lam * margins(optimum)[0]) / wm.sum()
    np.testing.assert_allclose(np.sqrt(lower_sq), lo, rtol=0, atol=1e-10)
    print("RMS bounds", lo, hi, "multiplier", lam, "margins", m)


def main(path, folder):
    data = score.read(Path(path))
    train = tuple(
        map(np.array, zip(*score.cases(data, score.records(folder), verbose=False)))
    )
    model = transfer.fit_context(train)
    tags, alt = check_transfer.read(path), check_transfer.model(path, folder)
    for name in transfer.TEST:
        rows = {}
        transfer.collect(data, name, model, issued=rows)
        other = dict(check_transfer.recount(tags, name, 0, alt, distance=True))
        assert rows.keys() == other.keys()
        np.testing.assert_allclose(
            list(rows.values()), [other[k] for k in rows], atol=1e-9, rtol=0
        )
        bounds(rows)


if __name__ == "__main__":
    main(*sys.argv[1:])
