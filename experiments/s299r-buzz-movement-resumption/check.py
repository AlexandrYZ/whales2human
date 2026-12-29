"""Check case membership from individual marks and refit by ridge normal equations."""

from collections import defaultdict
from math import log, log1p
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import score
import numpy as np


def reconstruct(tags):
    rows = []
    for tag, raw in tags.items():
        active = [row.start for row in raw if row.exposure in score.EXPOSURES]
        kept = {
            row for row in raw
            if not (row.clicks == 0 and row.length is not None and 0 <= row.length <= score.EPS)
        }
        if any(start is None or start < 0 for start in active) or any(
            row.start is None or row.start < 0 for row in kept
        ):
            continue
        censor = min((row.start for row in kept if row.length is None or row.length <= 0), default=score.INFINITY)
        stop = min([censor, *active])
        by_start = defaultdict(list)
        for row in kept:
            if row.start < censor:
                by_start[row.start].append(row)
        starts = sorted(by_start)
        previous_end = -score.INFINITY
        clean = []
        for index, start in enumerate(starts):
            marks = by_start[start]
            next_start = starts[index + 1] if index + 1 < len(starts) else score.INFINITY
            end = max(mark.end for mark in marks)
            mark = marks[0]
            if (
                len(marks) == 1 and start >= previous_end - score.EPS and end <= next_start + score.EPS
                and end <= stop and mark.focal and mark.exposure == "BP" and mark.label in {"RC", "BUZZ"}
            ):
                clean.append(mark)
            else:
                clean.append(None)
            previous_end = max(previous_end, end)
        for before, buzz, after in zip(clean, clean[1:], clean[2:]):
            if before is None or buzz is None or after is None or buzz.label != "BUZZ":
                continue
            if any(
                row.label != "RC" or row.clicks is None or row.clicks < 5 or row.clicks / row.length > 5
                for row in (before, after)
            ):
                continue
            lead = buzz.start - before.end
            gap = after.start - buzz.end
            if any(not -score.EPS <= value <= score.MAX_GAP for value in (lead, gap)):
                continue
            activity = (before.odba, before.strokes, buzz.odba, buzz.strokes)
            if any(value is None or value < 0 for value in activity):
                continue
            if buzz.depth is None or buzz.speed is None or buzz.clicks is None or buzz.clicks <= 0:
                continue
            features = (
                float(buzz.depth), float(buzz.speed), log(buzz.length), log(buzz.clicks / buzz.length),
                log1p(buzz.end), log1p(max(lead, 0)), log(before.length), log(before.clicks / before.length),
                log1p(before.odba), log1p(before.strokes / before.length),
                log1p(buzz.odba), log1p(buzz.strokes / buzz.length),
            )
            rows.append(score.Case(tag, buzz.start, max(gap, score.Decimal(0)), features))
    return sorted(rows, key=lambda row: (row.tag, row.start))


def refit(cases):
    records = np.array([row.features for row in cases])
    responses = np.log1p(np.array([float(row.gap) for row in cases]))
    labels = np.array([row.date for row in cases])
    predictions = np.empty((len(cases), 3))
    for date in sorted(set(labels)):
        hold = labels == date
        for index, cols in enumerate((list(range(10)), list(range(11)), [*range(10), 11])):
            covariates = records[:, cols]
            train = covariates[~hold]
            nonconstant = np.ptp(train, axis=0) > 0
            covariates = covariates[:, nonconstant]
            train = train[:, nonconstant]
            standard = (covariates - np.mean(train, axis=0)) / np.std(train, axis=0)
            design = np.c_[np.ones(len(cases)), standard]
            fitting = design[~hold]
            penalty = np.eye(design.shape[1])
            penalty[0, 0] = 0.0
            weights = np.linalg.solve(fitting.T @ fitting + penalty, fitting.T @ responses[~hold])
            predictions[hold, index] = design[hold] @ weights
    return predictions


def check():
    args = score.arguments()
    tags = score.read(args.source)
    rows, flow = score.collect(tags)
    independently = reconstruct(tags)
    if rows != independently:
        raise AssertionError("Independent opportunity reconstruction disagrees")
    counts = {key: sum(date[key] for date in flow.values()) for key in {
        field for date in flow.values() for field in date
    }}
    classified = sum(counts.get(key, 0) for key in (
        "anchor_barrier", "prior_missing_or_barrier", "prior_mode_quality_or_gap", "features_missing",
        "anchors_with_context",
    ))
    if counts.get("buzz_starts", 0) != classified:
        raise AssertionError("Anchor coverage does not reconcile")
    classified = len(rows) + sum(counts.get(key, 0) for key in (
        "followup_missing", "followup_barrier", "followup_other_mode", "followup_late", "followup_quality",
    ))
    if counts.get("anchors_with_context", 0) != classified:
        raise AssertionError("Follow-up coverage does not reconcile")

    main = score.analyze(rows, flow, args.private_cases)
    largest = main["largest"]
    panels = (rows, [row for row in rows if row.gap >= 1], [row for row in rows if row.date != largest])
    error = 0.0
    scaled_error = 0.0
    for panel in panels:
        if len(panel) < 100 or len({row.date for row in panel}) < 6:
            continue
        _, estimates, _, _ = score.forecast(panel)
        independent = refit(panel)
        difference = np.abs(independent - estimates)
        scale = np.maximum(1.0, np.maximum(np.abs(estimates), np.abs(independent)))
        error = max(error, float(np.max(difference)))
        scaled_error = max(scaled_error, float(np.max(difference / scale)))
    if scaled_error > 1e-9:
        raise AssertionError(f"Independent forecast mismatch: {scaled_error:.3g} after scaling")
    print(f"CHECK_PASS n={len(rows)} dates={len({row.date for row in rows})} "
          f"max_prediction_diff={error:.3g} scaled_diff={scaled_error:.3g}")
    print(score.json.dumps(main, indent=2, sort_keys=True))


if __name__ == "__main__":
    check()
