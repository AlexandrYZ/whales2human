"""T01. How many tag departures have an annotated warning in time?"""
import argparse
import csv
import hashlib
from collections import Counter, defaultdict
from datetime import datetime
from math import ceil
from pathlib import Path
from statistics import mean

import numpy as np
from scipy.io import loadmat
from scipy.ndimage import median_filter

HERE = Path(__file__).resolve().parent
# Same limits in file seconds as W02. The other files stop at record end.
RELEASE = {"sw061b": 26830, "sw078a": 35600, "sw085a": 34260, "sw090b": 32485,
           "sw106a": 30655, "sw106b": 32175, "sw114b": 23390,
           "sw119a": 33470, "sw119b": 31620}


def inputs(root, extra):
    with (HERE / "dive-events.csv").open(newline="") as stream:
        primary = {row["tag"] for row in csv.DictReader(stream)}
    for line in (HERE / "inputs.sha256").read_text().splitlines():
        digest, name = line.split()
        path = root / name
        if name.startswith("S06/"):
            tag = "sw" + path.name[5:9]
            if not extra and tag not in primary:
                continue
        elif name not in ("S01/sperm-whale-dialogues.csv", "S22/dswp-2014-2016-retagged-maor-2025.csv"):
            continue
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Wrong release: {name}")
        yield path


def read_calls(path, calls):
    source = path.parent.name
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for i, row in enumerate(csv.DictReader(stream), 2):
            start = float(row["TsTo"])
            role = row["Whale"] if source == "S01" else row["Focal"] or "?"
            other = int(role) > 1 if source == "S01" else role == "0.0"
            gaps = [float(row[f"ICI{k}"]) for k in range(1, 5)] if int(row["nClicks"]) >= 5 else []
            span = sum(gaps) if gaps and min(gaps) > 0 else None
            calls[row["REC"][:6]].append((source, i, role, other, start, span, min(gaps, default=0)))


def pressure(path, tag):
    data = loadmat(path, squeeze_me=True, variable_names=["p", "fs"])
    fs = float(data["fs"])
    raw = data["p"]
    if tag in RELEASE:
        raw = raw[:int(fs * (RELEASE[tag] - 30))]
    if raw.ndim != 1 or fs not in (10, 12.5) or not np.isfinite(raw).all():
        raise ValueError(f"Check pressure and sampling rate on {tag}")
    raw[0] = raw[1]
    depth = median_filter(raw, 5, origin=2, mode="nearest")
    depth[:4] = np.nan
    return depth, fs


def departures(depth, fs, counts):
    # Runs include their left edge and exclude their right edge.
    edges = np.flatnonzero(np.diff(depth <= 10, prepend=False, append=False))
    runs = [(a, b) for a, b in edges.reshape(-1, 2) if b - a >= ceil(5 * fs)]
    minute, follow = int(60 * fs), int(300 * fs)
    for i, (_, exit_at) in enumerate(runs):
        if exit_at == len(depth):
            continue
        counts["exits"] += 1
        if exit_at - 2 * minute < 4 or exit_at + follow >= len(depth):
            counts["incomplete"] += 1
            continue
        stop = runs[i + 1][0] if i + 1 < len(runs) else len(depth)
        trip = depth[exit_at:min(stop, exit_at + follow + 1)]
        crossings = np.flatnonzero(trip[:minute + 1] >= 30)
        if not len(crossings):
            counts["no30"] += 1
            continue
        start = crossings[0]
        hold = ceil(10 * fs)
        if start + hold > len(trip) or trip[start:start + hold].min() <= 20:
            counts["brief"] += 1
            continue
        deep = bool(trip.max() >= 100)
        counts["deep" if deep else "short"] += 1
        yield exit_at, deep


