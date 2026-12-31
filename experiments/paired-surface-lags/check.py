"""Check every pair and test support for both routes. Python standard library only.
Run python3 -IB check.py /data/1378.wav from this directory.
"""

import hashlib
import math
import struct
import sys
import wave
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path

F = (48386, 51617, 103106, 104455, 155869, 158344, 206869, 212190)
FS = 120000
C, V, W = 1400, 10, 15
B = Q(1, 20)
D = Q(1, 1000)
A = B / (C - W)
E = 483
SCALE = 10**6
MANIFEST = Path(__file__).with_name("inputs.sha256")
SHA = {
    name: digest
    for digest, name in (r.split() for r in MANIFEST.read_text().splitlines())
}


def verify(path, key):
    if hashlib.sha256(Path(path).read_bytes()).hexdigest() != SHA[key]:
        raise ValueError(f"Input differs from manifest: {key}")


def pcm(file):
    verify(file, "1378.wav")
    with wave.open(str(file), "rb") as w:
        assert w.getparams()[:4] == (2, 2, FS, 216695)
        return tuple(zip(*struct.iter_unpack("<hh", w.readframes(w.getnframes()))))


def taps(a=4000, b=30000):
    return [
        (
            (math.sin(2 * math.pi * b * j / FS) - math.sin(2 * math.pi * a * j / FS))
            / (math.pi * j)
            if j
            else 2 * (b - a) / FS
        )
        * (0.5 + 0.5 * math.cos(j * math.pi / 120))
        for j in range(-120, 121)
    ]


def estimate(X, t, K=None, search=15, r=None):
    if r is None:
        r = 60 if K is None else 120

    def transform(A, i):
        if K is None:
            return A[i] - A[i - 1]
        return math.fsum(u * v for u, v in zip(K, A[i - 120 : i + 121]))

    x = [transform(X[0], j) for j in range(t - r, t + r + 1)]
    y = [transform(X[1], j) for j in range(t - r - search, t + r + search + 1)]

    def dot(a, b):
        return math.fsum(u * v for u, v in zip(a, b))

    def corr(j):
        z = y[j : j + len(x)]
        return dot(x, z) / math.sqrt(dot(x, x) * dot(z, z))

    scores = [corr(i) for i in range(2 * search + 1)]
    j = scores.index(max(scores))
    assert 0 < j < 2 * search and scores.count(scores[j]) == 1
    a, b, c = scores[j - 1 : j + 2]
    dx = (a - c) / (2 * (a + c - 2 * b))
    assert abs(dx) <= 0.5
    return (j - search + dx) * 1e6 / FS, scores[j]


def energies(x):
    prefix = [0, 0]
    for i in range(1, len(x[0])):
        prefix.append(prefix[-1] + sum((ch[i] - ch[i - 1]) ** 2 for ch in x))
    return (
        [0] * 31
        + [prefix[j + 31] - prefix[j - 30] for j in range(31, len(x[0]) - 30)]
        + [0] * 30
    )


def measured(x, energy):
    values = []
    print("frame power low_us high_us")
    for f in F:
        assert energy[f - 1] < energy[f] >= energy[f + 1]
        estimates = [estimate(x, f, K) for K in (taps(), None)]
        assert all(m > 0.8 for z, m in estimates)
        delays = [z for z, m in estimates]
        hull = (
            Q(math.floor(min(delays) * SCALE) - 1, SCALE),
            Q(math.ceil(max(delays) * SCALE) + 1, SCALE),
        )
        print(f, energy[f], *(f"{float(v):.6f}" for v in hull))
        values.append(hull)
    return values


def contrast(hulls, i, j):
    a, b = hulls[i]
    c, d = hulls[j]
    return max(a - d, c - b, 0)


def caps(frames):
    t = Q(frames + 960, FS)
    p = C * A
    image = Q(591, 1000) * ((C + V) * t + 2 * p)
    old = (D + B * ((image + V * t + p) / 240 + Q(2 * W, C - W))) / C
    m = D + B * (image + V * t + D / 2) / 240
    assert m / (C - W) < A
    return old * SCALE, (m + 2 * W * A) * SCALE / (C + W)


