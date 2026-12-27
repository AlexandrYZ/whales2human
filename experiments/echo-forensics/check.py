"""Recount the published tables of T-3791. Standard library only.

    python3 -I experiments/echo-forensics/check.py"""
import csv
import random
import statistics
from pathlib import Path

HERE = Path(__file__).resolve().parent
calls = [r for r in csv.DictReader(open(HERE / "calls-with-echo.csv")) if r["delay_ms"]]
sums = list(csv.DictReader(open(HERE / "collections.csv")))
print("calls tested:", sum(int(r["tested"]) for r in sums), "with an echo:", len(calls))
clips = sorted((int(r["file"][4:]), float(r["delay_ms"])) for r in calls if r["file"].startswith("s07_") and r["collection"] == "Dominica clips")
near = [i for i in range(len(clips) - 1) if clips[i + 1][0] - clips[i][0] <= 3]


def change(d):
    return statistics.median(abs(d[i + 1] - d[i]) for i in near)


delays = [d for _, d in clips]
seen, dice = change(delays), random.Random(0)
lot = [change(dice.sample(delays, len(delays))) for _ in range(20000)]
print(f"neighbouring clips: {len(near)} pairs, change {seen} ms, shuffled {statistics.median(lot)} ms, p {(1 + sum(v <= seen for v in lot)) / 20001:.5f}")