def marks(calls, time, depth, fs, details):
    flags = set()
    for source, row, role, other, start, span, shortest in calls:
        if -60 <= start - time < 60:
            flags.add("near")
            flags.add("startPre" if start < time else "startPost")
        if span is None:
            continue
        lag = start + span - time
        fast = span < .5
        if fast and -62 <= lag < 2:
            flags.add("clock")
        if not -120 <= lag < 60:
            continue
        window = "earlier" if lag < -60 else "before" if lag < 0 else "after"
        flags.add(window if fast else "slow_" + window)
        moving = False
        if fast and window == "before":
            flags.add(source)
            if shortest >= .002:
                flags.add("clean")
            if other:
                flags.add("other")
                moving = (depth[round((start-1)*fs)] - depth[round((start-6)*fs)]) / 5 >= .9
                if not moving:
                    flags.add("otherSlowMotion")
        if details:
            print(f"  {source}:{row} role={role} fifth={lag:+.6f}s",
                  "fast" if fast else "slow", "descending" if moving else "")
    if "before" in flags or "earlier" in flags:
        flags.add("twoMinutes")
    if "before" in flags or "slow_before" in flags:
        flags.add("anyFive")
    if ("before" in flags) != ("after" in flags):
        flags.add("preOnly" if "before" in flags else "postOnly")
    return flags


def report(label, rows):
    days = defaultdict(list)
    for day, tag, deep, flags in rows:
        days[day].append(flags)
    print(f"\n{label}: {len(rows)} departures on {len(days)} dates")
    if not rows:
        return
    total = Counter()
    rates = []
    for day, events in sorted(days.items()):
        counts = Counter(k for flags in events for k in flags)
        total.update(counts)
        rates.append(counts["before"] / len(events))
        print(day, len(events), " ".join(f"{k}={counts[k]}" for k in
              ("before", "after", "preOnly", "postOnly", "slow_before", "slow_after", "near")))
    print("Totals:", " ".join(f"{k}={total[k]}" for k in sorted(total)))
    print("Fast before among nearby starts:", sum("before" in f and "near" in f for *_, f in rows),
          "/", total["near"])
    if len(days) > 1:
        omitted = [(sum(rates) - r) / (len(days) - 1) for r in rates]
        print(f"Equal date {mean(rates):.4f}, omit one {min(omitted):.4f} to {max(omitted):.4f}")


def main(root, extra, details):
    calls, files = defaultdict(list), {}
    for path in inputs(root, extra):
        if path.suffix == ".csv":
            read_calls(path, calls)
        else:
            files["sw" + path.name[5:9]] = path
    samples, exclusions = defaultdict(list), defaultdict(Counter)
    first = {}
    for tag, path in sorted(files.items()):
        day = datetime.strptime(path.name[2:4] + tag[2:5], "%y%j").date()
        if tag in ("sw114a", "sw103a"):
            group = tag
        elif day.isoformat() >= "2015-04-01":
            group = "spent"
        else:
            group = "primary"
            first[day] = min(first.get(day, tag), tag)
        depth, fs = pressure(path, tag)
        counts = Counter()
        for sample, deep in departures(depth, fs, counts):
            for clock in (["S01", "S22"] if tag == "sw133a" else [None]):
                label = f"{tag} {clock}" if clock else group
                local = [c for c in calls[tag] if not clock or c[0] == clock]
                if details:
                    print(label, tag, sample, "deep" if deep else "short")
                flags = marks(local, sample / fs, depth, fs, details)
                samples[label].append((day, tag, deep, flags))
        exclusions[tag if tag == "sw133a" else group].update(counts)
        print(tag, dict(counts))
    for label, counts in exclusions.items():
        print(label, dict(counts))
    for label, rows in samples.items():
        deep = [r for r in rows if r[2]]
        report(label, deep)
        if label == "primary":
            report("first tag per date", [r for r in deep if r[1] == first[r[0]]])
            report("without 100 m requirement", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--extra", action="store_true", help="include all 23 tag files")
    parser.add_argument("--details", action="store_true", help="list exit samples and source rows")
    args = parser.parse_args()
    main(args.root, args.extra, args.details)
