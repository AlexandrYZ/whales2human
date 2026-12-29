"""Recount T-4599 enrollment before and after the last history bin."""

import csv
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check
import score


def main(path, folder):
    data, tags = score.read(Path(path)), score.records(folder)
    reference = {row[:3] for row in score.cases(data, tags, verbose=False)}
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
    assert final == reference and len(final) == 714
    assert total["slots"] == 7018


if __name__ == "__main__":
    main(*sys.argv[1:])
