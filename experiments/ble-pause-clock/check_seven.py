"""Separate read of case 7. Run after the input checks in audit.py."""

import math
import sys
from pathlib import Path

import numpy as np
import pyarrow.parquet as pq
import soundfile as sf


def compare(samples, anchors, centre):
    # Sum unnormalized cross-products across channels before normalizing.
    def cut(t):
        values = samples[t - 24 : t + 24]
        return values[1:] - values[:-1]

    best = 0
    for template in anchors:
        ref = cut(template)
        for t in range(centre - 16, centre + 17):
            signal = cut(t)
            den = math.sqrt((signal**2).sum() * (ref**2).sum())
            if den:
                best = max(best, abs((signal * ref).sum()) / den)
    return best


def check(folder, device, file, start, aid, bid, a, b):
    release = "BLE2018-384" if device == 384 else "BLE2019-705"
    rows = pq.read_table(folder / (release + ".parquet"), filters=[("recording", "=", file)]).to_pylist()

    def marks(track):
        return sorted(
            round(r["second"] * 16000)
            for r in rows
            if r["whale"] == track
            and not r["echo"]
            and math.isfinite(r["loud"])
            and math.isfinite(r["bearing"])
            and start <= round(r["second"] * 16000) < start + 960000
        )

    callers, listeners = marks(aid), marks(bid)
    assert a in callers
    sides = max(x for x in listeners if x < b), min(x for x in listeners if x > b)
    if device == 705:
        i = listeners.index(sides[0])
        history = listeners[i - 3 : i + 1]
        assert sides[1] == listeners[i + 1] and b < a
        p = sorted(np.diff(history))[1]
        deadline = history[-1] + p * 1.5
        print("history", history, "deadline", deadline, "next", sides[1])
        assert 0.75 * p <= a - history[-1] and a < deadline < sides[1]
        assert history[-1] < b - 32 < b + 32 < a - 32
    else:
        assert b in listeners and a + 32 < b - 32

    samples, hz = sf.read(folder / f"AMAR{device}.{file}.flac")
    assert hz == 16000
    actual = compare(samples, sides, b)
    rivals = []
    for mark in callers:
        fake = mark - a + b
        if fake - 40 < start or fake + 40 > start + 960000:
            continue
        if all(abs(fake - x) > 1600 for x in (*sides, b)):
            rivals.append(compare(samples, sides, fake))
    print(device, sides, round(float(actual), 6), len(rivals), round(float(max(rivals)), 6))
    assert len(rivals) >= 19 and actual > max(rivals)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    check(root, 384, "20191031T094618Z", 120 * 16000, 0, 1, 2250069, 2250878)
    check(root, 705, "20191031T093958Z", 449 * 16000, 5, 4, 7512418, 7512314)
