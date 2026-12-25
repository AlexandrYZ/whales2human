"""Independently recount labelled cue and grid locators from source recordings."""

import os

for variable in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ[variable] = "1"

import argparse
import csv
import hashlib
import json
from collections import Counter
from fractions import Fraction
from math import ceil, floor
from pathlib import Path
from statistics import median

import numpy as np
from scipy.io import loadmat
from scipy.linalg import qr, solve_triangular
from scipy.signal import butter, sosfilt

VIEWS = {
    "106a": ("sw14_106aprh10.mat", 9925, 30598),
    "114b": ("sw14_114bprh10.mat", 0, 23339),
    "119b": ("sw14_119bprh10.mat", 0, 31572),
    "061b": ("sw15_061bprh10.mat", 0, 26738),
    "078a": ("sw15_078aprh10.mat", 0, 35538),
    "085a": ("sw15_085aprh10.mat", 0, 34153),
    "090b": ("sw15_090bprh10.mat", 0, 32423),
}
TABLE = "S19A/dswp-2014-2016-retagged-maor-2025.csv"


def digest(path, expected):
    with path.open("rb") as stream:
        assert hashlib.file_digest(stream, "sha256").hexdigest() == expected
    return path


def measure(values, period, hz):
    n = len(values)
    t = np.arange(n) / hz
    frequencies = sorted({1 / period} | {step / (100 * period) for step in range(70, 131, 5)
                                         if .1 <= step / (100 * period) <= .35})

    def fit(times, frequency):
        terms = [np.ones(len(times)), times]
        if frequency:
            terms.extend((np.cos(2 * np.pi * frequency * times),
                          np.sin(2 * np.pi * frequency * times)))
        return np.array(terms).T

    def evaluate(frequency, selected, predict):
        q, r = qr(fit(t[selected], frequency), mode="economic")
        coefficients = solve_triangular(r, q.T @ values[selected])
        differences = fit(t[predict], frequency) @ coefficients - values[predict]
        errors = np.sum(differences.reshape(-1, 2, 3) ** 2, axis=(0, 2))
        return coefficients, errors, differences

    def select(indices):
        baseline = evaluate(None, indices, indices)[1]
        if np.any(baseline == 0):
            return None
        return min(frequencies, key=lambda freq: (sum(evaluate(freq, indices, indices)[1] / baseline),
                                                   freq))

    def amplitudes(coefficients):
        return np.sqrt(np.sum(coefficients[-2:].reshape(2, 2, 3) ** 2, axis=(0, 2)))

    indices = np.arange(n)
    fixed = amplitudes(evaluate(1 / period, indices, indices)[0])
    best = select(indices)
    free = amplitudes(evaluate(best, indices, indices)[0]) if best else np.full(2, np.nan)
    residuals = evaluate(None, indices, indices)[2]
    k = np.arange(8 * n // 2 + 1)
    f = hz * k / (8 * n)
    wave = np.exp(-2j * np.pi * f[(f >= .10) & (f <= .35), None] * t[None, :])
    coefficients = wave @ (residuals * np.hanning(n)[:, None])
    power = np.sqrt(np.sum(np.abs(coefficients.reshape(-1, 2, 3)) ** 2, axis=(0, 2)))
    errors = np.zeros((3, 2))
    for j in range(4):
        test = np.arange(j * n // 4, (j + 1) * n // 4)
        train = np.setdiff1d(indices, test)
        f = select(train)
        errors[0] += evaluate(None, train, test)[1]
        errors[1] += evaluate(1 / period, train, test)[1]
        errors[2] += evaluate(f, train, test)[1] if f else np.full(2, np.nan)
    r2 = np.full((2, 2), np.nan)
    np.divide(errors[1:], errors[0], out=r2, where=errors[0] > 0)
    return np.array([fixed, free, power]), 1 - r2


def label(data, sensor, bounds, shift=0, crossings=None):
    rate = float(sensor["fs"].item())
    hz = Fraction(str(rate))
    p = sensor["p"].ravel()
    at = Fraction(data["t"])
    start = Fraction(data["start"])
    k = floor(at * hz)
    if crossings is None:
        filtered = sosfilt(butter(2, [.1, .35], btype="bandpass", fs=rate, output="sos"),
                           np.nan_to_num(sensor["pitch"].ravel(), nan=0., posinf=0., neginf=0.))
        crossings = np.where((filtered[1:] >= 0) & (filtered[:-1] < 0))[0] + 1
    preceding = crossings[(crossings > floor((at - 30) * hz)) & (crossings <= k)]
    period = median([Fraction(int(count), 1) / hz for count in np.diff(preceding)])
    phase = (at - int(preceding[-1]) / hz) / period
    prediction = int(preceding[-1]) / hz + (floor(phase) + 1) * period
    late = not np.any((crossings > k) & (crossings <= floor((prediction + period / 2) * hz)))
    assert k == data["k"] and period == Fraction(data["period"]) and phase == Fraction(data["phase"])
    assert late == data["late"]

    length = round(period * 2 * hz)
    middle = ceil(start * hz) + shift - length
    blocks = []
    for i in (middle - length, middle, k + 1 + shift):
        end = i + length
        if (i < bounds[0] * hz or end > min(len(p), bounds[1] * hz)
                or not np.all(np.isfinite(p[i:end]) & (p[i:end] >= 10))):
            blocks.append(None)
            continue
        indices = slice(i, end)
        vectors = [sensor[name] if sensor[name].shape[1] == 3 else sensor[name].T
                   for name in ("A", "M")]
        sample = np.hstack([axis[indices] for axis in vectors])
        blocks.append(measure(sample, float(period), rate)
                      if np.isfinite(sample).all() else None)
    old, recent, post = blocks
    early_available = old is not None and recent is not None
    early = early_available and bool(np.all(recent[0][2] < old[0][2] / 2))
    kind = "prior coverage"
    if early_available:
        baseline = old[0][[0, 2]]
        newest = recent[0][[0, 2]]
        stable = np.all((baseline > 0) & (newest <= baseline * 2) & (newest >= baseline / 2))
        kind = "prior unstable"
        if stable:
            kind = "post coverage"
            if post is not None:
                baseline = (old[0] + recent[0]) / 2
                relative = np.full((3, 2), np.nan)
                np.divide(post[0], baseline, out=relative, where=baseline > 0)
                fixed, free, power = relative
                kind = "no fixed loss"
                if max(fixed) < .5:
                    kind = "ambiguous fixed loss"
                    if np.all(free < .5) and max(power) < .5:
                        kind = "sustained attenuation"
                    fixed_r2, free_r2 = post[1]
                    if (np.all(free >= .5) and min(power) >= .5
                            and np.all(free_r2 >= .20) and np.all(free_r2 - fixed_r2 >= .05)):
                        kind = "period-compatible motion"
    return ("overdue" if phase >= 1 else kind), early_available, early, crossings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    parser.add_argument("cases", type=Path)
    parser.add_argument("--retag", type=Path)
    parser.add_argument("--manifest", type=Path, default=Path(__file__).resolve().parents[1] /
                        "stroke-pause.sha256")
    args = parser.parse_args()
    hashes = {name: sha for sha, name in map(str.split, args.manifest.read_text().splitlines())}
    path = digest(args.retag or args.data / TABLE, hashes[TABLE])
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = dict(enumerate(csv.DictReader(file), 2))
    records = json.loads(args.cases.read_text(encoding="utf-8"))
    totals = Counter()
    late_labels = Counter()
    control_labels = Counter()
    for tag, (name, on, off) in VIEWS.items():
        filename = args.data / "S06" / name
        if not filename.is_file():
            filename = args.data / name
        source = loadmat(digest(filename, hashes[f"S06/{name}"]),
                         variable_names=("A", "M", "p", "pitch", "fs"))
        crossings = None
        logged = [item for item in records if item["tag"] == tag]
        used = set()
        for item in logged:
            cue, control = item["cue"], item.get("control")
            row = rows[cue["line"]]
            assert row["Tag"] == f"sw{tag}" and row["Focal"] == "0.0"
            start = Fraction(row["TsTo"])
            end = start + sum(Fraction(row[f"ICI{j}"]) for j in range(1, int(row["nClicks"])))
            assert (start, end) == (Fraction(cue["start"]), Fraction(cue["t"]))
            tag_items = [(cue, item["result"], 0)]
            if control is not None:
                seconds = Fraction(control["t"])
                assert seconds % 10 == 0 and seconds not in used
                used.add(seconds)
                assert control["dive"] == cue["dive"] and 30 <= end - seconds <= 600
                assert Fraction(control["start"]) == seconds - (end - start)
                tag_items.append((control, item["comparison"], 0))
                for name, sign in (("minus second", -1), ("plus second", 1)):
                    shift = sign * round(float(source["fs"].item()))
                    tag_items.extend(zip((cue, control), item["shifts"][name], (shift, shift)))
            for name, sign in (("minus second", -1), ("plus second", 1)):
                if name in item.get("cue_shifts", {}):
                    tag_items.append((cue, item["cue_shifts"][name],
                                      sign * round(float(source["fs"].item()))))
            for index, (data, printed, shift) in enumerate(tag_items):
                result, available, earlier, crossings = label(data, source, (on, off), shift,
                                                               crossings=crossings)
                assert (result, available, earlier) == (printed["kind"], printed["early_available"],
                                                       printed["early"]), (tag, data["t"], shift, result)
                totals["measurements"] += 1
                if index == 0 and data["late"]:
                    late_labels[result] += 1
                    totals["earlier-covered late cues"] += available
                    totals["earlier weakening at late cues"] += earlier
                if control is not None and index == 1 and data["late"]:
                    control_labels[result] += 1
            totals["cues"] += 1
            totals["matched pairs"] += control is not None
    print("Independent raw-locator recount", dict(totals))
    print("Late cues:", dict(sorted(late_labels.items())))
    print("Late matched controls:", dict(sorted(control_labels.items())))


if __name__ == "__main__":
    main()
