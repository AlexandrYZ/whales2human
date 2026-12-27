"""Rebuild first-season minutes from T-2986 and write the reference table.

python -IB rebuild.py DETECTIONS_DIRECTORY PRIVATE_OUTPUT_DIRECTORY [--history]
Keep the three CSV files outside the repository. No score is computed here.
"""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime, timedelta
import gzip
import hashlib
from pathlib import Path
import sys

import duckdb
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ADEON = ROOT / "experiments/adeon"
RELEASE = ROOT / "experiments/whale-minutes"
SITES = ("BLE2017-501", "BLE2018-508")


def check(path, digest):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != digest:
            raise ValueError(f"hash mismatch for {path.name}")


for manifest in ("inputs.sha256", "second.sha256"):
    for line in (HERE / manifest).read_text().splitlines():
        digest, path = line.split()
        check(ROOT / path, digest)
# Other modules imported by season, also from the planned revision.
check(ADEON / "vertical.py", "a2a8e9deb293eb04e9a1d2a8c7f7f0de411b69c0ca1b835965eafb4336adba26")
check(ADEON / "depth_checks.py", "058412dfe2b26d08f6904962b570cee98435ab1cbad7f3eba1733c1ea93603ba")
check(ADEON / "formation.py", "952b83fa461a6a71154e72d4d22963d44aef768bdbe199059ee9250e6545bb01")

sys.path.insert(0, str(ADEON))
import season  # sets heading.STEP before strict copies it
import heading
import lander
import season_checks
import strict

assert season.PAST == 4 and season.NEXT == 2 and heading.STEP == strict.STEP == 60
assert lander.DEPTH["ble"] == season_checks.DEPTH["ble"] == 868


def rows(path):
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def starts():
    channels = defaultdict(list)
    for row in rows(ADEON / "season-files.csv"):
        if row["file"].startswith("ble/"):
            device, ch, stamp, ext = Path(row["file"]).name.split(".")
            assert ext == "flac" and device in ("AMAR501", "AMAR508")
            channels[device, stamp].append(int(ch))
    return channels


def utc(stamp):
    return datetime.strptime(stamp, "%Y%m%dT%H%M%SZ")


def in_season(device, stamp):
    return device != "AMAR508" or "20180611" <= stamp[:8] <= "20181103"


def detections(folder, site, channels, focal, prior=None):
    path = folder / (site + ".parquet")
    pins = rows(ROOT / "experiments/coda-hunters/inputs.csv")
    digest, = (row["sha256"] for row in pins if row["file"] == path.name)
    check(path, digest)
    spec, = (r for r in rows(RELEASE / "recorders.csv") if r["recorder"] == site)
    assert spec["amar"] == "AMAR" + site[-3:]
    assert spec["samples_per_s"] == "8000" and float(spec["depth_m"]) == 868
    tilt, toward = np.deg2rad([float(spec["lean"]), float(spec["toward"])])
    up = np.array([np.sin(tilt)*np.cos(toward), np.sin(tilt)*np.sin(toward), np.cos(tilt)])
    cal = dict(T=np.eye(3), up=up, **lander.LOW_TRACK)

    with gzip.open(RELEASE / f"recordings/{site}.csv.gz", "rt") as f:
        summaries = list(csv.DictReader(f))
    info = {r["recording"]: r for r in summaries}
    assert len(info) == len(summaries)
    include = []
    for (device, stamp), ch in sorted(channels.items()):
        if device != spec["amar"]:
            continue
        focal["starts"] += 1
        if sorted(ch) != [1, 2, 3, 4]:
            focal["channels excluded"] += 1
        elif not in_season(device, stamp):
            focal["date excluded"] += 1
        elif stamp not in info:
            focal["unavailable"] += 1
        else:
            include.append(stamp)

    extra = set()
    if prior is not None:
        # Pool both devices at Blake. Take the union of UTC intervals across
        # all 96 original starts, never extending them from the added files.
        origins = {utc(stamp) for _, stamp in channels}
        assert len(origins) == len(channels) == 96
        for stamp in info:
            if (spec["amar"], stamp) in channels:
                continue
            then = utc(stamp)
            if any(then < start <= then + timedelta(minutes=90) for start in origins):
                prior["starts"] += 1
                if in_season(spec["amar"], stamp):
                    extra.add(stamp)
                else:
                    prior["date excluded"] += 1
        include = sorted(include + list(extra))

    with duckdb.connect(":memory:", config={"threads": 1, "memory_limit": "512MB"}) as db:
        q = db.execute('''SELECT recording,"second",loud,x,y,"up",alike
                          FROM read_parquet(?) WHERE recording IN (SELECT unnest(?))
                          ORDER BY recording,"second"''', [str(path), include]).fetchnumpy()
    start = 0
    for stamp in include:
        stats = prior if stamp in extra else focal
        n, seconds = (int(info[stamp][key]) for key in ("clicks", "seconds"))
        block = slice(start, start+n)
        start += n
        assert len(q["recording"][block]) == n and (q["recording"][block] == stamp).all()
        d = np.zeros((n, 10), dtype="f4")
        for j, col in zip((0, 1, 2, 3, 4, 7), ("second", "loud", "x", "y", "up", "alike")):
            values = q[col][block]
            assert not np.ma.is_masked(values)
            d[:, j] = values
        assert np.isfinite(d).all() and (np.diff(d[:, 0]) > 0).all()
        stats["matched"] += 1
        stats["detections"] += n
        if not 100 <= n <= 75 * max(540, seconds + 1):
            stats["size excluded"] += 1
            continue
        yield spec["amar"], stamp, d, seconds, cal
    assert start == len(q["recording"])


