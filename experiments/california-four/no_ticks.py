"""Mend 4 of the finder: some recorders tick. A faint tick (6 to 8 dB over the noise) comes 50 times a second, for hours, and version 4, which hears every sound from 6 dB on, takes the row of ticks for echoes at 120, 140, 160 ... ms.

quiet(z) finds such a clock among the faint sounds of each minute and says which sounds stand on it. Those leave the list of sounds, for the finder and for the remover. Loud sounds (FAINT dB or more) always stay, and so does every sound in a minute without a clock.
Import it after mended4: it takes the place of finder4.sounds. Nothing else of version 4 or of the mended version changes.
"""
import numpy as np
import finder4 as f
import leaving as l

FAINT, BLOCK, LOW, HIGH = 14., 60., 5., 130.        # dB; s; clock, times a second
STRONG, SURE, WIDE = .25, 40., 1.5                  # how well the faint sounds stand on the clock (0 to 1); that squared times their number; ms from the tick that count as the tick
SOUNDS = f.sounds


def clock(t):
    """The clock on which these times stand best: times a second, how well, phase."""
    n = 1 << 19; h = np.bincount(((t - t.min()) * 1000).astype(int), minlength=1000)[:n]; F = np.fft.rfft(h, n) / len(t); v = np.fft.rfftfreq(n, .001); a = np.abs(F); k = (v >= LOW) & (v <= HIGH); i = np.flatnonzero(k)[a[k].argmax()]
    for d in (4, 3, 2):                             # a clock of 50 a second also fits 100
        j = int(round(i / d)); s = slice(max(j - 3, 1), j + 4)
        if v[j] >= LOW and a[s].max() >= .6 * a[i]: i = s.start + int(a[s].argmax()); break
    c = np.exp(2j * np.pi * v[i] * t).mean(); return float(v[i]), float(abs(c)), float(np.angle(c))


def ticks(t, s):
    """Which sounds are ticks, and the clocks: (minute, times a second, how well, sounds)."""
    out, C = np.zeros(len(t), bool), []; end = t.max() if len(t) else 0
    for a in np.arange(0, end, BLOCK):
        i = np.flatnonzero((t >= a) & (t < a + BLOCK) & (s < FAINT))
        if len(i) < 100: continue
        v, r, p = clock(t[i])
        if r < STRONG or r * r * len(i) < SURE: continue
        off = np.abs(np.angle(np.exp(1j * (2 * np.pi * v * t[i] - p)))) / (2 * np.pi * v) * 1e3; out[i[off <= WIDE]] = True; C.append((a / 60, round(v, 2), round(r, 2), len(i)))
    return out, C


def sounds(z, least=f.BASE):
    q = SOUNDS(z, least); base = SOUNDS(z) if least != f.BASE else q; b, C = ticks(base["t"], base["s"])
    if not C: return q
    k = ~b if least == f.BASE else ~np.isin(q["t"], base["t"][b]); return dict(L=q["L"], t=q["t"][k], s=q["s"][k])


f.sounds = sounds
