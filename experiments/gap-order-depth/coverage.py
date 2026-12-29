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


def grid(rows, original):
    def average(values):
        day, side, _ = map(np.array, zip(*values))
        assert np.bincount(2 * day + side, minlength=10).min() > 0
        sign, error = map(np.array, zip(*values.values()))
        return check.weights_for(day, side) @ (sign * error)

    early = {k: v[-2:] for k, v in rows.items()}
    failed, regular = [
        {k: early[k] for k, v in rows.items() if v[1] == state}
        for state in (False, True)
    ]
    return [
        len(original),
        len(early),
        len(failed),
        *map(average, (original, early, failed, regular)),
    ]


def collect(marks, pressure, phase):
    bins = check.read_blocks(marks, check.PAIRS, phase)
    rows, original, total = {}, {}, Counter()
    changes = []
    enrollment = np.zeros((3, 10, 2))
    for day, (a, b, offset) in enumerate(check.PAIRS):
        readers = [pressure[a], pressure[b]]
        end = min(
            max(t for t, _ in marks[a]), max(t for t, _ in marks[b]) + offset * 10**7
        )
        count = Counter()
        delta = {1: [], -1: []}
        for block in range((end - phase * check.NS) // (40 * check.NS) + 1):
            count["slots"] += 2
            start = phase + 40 * block
            starts = [100 * start, 100 * start - offset]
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
                ready = check.valid(listener[:2])
                if any(None in part for part in listener[:2]):
                    count["unassessable"] += 1
                    continue
                short = check.copied(caller[:2], listener[:2])
                ca, lb = check.valid(caller[2:]), check.valid(listener[2:])
                if ready:
                    count["both ready"] += 1
                    count[["neither", "B only", "A only", "both"][2 * ca + lb]] += 1
                    if not lb:
                        count["B failed" if listener[2] else "B absent"] += 1
                    count["early veto"] += int(short)
                    count["B loss after screen"] += int(not short and not lb)
                elif short:
                    count["irregular veto"] += 1
                if short and not (ready and ca and lb):
                    continue
                z = [r(t, 3000) for r, t in zip(readers, starts)]
                if None in z:
                    count["lost history" if ready else "irregular lost"] += int(not short)
                    continue
                keep = ready and ca and lb and not check.copied(caller, listener)
                count["late veto"] += int(ready and ca and lb and not keep)
                later = readers[j](starts[j] + 3000, 1000)
                if later is None:
                    count["lost follow-up" if ready else "irregular lost"] += int(not short)
                    continue
                target = z[1 - j][-1]
                projected = 2 * z[j][-1] - z[j][-3]
                sign = np.sign(check.measurements(caller[:2], z[1 - j][::2])[13])
                error = abs(target - projected) - abs(target - later[-1])
                if not short:
                    kind = 2 if ready else int(any(listener[:2]))
                    enrollment[kind, 2 * day + j] += (1, sign * error)
                    if ready:
                        rows[day, j, start] = ca, lb, sign, error
                if keep:
                    count["kept despite early veto"] += int(short)
                    count["kept"] += 1
                    original[day, j, start] = sign, error
                    if sign:
                        # Change in approach across issue, with A frozen at 30 s.
                        d20, d30, d40 = (
                            abs(target - v) for v in (z[j][-3], z[j][-1], later[-1])
                        )
                        # At constant velocity the distance curve can bend
                        # only when B passes the fixed target depth.
                        geometry = -2 * max(0, abs(z[j][-1] - z[j][-3]) - d30)
                        change = (d30 - d40) - (d20 - d30)
                        assert abs(change - geometry - error) < 1e-10
                        delta[sign].append((change, geometry, error))
        assert delta[1] and delta[-1]
        changes.append(np.mean(delta[1], axis=0) - np.mean(delta[-1], axis=0))
        if not phase:
            print(a, dict(count))
        total.update(count)
    return rows, original, total, changes, enrollment


def report_enrollment(label, enrollment):
    for name, cells in zip(
        ("empty", "irregular", "regular", "any"), [*enrollment, enrollment.sum(0)]
    ):
        counts, sums = cells.T
        print(label, name, int(counts.sum()), counts.astype(int))
        if min(counts) == 0:
            continue
        dates = (sums / counts).reshape(5, 2).mean(1)
        groups = np.r_[dates[:3], dates[3:].mean()]
        print("dates, mean, omissions", dates, groups.mean(), (groups.sum() - groups) / 3)


def cells(rows):
    # Separate B failures from regular B, then count by date and direction.
    day, side, _ = map(np.array, zip(*rows))
    _, regular, sign, error = map(np.array, zip(*rows.values()))
    index = 10 * regular + 2 * day + side
    counts = np.bincount(index, minlength=20)
    sums = np.bincount(index, weights=sign * error, minlength=20)
    return counts.reshape(2, 10), sums.reshape(2, 10)


def main(path, folder):
    data, tags = score.read(Path(path)), score.records(folder)
    primary = {
        (d, j, t): (s, y - h)
        for d, j, t, _, h, s, y in score.cases(data, tags, verbose=False)
    }
    marks = check.read_marks(path, check.PAIRS)
    with (check.ROOT / "behaviour-labels/deployments.csv").open() as f:
        wear = {
            r["tag"]: (int(r["on_whale_s"]), int(r["off_whale_s"]))
            for r in csv.DictReader(f)
        }
    with (check.ROOT / "pressure-faults/faults.csv").open() as f:
        faults = list(csv.DictReader(f))
    pressure = {tag: check.pressure(tag, folder, wear, faults) for tag in marks}
    results, strata, timing, samples = [], [], [], []
    losses = Counter()
    for phase in range(40):
        rows, original, total, changes, enrollment = collect(marks, pressure, phase)
        samples.append(enrollment)
        losses.update(total)
        assert enrollment[2, :, 0].sum() == len(rows)
        timing.append(changes)
        if not phase:
            print("total", dict(total))
            assert original.keys() == primary.keys() and len(primary) == 714
            assert total["slots"] == 7018
            for key, v in primary.items():
                np.testing.assert_allclose(original[key], v, atol=1e-10, rtol=0)
            compare(rows, primary)
        results.append(grid(rows, original))
        strata.append(cells(rows))
        print("origin", phase, *results[-1])
    print("enrollment totals", dict(losses))
    report_enrollment("nominal B", samples[0])
    report_enrollment("pooled B", np.sum(samples, axis=0))
    # Compare irregular-but-present B with regular B, with no empty cells.
    n, total = np.moveaxis(np.array(samples)[:, 1:], 3, 0)
    assert n.min() > 0
    pooled = (total.sum(0) / n.sum(0)).reshape(2, 5, 2)
    per_start = (total / n).reshape(40, 2, 5, 2).mean(3)
    for label, by_side, by_start in [
        ("irregular above regular", pooled[0] > pooled[1], per_start[:, 0] > per_start[:, 1]),
        ("regular negative", pooled[1] < 0, per_start[:, 1] < 0),
    ]:
        print(label, "directions", by_side.sum(1), "starts", by_start.sum(0),
              "all five", np.flatnonzero(by_start.all(1)))
    timing, geometry, departure = np.moveaxis(timing, 2, 0)
    print(
        "change by date at zero, mean, positive",
        timing[0],
        timing.mean(0),
        (timing > 0).sum(0),
    )
    print("origins with all five positive", np.flatnonzero((timing > 0).all(1)))
    for label, term in [("geometry", geometry), ("departure", departure)]:
        print(label, "at zero", term[0], "all positive", np.flatnonzero((term > 0).all(1)))
        for phase in np.flatnonzero((timing > 0).all(1)):
            print(label, phase, term[phase])
    out = np.array(results)
    orig, early, failed, regular = out[:, 3:].T
    counts, sums = map(np.array, zip(*strata))
    weights = check.weights_for(*divmod(np.arange(10), 2))
    np.testing.assert_allclose(
        (sums / counts) @ weights, out[:, 5:], rtol=0, atol=1e-12
    )
    for phase, cell in np.argwhere(counts[:, 0] == counts[:, 0].min()):
        day, side = divmod(cell, 2)
        print(
            "smallest B failure cell",
            phase,
            check.PAIRS[day][side],
            counts[phase, 0, cell],
            weights[cell],
        )
    print(
        "pooled by date and side, failed then regular",
        (sums.sum(0) / counts.sum(0)) @ weights,
    )
    print("counts", out[:, :3].sum(0))
    print(
        "mean, min, max, negative",
        out[:, 3:].mean(0),
        out[:, 3:].min(0),
        out[:, 3:].max(0),
        (out[:, 3:] < 0).sum(0),
    )
    print(
        "positive to negative, negative to positive, lower when B failed",
        ((orig > 0) & (early < 0)).sum(),
        ((orig < 0) & (early > 0)).sum(),
        (failed < regular).sum(),
    )


if __name__ == "__main__":
    main(*sys.argv[1:])