def rebuild(folder, history=False):
    channels = starts()
    files = []
    for site in SITES:
        focal, prior = Counter(), Counter() if history else None
        for device, stamp, d, seconds, cal in detections(folder, site, channels, focal, prior):
            original = (device, stamp) in channels
            stats = focal if original else prior
            # Whole-record tracking with no echo veto. The pinned fits use
            # horizontal range directly. Only complete released minutes count.
            raw, _ = lander.whales(d, cal, 868.)
            w = [x for x in raw if heading.sperm(x)]
            stats["raw tracks"] += len(raw)
            stats["regular tracks"] += len(w)
            if not w:
                stats["no regular track"] += 1
                continue
            apart = np.zeros((len(w), len(w)), bool)
            for i, a in enumerate(w):
                for j in range(i):
                    b = w[j]
                    apart[i, j] = apart[j, i] = (
                        heading.separation(a, b) >= 5 and
                        max(heading.copy_share(a["t"], b["t"]), heading.copy_share(b["t"], a["t"])) < .25)
            v = [heading.sideways(x, 868., seconds) for x in w]
            assert all(len(x) == seconds // 60 for x in v)
            time = utc(stamp)
            hour = (time - datetime(2018, 1, 1)).total_seconds() / 3600
            files.append(dict(name=f"{device}.{stamp}.flac", station="ble", day="ble"+stamp[:8],
                              hour=hour, whales=w, apart=apart, v=v, focal=original))
            stats["retained"] += 1
            stats["without edges"] += int(not apart.any())
            if not original:
                finite = np.array([np.isfinite(x[:, 0]).sum() for x in v])
                prior["finite minutes"] += int(finite.sum())
                prior["eligible tracks"] += int((finite >= 2).sum())
                prior["eligible files"] += int((finite >= 2).any())
        print(site, ", ".join(f"{key} {focal[key]}" for key in (
            "starts", "channels excluded", "date excluded", "unavailable", "matched", "detections",
            "size excluded", "raw tracks", "regular tracks", "no regular track", "retained", "without edges")))
        if history:
            print(site, "additional", ", ".join(f"{key} {prior[key]}" for key in (
                "starts", "date excluded", "matched", "detections", "size excluded", "raw tracks",
                "regular tracks", "no regular track", "retained", "finite minutes", "eligible tracks", "eligible files")))
    return files


def write(files, out):
    counts = Counter()
    with (out / "minutes.csv").open("w", newline="") as m, (out / "edges.csv").open("w", newline="") as e:
        minute, edge = csv.writer(m), csv.writer(e)
        minute.writerow("recording minute whale k kind speed error bearing".split())
        edge.writerow(["recording", "i", "j"])

        def save(name, i, k, kind, v):
            for t in np.flatnonzero(np.isfinite(v[:, 0])):
                assert np.isfinite(v[t]).all()
                minute.writerow([name, t, i, k, kind, *v[t, :3]])
                counts[kind] += 1

        for f in files:
            name = f["name"]
            if not f["focal"]:
                for i, v in enumerate(f["v"]):
                    save(name, i, 0, "all", v)
                continue
            for i, j in np.argwhere(np.triu(f["apart"], 1)):
                edge.writerow([name, i, j])
                counts["edges"] += 1
            for i, (x, v) in enumerate(zip(f["whales"], f["v"])):
                save(name, i, 0, "all", v)
                for k in range(2, len(v) - 1, 2):
                    for kind in ("previous", "next"):
                        fit = strict.windows(x, 868., len(v), 60*k, kind == "next")
                        save(name, i, k, kind, fit)
    print("Apart pairs", counts["edges"], "finite minutes by kind",
          *(f"{kind} {counts[kind]}" for kind in ("all", "previous", "next")))

    # Pass all files to the unchanged reference. Only the focal files can
    # supply forecast rows here. Extra files contribute to older evidence.
    day, where, values, _ = season_checks.table(files)
    focal = np.array([f["focal"] for f in files])
    keep = focal[where[:, 0]]
    day, where, values = day[keep], where[keep], values[keep]
    assert np.isfinite(values).all() and values.shape == (len(day), 6)
    with (out / "parent.csv").open("w", newline="") as dest:
        writer = csv.writer(dest)
        writer.writerow("recording k last mean older pool now next".split())
        for (n, second), row in zip(where, values):
            assert second % 120 == 0
            writer.writerow([files[n]["name"], second // 60, *row])
    print("Reference rows", len(day), "dates", len(set(day)), "recordings", len(set(where[:, 0])),
          "retained without reference rows", focal.sum() - len(set(where[:, 0])))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--history", action="store_true")
    args = parser.parse_args()
    write(rebuild(args.folder, args.history), args.out)
