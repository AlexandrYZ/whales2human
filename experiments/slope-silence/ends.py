"""Does a whale really fall silent where its track ends? A second reading of the sound that uses no click finder, train or track of the first.

    python ends.py known FOLDER LIST.tsv OUT.csv FILE [FILE ...]     windows whose answer is known, from tracks of the files named
    python ends.py sample FOLDER LIST.tsv OUT.csv                    the sample of plan.md
    python ends.py tell OUT.csv

FOLDER: tables of tracks.py and tables.py. LIST.tsv: name, bytes, md5 of the archive. Only the pieces of sound that are needed are fetched.

A window runs from 300 s before to 330 s after a moment. On the hydrophones at 175, 200 and 275 m (not the weak one) the loudest moments of the
sound at 200 m are taken, at most three a second, and for each the angle and the bend of the wave at which the
whitened correlations of the three agree best. The
program gets the window and one angle at its beginning. It is not told where the track ends. In every 30 s it asks if arrivals come from that
angle: 6 or more within 0.02 in sine, three times as many as beside it. The angle then follows the arrivals."""
import csv
import io
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.fft import ifft, irfft, rfft, rfftfreq

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "joint-silence"), str(HERE)]
import joint_silence as js
import noise as far
import score

far.URL = "https://storage.googleapis.com/noaa-passive-bioacoustic/"
FS, BEFORE, AFTER, BIN = 9766, 300, 330, 30
Z = np.array([175.0, 200.0, 275.0])
SINES = np.arange(-0.8, 0.8001, 0.004)
NFFT, HALF = 1024, 128
F = rfftfreq(NFFT, 1 / FS)
BAND = (F > 1900) & (F < 4600)
PAIRS = (1, 0), (1, 2), (0, 2)
CURVE = np.arange(12) * 4 / (75.0 ** 2 / 2 / 1500 * FS)      # 1 / range, from a flat wave to a whale 417 m away
D = Z - Z[1]
LATE = np.array([D * s + D ** 2 * (1 - s * s) * c / 2 for s in SINES for c in CURVE]) / 1500 * FS       # samples after the hydrophone at 200 m
LAG = np.round(np.array([LATE[:, b] - LATE[:, a] for a, b in PAIRS])).astype(int) % NFFT


def sound(name, size, begin, seconds):
    with sf.SoundFile(io.BufferedReader(far.Far(far.URL + name, size), 1 << 16)) as f:
        f.seek(int(begin * f.samplerate))
        return f.read(int(seconds * f.samplerate), dtype="float32", always_2d=True)[:, [0, 1, 3]]