def pairs(hulls):
    assert C * A / (2 * (C - V)) < Q(3, FS)
    timing = 0
    residuals = []
    print("frames contrast_us old_us refined_us margin_us residual_limit_us")
    for i, j in combinations(range(8), 2):
        delta = F[j] - F[i]
        if Q(delta - 2 * E, FS) > Q(550, C - V):
            timing += 1
            continue
        assert i % 2 == 0 and j == i + 1
        gap = contrast(hulls, i, j)
        old, bound = caps(delta)
        assert gap > old + 4 > bound + 4
        residuals.append((gap - bound) / 2)
        print(
            F[i],
            F[j],
            *(
                f"{float(v):.6f}"
                for v in (gap, old, bound, gap - bound - 4, residuals[-1])
            ),
        )
    assert timing == 24 and len(residuals) == 4
    for allowance in [2, Q(5, 2)]:
        print(
            f"At {float(allowance)} us: {timing} by time and {sum(r > allowance for r in residuals)} by lag"
        )


def geometry(hulls):
    # Equivalent lengths. The 26 mm covers any point on the chord.
    p = Q(26, 1000)
    assert C * A / 2 + Q(3 * V, FS) < p
    r = 10 * Q(141, 139)

    def terms(i, j, change):
        t = Q(F[j] - F[i] + 2 * E, FS)
        m = (r + V) * t + 2 * p
        z = (contrast(hulls, i, j) - 4) * C / (SCALE * B) - Q(2 * W, C - W) - change / B
        assert z > 0
        return m, z

    limits = []
    for i in range(0, 8, 2):
        m, z = terms(i, i + 1, D)
        limits.append(p + m / z)
        if i == 0:
            floor = (240 * z - 3 * m) / (C + V + 3 * r)
            assert floor * FS >= 4500
    assert max(limits) < 6
    print("Common-route range caps (m)", *(f"{float(v):.6f}" for v in limits))
    for k in range(0, 6, 2):
        for i, j in [(k, k + 3), (k + 1, k + 2)]:
            m, z = terms(i, j, Q(75, 10000))
            assert p + m / z < 240
    assert Q(550 * FS, C - V) < 47491
    print(
        "Six changes of surface label excluded. First-pair delay floor (ms)",
        f"{float(floor * 1000):.6f}",
    )


def merge(parts):
    out = []
    for x, y in sorted(parts):
        if x > y:
            continue
        if not out or x > out[-1][1]:
            out.append((x, y))
        else:
            out[-1] = (out[-1][0], max(out[-1][1], y))
    return out


def allowed(energy, f, direct, threshold):
    # Continuous offsets, not just integer arrival times. Each high
    # sample permits a closed interval. File margins always pass.
    n = len(energy)
    windows = [(-math.inf, 31 + E), (n - 32 - E, math.inf)]
    windows.extend((i - E, i + E) for i, v in enumerate(energy) if v >= threshold)
    for x, y in merge(windows):
        yield (x - f, y - f) if direct else (f - y, f - x)


def trace(energy, chain):
    assert Q(97, 100) < Q(139, 141) ** 2
    previous = None
    intervals = []
    for f, role in chain:
        direct = role == "D"
        u, v = (100, 97) if direct else (97, 100)
        if previous is None:
            assert f == 51617
            projection = [(4500 - E, 47491 + E)]
        else:
            a, b, prev, prev_direct = previous
            assert f > prev + 2 * E
            if prev_direct and not direct:
                assert prev + max(y for x, y in intervals) < f - E
            offset = 3 * (f - prev)
            projection = merge(
                (
                    (a * x - (b + v) * E - offset) // u,
                    -(-(b * y + (a + u) * E + offset) // v),
                )
                for x, y in intervals
            )
        threshold = energy[f] * 31 // 3234 + 1
        intervals = merge(
            (max(i, x), min(j, y))
            for i, j in allowed(energy, f, direct, threshold)
            for x, y in projection
        )
        print(f, role, threshold, projection, intervals)
        if f == chain[-1][0]:
            assert not intervals
            for x, y in projection:
                l, h = (f + x - E, f + y + E) if direct else (f - y - E, f - x + E)
                assert 31 < l <= h < len(energy) - 32
                peak = max(energy[l : h + 1])
                assert peak < threshold
                print("terminal centers and maximum", l, h, peak)
        else:
            assert intervals
        previous = u, v, f, direct


def main(file):
    x = pcm(file)
    energy = energies(x)
    assert len(energy) == 216695
    hulls = measured(x, energy)
    pairs(hulls)
    geometry(hulls)
    print("frame route threshold projected retained")
    trace(energy, [(51617, "S"), (155869, "D")])
    trace(
        energy,
        [(51617, "D"), (103106, "S"), (104455, "D"), (155869, "S"), (206869, "S")],
    )
    print(
        "Conditional lower bound on largest selected/partner energy ratio: 3234/31,",
        f"{10 * math.log10(3234 / 31):.6f} dB",
    )


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
