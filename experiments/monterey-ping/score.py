"""T-3374. Count low-band hits on a schedule learned in the high band."""
import hashlib
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.signal import butter, find_peaks, sosfiltfilt

HERE = Path(__file__).resolve().parent


def pick(samples, band, threshold, spacing):
    sos = butter(4, band, 'bandpass', fs=256000, output='sos')
    env = np.abs(sosfiltfilt(sos, samples)).astype('f4').reshape(-1, 256).max(axis=1)
    floor = np.median(env)
    if floor <= 0:
        raise ValueError("empty band")
    return find_peaks(env, height=threshold * float(floor), distance=spacing)[0], env


def clock(high):
    # Tenths of milliseconds. Maximizing the tuple implements the tie breaks.
    times = high[high < 30000] * 10
    if len(times) < 18:
        return len(times), None, None
    periods = np.arange(12300, 12701)[:, None]
    best = None
    for start in times:
        phase = (times - start) % periods
        error = np.minimum(phase, periods - phase)
        hits = error <= 100
        counts = hits.sum(axis=1)
        costs = (hits * error).sum(axis=1)
        i = np.lexsort((costs, -counts))[0]
        candidate = (counts[i], -costs[i], -periods[i, 0], -start)
        if best is None or candidate > best:
            best = candidate
    return best[0], -best[2], -best[3]


def windows(peaks, centers):
    # Centers in twentieths of ms to keep both half-cycle controls exact.
    marks = peaks * 20
    left = np.searchsorted(marks, centers - 400)
    right = np.searchsorted(marks, centers + 400, side='right')
    return (right > left).astype(int)


def contrast(hits):
    return (hits[:, 1] - (hits[:, 0] + hits[:, 2]) / 2).mean()


def codes(hits):
    return ''.join(map(str, hits @ [4, 2, 1]))


def score(day, raw):
    words = np.frombuffer(raw, 'u1').reshape(-1, 3).astype('i4')
    pcm = words @ [1, 256, 65536]
    samples = (((pcm ^ 8388608) - 8388608) / 8388608).astype('f4')
    high, _ = pick(samples, (36000, 40000), 20, 300)
    low, env = pick(samples, (2000, 20000), 8, 40)
    n, p, a = clock(high)
    print(day, len(high), len(low), (high < 30000).sum(), end=' ')
    if n < 18:
        print("skip")
        return
    beats = np.arange(a, 593001, p)
    centers = 2 * beats[beats >= 307000, None] + [-p, 0, p]
    h, l = windows(high, centers), windows(low, centers)
    db = np.array([[20 * np.log10(float(env[(c-400+19)//20:(c+400)//20+1].max()))
                    for c in row] for row in centers])
    gain = np.median(db[:, 1] - db[:, [0, 2]].mean(axis=1))
    print(n, p, a, len(l), *h.sum(axis=0), *l.sum(axis=0), f"{gain:.3f}", codes(h), codes(l))
    return contrast(h), contrast(l), gain, len(l), h.sum(axis=0), l.sum(axis=0)


def report(name, dates):
    groups = defaultdict(list)
    for day, row in dates.items():
        if row is not None:
            groups[day[:6]].append(row)
    print(name, "files", len(dates), "supported", sum(map(len, groups.values())), "months", len(groups))
    if len(groups) < 2:
        return 'unsupported'
    rows = [r for month in sorted(groups) for r in groups[month]]
    print("beats", sum(r[3] for r in rows), "high", *sum(r[4] for r in rows), "low", *sum(r[5] for r in rows))
    months = np.array([np.mean([r[:3] for r in groups[m]], axis=0) for m in sorted(groups)])
    control, effect, gain = months.mean(axis=0)
    x = months[:, 1]
    draws = np.random.default_rng(1568).choice(x, (20000, len(x))).mean(axis=1)
    lo, hi = np.quantile(draws, [.025, .975])
    omit = (x.sum() - x) / (len(x) - 1)
    print(f"high {control:.6f} low {effect:.6f} interval {lo:.6f} {hi:.6f} "
          f"omit {omit.min():.6f} {omit.max():.6f} dB {gain:.3f}")
    if len(groups) < 5 or control < .50:
        return 'unsupported'
    if hi < .05:
        return 'fail'
    return 'pass' if effect >= .05 and lo > 0 else 'unclear'


def main(folder):
    pins = [line.split() for line in (HERE / 'inputs.txt').read_text().splitlines()]
    expected = [line[:8] for line in (HERE / 'dates.txt').read_text().splitlines() if line.endswith('.wav')]
    if [day for day, _, _ in pins] != expected or len({r[2] for r in pins}) != len(expected):
        raise ValueError("incomplete manifest or repeated sound")
    panels = {'A': {}, 'B': {}}
    print("date high low early_high hits period anchor beats H- H0 H+ L- L0 L+ dB high_codes low_codes")
    for day, _, digest in pins:
        raw = (folder / (day + '.pcm')).read_bytes()
        if len(raw) != 46080000 or hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError(day)
        panels['B' if day.startswith('2023') else 'A'][day] = score(day, raw)
    states = [report(name, dates) for name, dates in panels.items()]
    verdict = ('undecided' if 'unsupported' in states else 'retire' if 'fail' in states
               else 'retain' if states == ['pass', 'pass'] else 'undecided')
    print(*states, verdict)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