def arrivals(x):
    """time, sine and agreement of the loud moments"""
    n = len(x)
    y = irfft(rfft(x[:, 1]) * ((rfftfreq(n, 1 / FS) > 1900) & (rfftfreq(n, 1 / FS) < 4600)), n) ** 2
    e = np.convolve(y, np.ones(30) / 30, "same")
    m = n // (FS // 3) * (FS // 3)
    k = e[:m].reshape(-1, FS // 3).argmax(1) + np.arange(m // (FS // 3)) * (FS // 3)
    k = k[(e[k] > 6 * np.median(e[::7])) & (k > NFFT) & (k < n - NFFT)]
    out = []
    w = np.hanning(2 * HALF)
    for c in np.array_split(k, max(1, len(k) // 200)):
        if not len(c):
            continue
        # The wave needs up to 50 ms from the hydrophone at 200 m to that at 275 m, so the pieces of the others are long
        S = []
        for h in range(3):
            if h == 1:
                p = np.zeros((len(c), NFFT))
                a = np.arange(-HALF, HALF)
                p[:, NFFT // 2 - HALF:NFFT // 2 + HALF] = x[c[:, None] + a, 1] * w
            else:
                p = x[c[:, None] + np.arange(-NFFT // 2, NFFT // 2), h] * np.hanning(NFFT)
            q = rfft(p, axis=1)[:, BAND]
            S.append(q / (abs(q) + 1e-12))
        r = 0
        for i, (a, b) in enumerate(PAIRS):
            g = np.zeros((len(c), NFFT), complex)
            g[:, :len(BAND)][:, BAND] = S[b] * np.conj(S[a])
            r = r + abs(ifft(g, axis=1))[:, LAG[i]] * NFFT / BAND.sum()         # envelope of the whitened correlation, at most 1
        j = r.argmax(1)
        out.append(np.column_stack([c / FS, SINES[j // len(CURVE)], r[np.arange(len(c)), j] / len(PAIRS)]))
    return np.concatenate(out) if out else np.zeros((0, 3))


def follow(a, sine, seconds, wide=0.02, least=6, times=3.0):
    """one answer for every 30 s: is there somebody at the angle that was followed so far?"""
    there, s = [], sine
    for t in range(0, seconds, BIN):
        q = a[(a[:, 0] >= t) & (a[:, 0] < t + BIN), 1]
        n = (abs(q - s) <= wide).sum()
        beside = ((abs(q - s) > 2 * wide) & (abs(q - s) <= 5 * wide)).sum() / 3
        ok = n >= least and n >= times * beside
        there.append(int(ok))
        if ok:
            s = 0.5 * s + 0.5 * np.median(q[abs(q - s) <= wide])
    return there


def say(there):
    """real: heard in half or more of the time before, and in at most a sixth from 150 s after the moment on. lost: goes on"""
    k = BEFORE // BIN
    b, a = np.mean(there[k - 6:k - 1]), np.mean(there[k + 5:])
    return "not heard" if b < 0.4 else "ends" if a <= 1 / 6 else "goes on" if a >= 0.5 else "between"


def one(job):
    kind, whale, name, size, pieces, sine = job
    try:
        x = np.concatenate([sound(name, size, t, s) for t, s in pieces])
        v = follow(arrivals(x), sine, BEFORE + AFTER)
        return kind, whale, Path(name).stem, f"{pieces[0][0]:.0f}", f"{sine:.3f}", say(v), "".join(map(str, v))
    except Exception as e:
        return kind, whale, Path(name).stem, f"{pieces[0][0]:.0f}", f"{sine:.3f}", "not read", repr(e)[:60]


def tables(folder, listing):
    size = {q[0].rsplit("/", 1)[1][5:-5]: (q[0], int(q[1])) for q in csv.reader(open(listing), delimiter="\t") if q[0].endswith(".flac")}
    M = {}
    import gzip
    with gzip.open(f"{folder}/minutes-slope2018.csv.gz", "rt") as f:
        for q in csv.DictReader(f):
            M.setdefault(q["whale"], []).append((float(q["time"]), float(q["sine"])))
    W = {q["whale"]: (q["file"], float(q["first"]), float(q["last"])) for q in score.rows(f"{folder}/whales-slope2018.csv")}
    return size, {k: np.array(v) for k, v in M.items()}, W


def known(folder, listing, files):
    """goes on: a window inside a track. ends: the first part inside a track, the rest from a time when no track is near that angle. nobody: an angle without a track"""
    size, M, W = tables(folder, listing)
    rng, jobs = np.random.default_rng(7), []
    for k, (f, a, b) in W.items():
        if f not in files:
            continue
        s0, m = js.start(f), M[k]
        others = [M[j] for j, w in W.items() if w[0] == f]
        clear = lambda t, L, z: all(not len(v := o[(o[:, 0] > t - 60) & (o[:, 0] < t + L + 60)]) or abs(v[:, 1] - z).min() > 0.08 for o in others)
        for _ in range(2):
            if b - a < BEFORE + AFTER + 60:
                break
            t = rng.uniform(a, b - BEFORE - AFTER)
            z = float(np.interp(t + 15, m[:, 0], m[:, 1]))
            jobs.append(("goes on", k, *size[f], [(t - s0, BEFORE + AFTER)], z))
            end = max(w[2] for w in W.values() if w[0] == f)
            z2 = float(np.interp(t + BEFORE, m[:, 0], m[:, 1]))
            for _ in range(200):
                u = rng.uniform(s0 + 60, end)
                if clear(u, AFTER, z2):
                    jobs.append(("ends", k, *size[f], [(t - s0, BEFORE), (u - s0, AFTER)], z))
                    break
            for _ in range(200):
                y = rng.uniform(-0.5, 0.5)
                if clear(t, BEFORE + AFTER, y):
                    jobs.append(("nobody", k, *size[f], [(t - s0, BEFORE + AFTER)], y))
                    break
    return jobs


def sample(folder, listing, most=60):
    size, M, W = tables(folder, listing)
    who = []
    for q in score.new(folder)[0]:
        x, y, z, names = q[2:6]
        i, j = np.triu_indices(len(x), 1)
        ok = (abs(z[i] - z[j]) >= js.APART) & (np.minimum(y[i], y[j]) - np.maximum(x[i], x[j]) >= js.SHARED)
        who += [names[k] for k in sorted(set(i[ok]) | set(j[ok]))]
    who = sorted(who, key=int)
    if len(who) > most:
        who = sorted(np.random.default_rng(2018).choice(who, most, replace=False), key=int)
    jobs = []
    for k in who:
        f, a, b = W[k]
        jobs.append(("sample", k, *size[f], [(b - js.start(f) - BEFORE, BEFORE + AFTER)], float(np.interp(b - BEFORE + 15, M[k][:, 0], M[k][:, 1]))))
    return jobs


def tell(path):
    q = score.rows(path)
    for kind in sorted({r["kind"] for r in q}):
        v = [r["answer"] for r in q if r["kind"] == kind]
        print(f"{kind}: {len(v)} windows, " + ", ".join(f"{a} {v.count(a)}" for a in sorted(set(v))))


if __name__ == "__main__":
    if sys.argv[1] == "tell":
        tell(sys.argv[2])
    else:
        jobs = known(sys.argv[2], sys.argv[3], sys.argv[5:]) if sys.argv[1] == "known" else sample(sys.argv[2], sys.argv[3])
        print(len(jobs), "windows", flush=True)
        with ThreadPoolExecutor(8) as pool, open(sys.argv[4], "w", newline="") as h:
            w = csv.writer(h, lineterminator="\n")
            w.writerow(["kind", "whale", "file", "begin", "sine", "answer", "bins"])
            w.writerows(pool.map(one, jobs))
        tell(sys.argv[4])
