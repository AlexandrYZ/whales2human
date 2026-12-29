"""Recount T-4599 enrollment before and after the last history bin."""

import csv
import sys
from collections import Counter
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check
import score


def summary(label, values):
    day, side, t = map(np.array, zip(*values))
    sign, error = map(np.array, zip(*values.values()))
    cell = 2 * day + side
    counts = np.bincount(cell, minlength=10)
    print(label, len(values), counts)
    if min(counts) < 2:
        print("insufficient for block deletion")
        return
    w = check.weights_for(day, side)
    signed = sign * error

    def means(v):
        return np.bincount(cell, weights=v) / counts

    daily = means(signed).reshape(5, 2).mean(1)
    groups = np.r_[daily[:3], daily[3:].mean()]
    print(
        "dates, mean, leave one out", daily, groups.mean(), (groups.sum() - groups) / 3
    )
    bias = w @ (means(sign) * means(error))[cell]
    covariance = w @ ((sign - means(sign)[cell]) * (error - means(error)[cell]))
    np.testing.assert_allclose(bias + covariance, groups.mean(), atol=1e-12)
    medians = np.array([np.median(signed[cell == k]) for k in range(10)])
    deleted = []
    for d, start in sorted(set(zip(day, t))):
        keep = (day != d) | (t != start)
        scale = counts / np.bincount(cell[keep], minlength=10)
        deleted.append((w[keep] * scale[cell[keep]]) @ signed[keep])
    print(
        "bias, covariance, median, delete min/max",
        bias,
        covariance,
        w @ medians[cell],
        min(deleted),
        max(deleted),
    )


def compare(rows, original):
    """Align the same continuation residual with the cue in each subset."""
    for key in original.keys() & rows.keys():
        np.testing.assert_allclose(original[key], rows[key][-2:], rtol=0, atol=1e-10)
    print("original outside early sample", len(original.keys() - rows.keys()))
    summary("original", original)
    summary("early", {k: x[-2:] for k, x in rows.items()})
    summary(
        "outside original", {k: v[-2:] for k, v in rows.items() if k not in original}
    )
    for i, tag in enumerate("AB"):
        for state in (True, False):
            summary(
                tag + (" regular" if state else " failed"),
                {k: x[-2:] for k, x in rows.items() if x[i] == state},
            )


def main(path, folder):
    data, tags = score.read(Path(path)), score.records(folder)
    primary = {
        (d, j, t): (s, y - h)
        for d, j, t, _, h, s, y in score.cases(data, tags, verbose=False)
    }
    rows = {}
    marks = check.read_marks(path, check.PAIRS)
    bins = check.read_blocks(marks, check.PAIRS, 0)
    with (check.ROOT / "behaviour-labels/deployments.csv").open() as f:
        wear = {
            r["tag"]: (int(r["on_whale_s"]), int(r["off_whale_s"]))
            for r in csv.DictReader(f)
        }
    with (check.ROOT / "pressure-faults/faults.csv").open() as f:
        faults = list(csv.DictReader(f))
    final, total = set(), Counter()
    for day, (a, b, offset) in enumerate(check.PAIRS):
        readers = [check.pressure(tag, folder, wear, faults) for tag in (a, b)]
        end = min(
            max(t for t, _ in marks[a]), max(t for t, _ in marks[b]) + offset * 10**7
        )
        count = Counter()
        for block in range(end // (40 * check.NS) + 1):
            count["slots"] += 2
            starts = [4000 * block, 4000 * block - offset]
            if any(r(t, 2000) is None for r, t in zip(readers, starts)):
                continue
            count["pressure"] += 2
            pair = [bins[tag, block] for tag in (a, b)]
            for j in (0, 1):
                caller, listener = pair[1 - j], pair[j]
                if not check.valid(caller[1:2]):
                    continue
                count["cue"] += 1
                if not check.valid(caller[:1]):
                    continue
                count["A ready"] += 1
                if not any(listener[:2]):
                    count["empty B"] += 1
                if not check.valid(listener[:2]):
                    continue
                count["both ready"] += 1
                ca, lb = check.valid(caller[2:]), check.valid(listener[2:])
                count[["neither", "B only", "A only", "both"][2 * ca + lb]] += 1
                if not lb:
                    count["B failed" if listener[2] else "B absent"] += 1
                short = check.copied(caller[:2], listener[:2])
                count["early veto"] += int(short)
                count["B loss after screen"] += int(not short and not lb)
                if not short:
                    z = [r(t, 3000) for r, t in zip(readers, starts)]
                    later = readers[j](starts[j] + 3000, 1000)
                    if None in z:
                        count["lost history"] += 1
                    elif later is None:
                        count["lost follow-up"] += 1
                    else:
                        target = z[1 - j][-1]
                        projected = 2 * z[j][-1] - z[j][-3]
                        s = np.sign(check.measurements(caller[:2], z[1 - j][::2])[13])
                        rows[day, j, block * 40] = (
                            ca,
                            lb,
                            s,
                            abs(target - projected) - abs(target - later[-1]),
                        )
                if not (ca and lb):
                    continue
                if any(r(t, 3000) is None for r, t in zip(readers, starts)):
                    count["late pressure failure"] += 1
                elif check.copied(caller, listener):
                    count["late veto"] += 1
                else:
                    count["kept despite early veto"] += int(short)
                    count["kept"] += 1
                    final.add((day, j, block * 40))
        print(a, dict(count))
        total.update(count)
    print("total", dict(total))
    assert final == primary.keys() and len(final) == 714
    assert total["slots"] == 7018
    compare(rows, primary)


if __name__ == "__main__":
    main(*sys.argv[1:])
