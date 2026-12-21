"""Can any ten-minute grid reconcile click times with published activity counts?"""
import argparse
from collections import Counter, defaultdict
from decimal import Decimal
from hashlib import file_digest, sha256
from pathlib import Path

CLICKS = "266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2"
ROWS = "9ae9a6c1c52178d37287df69b993cb51d508b63b5efb7d03f3e4c178ba88f7a4"
UNSUFFIXED = {"sw01_200", "sw01_204"}
WIDTH = 600


def published(path):
    rows = []
    for line in path.read_text().splitlines():
        if line.strip():
            tag, n, v = line.split()
            rows.append((tag, int(n), int(v)))
    normalized = "".join(f"{t}\t{n}\t{v}\n" for t, n, v in rows)
    if sha256(normalized.encode()).hexdigest() != ROWS:
        raise ValueError("check Table 1 transcription and printed order")
    for name, group in (("all", rows), ("GM", rows[:25]), ("E", rows[25:])):
        n, v = sum(r[1] for r in group), sum(r[2] for r in group)
        simple = sum(b/a for _, a, b in group)/len(group)
        print(name, len(group), "rows", v, "of", n,
              f"weighted {v/n:.6f} equal {simple:.6f}")
    return rows


def load(path, rows):
    requested = {tag for tag, _, _ in rows}
    marks = defaultdict(set)
    raw, bad = Counter(), Counter()
    with path.open("rb") as f:
        if file_digest(f, "sha256").hexdigest() != CLICKS:
            raise ValueError("unexpected clall.txt")
        f.seek(0)
        next(f)
        for line in f:
            _, sec, label, _ = line.split()
            tag = label.decode().strip('"')
            if tag not in requested and tag[:8] not in UNSUFFIXED:
                continue
            raw[tag] += 1
            t = Decimal(sec.decode()) if sec != b"NA" else Decimal("NaN")
            if not t.is_finite() or t < 0:
                bad[tag] += 1
            else:
                marks[tag].add(t)
    for key, n, v in rows:
        tags = [t for t in raw if (t[:8] if key in UNSUFFIXED else t) == key]
        if len(tags) != 1:
            print("abstain", key, "candidates", tags)
            continue
        tag, = tags
        times = marks.pop(tag, set())
        print("input", key, tag, raw[tag], "bad", bad[tag],
              "repeats", raw[tag]-bad[tag]-len(times))
        if not times or bad[tag]:
            print("abstain", key, "missing or invalid times")
            continue
        yield key, n, v, times


def possible(times, n, width=WIDTH):
    """Enumerate exact occupancy sets for fixed, arbitrary and extended windows."""
    bins = Counter()
    events = defaultdict(list)
    for t in times:
        q, r = divmod(t, width)
        bins[int(q)] += 1
        events[r].append(int(q))
    fixed = {len(bins)} if max(bins) < n else set()
    full, edges = set(), set()
    low, high = min(bins), max(bins)

    def record():
        # A translation by whole bins changes the window, not the occupied bins.
        span = high-low+1
        used = len(bins)
        if span <= n:
            full.add(used)
            edges.add(used)
        if span <= n+1:
            # Put just the first occupied bin immediately before the window.
            edges.add(used-1)
        elif span == n+2:
            # Both extreme bins must lie in the two extra intervals.
            edges.add(used-2)

    record()
    first, last = min(times) % width, max(times) % width
    for phase, group in sorted(events.items()):
        # Just past this boundary, all marks with this remainder move left.
        for q in group:
            bins[q] -= 1
            if not bins[q]:
                del bins[q]
            bins[q-1] += 1
        low -= phase == first
        high -= phase == last
        record()
    return fixed, full, edges


def show(counts):
    return ",".join(map(str, sorted(counts))) or "-"


def summarize(name, scores):
    dates = {t[:8] for t in scores}
    misses = [sum(v[j] for v in scores.values()) for j in range(4)]
    failed = [len({t[:8] for t in scores if scores[t][j]}) for j in range(4)]
    print(name, len(scores), "tags", len(dates), "dates, incompatible tags",
          *misses, "dates", *failed)
    return failed


def main(path, summary):
    scores = {}
    for tag, n, v, times in load(path, published(summary)):
        fixed, full, edges = possible(times, n)
        distance = min((abs(k-v) for k in edges), default=None)
        scores[tag] = (v not in fixed, v not in full, v not in edges,
                       distance is None or distance > 1)
        print("sets", tag, "wanted", v, "fixed", show(fixed), "full", show(full),
              "extended", show(edges), "closest full", min((abs(k-v) for k in full), default=None),
              "closest extended", distance)
    print("order: fixed, free, extended, extended with one-count tolerance")
    failed = summarize("overall", scores)
    summarize("explicit suffix", {t: v for t, v in scores.items() if t not in UNSUFFIXED})
    years = sorted({t[:4] for t in scores})
    dates = sorted({t[:8] for t in scores})
    for y in years:
        summarize(y, {t: v for t, v in scores.items() if t.startswith(y)})
    for d in dates:
        summarize("drop "+d, {t: v for t, v in scores.items() if not t.startswith(d)})
    if len(dates) < 10 or len(years) < 2:
        print("insufficient dates")
    else:
        print("multi-date conflict", "pass" if failed[2] >= 2 else "fail")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clall", type=Path)
    parser.add_argument("table1", type=Path)
    args = parser.parse_args()
    main(args.clall, args.table1)
