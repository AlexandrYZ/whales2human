"""Recount from the PCM with a separate decoder, period search and explicit windows."""
import hashlib
import sys
from pathlib import Path

import numpy as np
from scipy import signal

root = Path(__file__).resolve().parent
output = (root / 'results.txt').read_text().splitlines()
total = 0
for number, line in enumerate((root / 'inputs.txt').read_text().splitlines(), 1):
    date, _, sha = line.split()
    data = (Path(sys.argv[1]) / (date + '.pcm')).read_bytes()
    assert hashlib.sha256(data).hexdigest() == sha
    shifted = np.zeros((15360000, 4), 'u1')
    shifted[:, 1:] = np.frombuffer(data, 'u1').reshape(-1, 3)
    x = (shifted.view('<i4').ravel() / 2**31).astype('f4')
    channels = []
    for edges, cutoff, distance in [([36, 40], 20, 300), ([2, 20], 8, 40)]:
        filtered = signal.sosfiltfilt(signal.butter(4, edges, 'bandpass', fs=256, output='sos'), x)
        envelope = np.max(np.abs(filtered.reshape(60000, 256)), axis=1).astype('f4')
        marks, _ = signal.find_peaks(envelope, height=float(np.median(envelope))*cutoff,
                                     distance=distance)
        channels.append(marks)

    early = channels[0][channels[0] < 30000] * 10
    row = output[number].split()
    assert row[:4] == [date, *map(str, map(len, channels)), str(len(early))]
    choices = []
    if len(early) >= 18:
        diffs = np.abs(early[:, None] - early)
        for period in range(12300, 12701):
            distances = np.abs(diffs - np.rint(diffs / period) * period)
            ok = distances <= 100
            choices.extend(zip(-ok.sum(1), np.where(ok, distances, 0).sum(1),
                               [period]*len(early), early))
    if not choices or min(choices)[0] > -18:
        assert row[4:] == ['skip']
        continue
    negative, _, step, start = min(choices)
    schedule = [b for b in range(start, 600000, step) if 307000 <= b <= 593000]
    assert list(map(int, row[4:8])) == [-negative, step, start, len(schedule)]
    for channel, marks in enumerate(channels):
        counts = [0, 0, 0]
        digits = ''
        for beat in schedule:
            code = 0
            for index, shift in enumerate([-step/2, 0, step/2]):
                found = any(abs(t*10 - beat - shift) <= 200 for t in marks)
                code = 2*code + int(found)
                counts[index] += found
            digits += str(code)
        assert row[15+channel] == digits, date
        assert row[8+3*channel:11+3*channel] == list(map(str, counts))
    total += len(schedule)
print(number, "dates checked,", total, "beats agreed in both bands")
