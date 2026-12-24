"""Asked after the score: the score without tracks at whose delay clicks go on after the end, at half the rate of the last minute or more. Such an
end may be a cut by the program, or a second whale at the same angle.

    python3 silent.py FOLDER OUT"""

import sys
from multiprocessing import Pool

import numpy as np

import score
import seam

seam.FOLDER = sys.argv[1]


def main(out):
    F = score.load(out)
    with Pool(4) as p:
        R = dict(p.map(seam.f, [f[0] for f in F], chunksize=1))
    for most in (0.7, 0.5, 0.3):
        G, n = [], 0
        for d, s, x, y, z, f, b, w in F:
            r = {round(o[-1], 1): o[3] / max(o[2], 1) for o in R[d]}
            k = np.array([r[round(v, 1)] < most for v in y])
            n += (~k).sum()
            if k.any():
                G.append((d, s, x[k], y[k], z[k], f[k], score.blocks(x[k]), w))
        print(
            f"clicks go on at {most:.0%} of the rate or more: {n} tracks left out.", score.text(score.result(*score.tables(G), [g[1] for g in G])), flush=True
        )


if __name__ == "__main__":
    main(sys.argv[2])
