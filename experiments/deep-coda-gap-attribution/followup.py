"""Post hoc checks on the fixed eligible window set from #4662.

Run from repository root: python -I -B experiments/deep-coda-gap-attribution/followup.py RETAG_CSV S06_DIR
"""

from collections import defaultdict
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score


def collect(codas, records):
    _, windows = score.screens(codas, records, 0)
    a_records = {date: records[a] for date, a, *_ in score.cfg.PAIRS}
    by_date = defaultdict(list)
    for (date, row), (caller, t_c, other, t_r) in windows.items():
        # Both directions use the common A clock on this deployment date.
        a_time = t_c if caller is a_records[date] else t_r
        by_date[date].append((a_time, row, caller, t_c, other, t_r))
    return by_date


def endpoints(row, span):
    _, _, c, t_c, r, t_r = row
    c_now, r_now = c.sample(t_c), r.sample(t_r)
    c_observed, r_observed = c.sample(t_c + 60), r.sample(t_r + 60)
    c_prior = max(0.0, c_now + (c_now - c.sample(t_c - span)) * 60 / span)
    r_prior = max(0.0, r_now + (r_now - r.sample(t_r - span)) * 60 / span)
    gap = abs(c_now - r_now)
    return (
        gap - abs(c_observed - r_observed),
        gap - abs(c_prior - r_prior),
        gap - abs(c_prior - r_now),
        gap - abs(c_now - r_prior),
        gap - abs(c_observed - r_prior),
    )


def tally(rows, span):
    all_counts = [0] * 5
    among_closers = [0] * 5
    for row in rows:
        values = endpoints(row, span)
        for j, value in enumerate(values):
            all_counts[j] += value >= 10
            among_closers[j] += values[0] >= 10 and value >= 10
    print(f"  windows={len(rows)} all={all_counts} among_observed_closers={among_closers}")


def spaced(rows):
    kept = []
    for row in sorted(rows, key=lambda row: row[:2]):
        if not kept or row[0] - kept[-1][0] >= 60:
            kept.append(row)
    return kept


def main(csv_path, s06_folder):
    score.require_pin(csv_path, score.cfg.S19A)
    codas, _ = score.read_codas(csv_path)
    records = score.read_records(s06_folder)
    by_date = collect(codas, records)
    rows = [row for day in by_date.values() for row in day]
    print("Columns: observed, both continue, caller continues / other holds,"
          " caller holds / other continues, caller observed / other continues")
    for span in (60, 15, 30, 45, 75, 90):
        print(f"Prehistory {span}s, extrapolated to 60s")
        tally(rows, span)
    print("Greedy 60s spacing on the shared A clock, by date")
    retained = []
    for date, day in sorted(by_date.items()):
        kept = spaced(day)
        retained.extend(kept)
        print(date)
        tally(kept, 60)
    print("All dates, spaced")
    tally(retained, 60)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: followup.py RETAG_CSV S06_DIR")
    main(Path(sys.argv[1]), Path(sys.argv[2]))
