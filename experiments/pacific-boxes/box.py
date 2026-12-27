"""The four-hydrophone landers of Ocean Networks Canada ("box array"), through the program for the ADEON landers.

Build by https://wiki.oceannetworks.ca/display/PLATFORM/Hydrophone+Arrays, metres, z up, frame north = from the line BD towards AC."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "adeon"))
import lander as L  # noqa: E402
import numpy as np  # noqa: E402

HYD = np.array([[0, 0, 2.175], [-0.70, 0.71, 1.175], [0, 0, 1.175], [0.70, 0.71, 1.175]])   # A, B, C, D


def use(depth, late=300e-6):
    """Puts this build into the program for the landers, for water of `depth` metres and clocks up to `late` seconds apart."""
    L.VERT = HYD - HYD.mean(0)
    L.DELTA = np.array([L.VERT[j] - L.VERT[i] for i, j in L.PAIRS])
    L.PINV = np.linalg.pinv(L.DELTA)
    L.cand = lambda t, az, el, maxlag, daz, mind: echoes(t, az, el, daz, mind, depth)
    return dict(maxlag=int(np.ceil((1.42 / L.C + 2 * late) * L.FS)) + 2, h=64)   # 1.42 m are 15 samples of 1/16000 s


_cand = L.cand


def echoes(t, az, el, daz, mind, depth):
    """Pairs of a click and its surface echo. In deep water the echo comes after the whale's next clicks (up to 2 depth / C later),
    so the delay has to agree with the one that the two elevations imply in flat water."""
    i, j = _cand(t, az, el, 2 * depth / L.C, daz, mind)
    if not len(i):
        return i, j
    a, b = np.tan(np.radians(el[i])), np.tan(np.radians(el[j]))
    r = 2 * depth / np.maximum(a + b, 1e-3)
    want = (np.hypot(r, r * b) - np.hypot(r, r * a)) / L.C
    ok = abs(t[j] - t[i] - want) < 0.05 + 0.08 * want
    return i[ok], j[ok]


def shift(x, late):
    """Undoes clock errors: late[c] seconds by which hydrophone c is late."""
    f = np.fft.rfftfreq(x.shape[1], 1 / L.FS)
    return np.fft.irfft(np.fft.rfft(x, axis=1) * np.exp(2j * np.pi * f[None] * np.asarray(late)[:, None]), x.shape[1], axis=1).astype("f4")


def clocks(d, most=4000, start=((0, 0, 0),), seed=0):
    """How late are B, C and D against A? Every click must arrive with the speed of sound, from wherever it comes.

    d: rows of detect(). An error of the clocks moves every measured slowness by the same vector, so the unit sphere has its
    centre elsewhere. Returns the lateness in seconds, the speed of sound found (nominal is L.C), the middle error of the
    norm before and after, and the smallest singular value: how well the directions of these clicks fix all three clocks."""
    from scipy.optimize import least_squares

    s = d[(d[:, 6] < 0.3) & (d[:, 7] > 0.6)][:, 2:5].astype(float)
    if len(s) > most:
        s = s[np.random.default_rng(seed).permutation(len(s))[:most]]
    move = -L.C * L.PINV @ np.array([[(j == c) - (i == c) for c in (1, 2, 3)] for i, j in L.PAIRS], float)   # slowness per second of lateness

    def res(p):
        return np.linalg.norm(s - (move @ (p[:3] * 1e-6)), axis=1) * p[3] - 1

    best = None
    for o in start:
        r = least_squares(res, [*o, 1.0], loss="soft_l1", f_scale=0.01, x_scale=[10, 10, 10, 0.01], bounds=([-2000] * 3 + [0.98], [2000] * 3 + [1.02]))   # far away any plane is a sphere
        if best is None or r.cost < best.cost:
            best = r
    sv = np.linalg.svd(best.jac[:, :3] * 10, compute_uv=False)[-1] / np.sqrt(len(s))
    return dict(late=np.r_[0, best.x[:3]] * 1e-6, sound=L.C * best.x[3], before=float(np.median(abs(res(np.array([0, 0, 0, 1.0]))))), after=float(np.median(abs(best.fun))), fixed=float(sv), n=len(s))


def ready(late):
    """Rows of detect() with the lateness taken out."""
    move = -L.C * L.PINV @ np.array([[(j == c) - (i == c) for c in (1, 2, 3)] for i, j in L.PAIRS], float)

    def f(d):
        d = d.copy()
        d[:, 2:5] -= move @ np.asarray(late)[1:]
        return d

    return f
