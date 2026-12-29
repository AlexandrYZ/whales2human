"""Independently rebuild the date/label joins and check the forecast denominators and losses."""
import csv
import gzip
import math
import runpy
import subprocess
from collections import Counter
from datetime import date, timedelta
from io import StringIO
from pathlib import Path

SCORE = Path(__file__).with_name("score.py")
SOURCE = "4033bfba6c847cfc287581e8d2bbcbb09cbef33b:experiments/whale-minutes"
STATIONS = ("CHB2018-507", "SAV2018-509", "CHB2019-706", "SAV2019-679")


def read(kind, name):
    raw = subprocess.check_output(["git", "show", f"{SOURCE}/{kind}/{name}.csv.gz"])
    return list(csv.DictReader(StringIO(gzip.decompress(raw).decode("utf-8"))))


def by_station(name):
    active = {r["hour"] for r in read("hours", name) if int(r["recordings"]) > 0}
    days = Counter(hour[:8] for hour in active)
    records = {
        r["recording"] for r in read("recordings", name)
        if r["recording"][:11] in active and r["fit"] and r["noise"]
        and float(r["fit"]) >= 70 and float(r["noise"]) <= -40
    }
    found = set()
    pulsed = set()
    for r in read("whales", name):
        if r["recording"] not in records or not all(r[k] for k in ("steady", "uneven", "interval")):
            continue
        if not (float(r["steady"]) >= 60 and 0.5 <= float(r["uneven"]) < 10 and 0.35 <= float(r["interval"]) < 1.4):
            continue
        found.add(r["recording"][:8])
        if float(r["pulses"] or 0) > 0:
            pulsed.add(r["recording"][:8])
    return days, found, pulsed


def expected(sites, strict):
    labels = {}
    for i, j, first, last in ((0, 1, "20181109", "20191025"), (2, 3, "20191101", "20201128")):
        left, right = STATIONS[i], STATIONS[j]
        for key in sites[left][0].keys() & sites[right][0].keys():
            day = date(int(key[:4]), int(key[4:6]), int(key[6:]))
            keys = [(day - timedelta(days=k)).strftime("%Y%m%d") for k in (0, 1, 2, 8)]
            if keys[-1] < first or key > last:
                continue
            if min(sites[station][0][k] for station in (left, right) for k in keys) >= (22 if strict else 20):
                for station in (left, right):
                    labels[day, station] = int(key in sites[station][2 if strict else 1])
    return labels


def main():
    sites = {name: by_station(name) for name in STATIONS}
    panels, predictions, results, verdict = runpy.run_path(str(SCORE))["run"]()
    for strict, (panel, predicted, summary) in enumerate(zip(panels, predictions, results)):
        labels = expected(sites, strict)
        assert len(panel) == len(labels)
        assert {(d, s): y for d, s, y, _ in panel} == labels
        epoch = date(1970, 1, 1)
        dates = {day for day, _ in labels}
        wanted = {
            (d, s): y for (d, s), y in labels.items()
            if sum((v - epoch).days <= ((d - epoch).days // 28) * 28 - 8 for v in dates) >= 56
        }
        assert len(predicted) == len(wanted) == summary["n"]
        assert {(d, s): y for _, d, s, y, _ in predicted} == wanted
        losses = [math.fsum((y - p[i]) ** 2 for _, _, _, y, p in predicted) / len(predicted)
                  for i in range(3)] if predicted else []
        assert all(abs(a - b) < 1e-13 for a, b in zip(losses, summary["loss"]))
        assert len({(d - epoch).days // 28 for d, _ in wanted}) == summary["blocks"]
        for site, totals in summary["counts"].items():
            assert totals == [sum(s.startswith(site) and y == k for (_, s), y in wanted.items()) for k in (0, 1)]
        print(f"{'strict' if strict else 'primary'}: {len(labels)} eligible, {len(wanted)} scored, Brier "
              + ", ".join(f"{value:.8f}" for value in losses))
    print(f"CHECK PASS {verdict}")


if __name__ == "__main__":
    main()
