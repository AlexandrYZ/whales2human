#!/usr/bin/env python3
"""Which recordings hold a sound that repeats exactly, every .4 to 60 s? Needs numpy, scipy and soundfile.

  python3 -I beat.py FILE...            FLAC or WAV; the first 300 s of the first channel are used; prints CSV
  python3 -I beat.py --planted FILE...  ticks planted every 1, 5, 10 and 17.3 s: how many are found?
"""
import sys, os, re
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
FS = 100                                             # steps a second
BAND = {'high': (2000, 20000), 'low': (50, 500)}     # Hz
MARK = {'high': 6.45, 'low': 12.11}                  # 99% point over 480 copies with the time stretched by about 3% at random


def curve(x, sr, band):
    """loudness in dB, one value every 10 ms"""
    lo, hi = BAND[band]; y = sosfilt(butter(4, [lo, min(hi, .45 * sr)], 'bandpass', fs=sr, output='sos'), x)
    e = np.add.reduceat(y * y, np.round(np.arange(int(len(y) / sr * FS)) * sr / FS).astype(int)); return 10 * np.log10(e[:-1] + 1e-20)


def loud(c):
    """the loudest 2% of steps over the local level (median of 2 s)"""
    n = len(c) // 200; m = np.interp(np.arange(len(c)), np.arange(n) * 200 + 100, np.median(c[:n * 200].reshape(-1, 200), 1)); o = np.maximum(c - m, 0) + 1e-6 * np.arange(len(c)) / len(c)
    return np.flatnonzero(o > np.quantile(o, .98)), len(c)


def beat(t, n):
    """best score, its period in s, cycles with a sound, cycles. Folds the recording at every period; a cycle counts
    if a loud step lies within one step of the phase. Score: -log10 of a bound on the binomial chance, less log10 of the phases."""
    p = 1 - (1 - len(t) / n) ** 3; best = (0., 0., 0, 0); L = .4 * FS
    while L <= 60 * FS and int(n / L) >= 5:
        c = int(n / L); k = (t / L).astype(int); u = k < c; f = (t[u] - k[u] * L).astype(int); B = int(L) + 1; w = B + 2
        s = np.unique((k[u][:, None] * w + f[:, None] + np.arange(3)).ravel()) % w; m = int(np.bincount(s).max()); q = m / c
        if q > p:
            v = c * (q * np.log(q / p) + ((1 - q) * np.log((1 - q) / (1 - p)) if q < 1 else 0)) / np.log(10) - np.log10(B)
            if v > best[0]: best = (float(v), L / FS, m, c)
        L *= 1 + 1 / n
    return best


def main(a):
    plant = a[:1] == ['--planted']; r = np.random.default_rng(1)
    print('file,planted_s,planted_db,band,score,period_s,cycles_with_sound,cycles,above_mark')
    for f in a[plant:]:
        sr = sf.info(f).samplerate; x = sf.read(f, frames=300 * sr, always_2d=True)[0][:, 0]
        for b in ('high',) if plant else BAND:
            c = curve(x, sr, b)
            for L, d in [(L, d) for L in (1, 5, 10, 17.3) for d in (10, 20)] if plant else [('', '')]:
                e = c
                if plant: g = 10 ** (c / 10); k = (np.arange(r.uniform(0, L), len(c) / FS, L) * FS).astype(int); g[k[k < len(g)]] += np.median(g) * 10 ** (d / 10); e = 10 * np.log10(g)
                s = beat(*loud(e)); print(f"{os.path.basename(f)},{L},{d},{b},{s[0]:.1f},{s[1]:.3f},{s[2]},{s[3]},{int(s[0] > MARK[b])}", flush=True)


if __name__ == '__main__': main(sys.argv[1:])
