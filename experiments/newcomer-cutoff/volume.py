"""T-3175 audio payload, without reading audio, tracks or velocities. See plan.md.

From the checkout root run python3 -IB experiments/newcomer-cutoff/volume.py
"""
import csv
import hashlib
import io
import re
from collections import defaultdict, Counter
from datetime import datetime
from itertools import groupby
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
PINS = {
    "newcomer-course/whales.csv": "64e8500100623e70b4159d69671172af22b68cccdb6cd3f719c33e9e25dbd25f",
    "newcomer-course/newcomer_course.py": "63b07ea66b3dd5f345d0e5f515b2731eab9ed2bf9a6a63f77845553f6bba0101",
    "dive-starts/recordings.csv": "a9a69d44b38319fc5532dfd813c3f4357f77772ec9bd398707ddb0f8aafe69af",
}
TEST = "ble501 ble508 ble705 sav505 sav509 sav510 sav679 wil379 wil504 wil511 wil532".split()
EPOCH = datetime(2018, 1, 1)


def checked(name):
    data = (BASE / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != PINS[name]:
        raise ValueError(name)
    return data.decode("utf-8")


def cases():
    checked("newcomer-course/newcomer_course.py")  # check writer version, never execute it
    rows = csv.DictReader(io.StringIO(checked("newcomer-course/whales.csv")))
    seen, totals = set(), Counter()
    for key, block in groupby(rows, lambda r: (r["deployment"], r["day"], r["hour"], r["newcomer"])):
        assert key not in seen
        seen.add(key)
        new = next(block)
        assert new["role"] == "new" and new["whale"] == key[-1]
        used, valid, paired = set(), False, False
        for whale, rest in groupby(block, lambda r: r["whale"]):
            assert whale != key[-1] and whale not in used
            used.add(whale)
            tracks = list(rest)
            assert len(tracks) in (1, 2) and all(r["role"] == "hunter" for r in tracks)
            assert len({int(r["heard_on"]) for r in tracks}) == 1
            ok = []
            for r in tracks:
                angle = abs((float(r["bearing"])-float(new["bearing"])+180) % 360-180)
                ok.append(int(r["heard_on"]) >= 30 and angle >= 12)
            valid |= any(ok)
            paired |= len(ok) == 2 and all(ok)
            totals["singleton" if len(ok) == 1 else "both" if all(ok) else "failed"] += 1
        assert used and valid and key[0] in TEST + ["ble384"]
        yield key[:3], paired
    print("Hunter groups, singleton / two eligible / two failing one or both",
          totals["singleton"], totals["both"], totals["failed"])


def inventory(starts):
    """Map the catalogue forward just as heading.read and the table writer do."""
    found = defaultdict(list)
    rows = csv.DictReader(io.StringIO(checked("dive-starts/recordings.csv")))
    for r in rows:
        site, amar = r["recorder"].split("_")
        name, stamp, ext = r["recording"].split(".")
        assert amar.upper() == name and ext == "flac"
        time = datetime.strptime(stamp, "%Y%m%dT%H%M%SZ")
        key = site + amar[4:], stamp[:8], f"{(time-EPOCH).total_seconds()/3600:.4f}"
        if key in starts:
            found[key].append(r)
    missing = [k for k in starts if not found[k]]
    ambiguous = [k for k in starts if len(found[k]) > 1]
    print("Recording starts / unique joins / missing / ambiguous",
          len(starts), len(starts)-len(missing)-len(ambiguous), len(missing), len(ambiguous))
    if missing or ambiguous:
        raise ValueError((missing, ambiguous))

    objects, costs = set(), {}
    for key, (r,) in found.items():
        lengths = [int(n) for n in r["bytes"].split()]
        hashes = r["sha256"].split()
        # Each recording denotes either four mono FLACs, or one four-channel FLAC.
        assert len(hashes) == len(lengths) == (4 if key[0] in ("ble501", "ble508") else 1)
        assert all(re.fullmatch("[0-9a-f]{64}", h) for h in hashes)
        assert min(lengths) > 0
        for channel in range(len(lengths)):
            obj = r["recorder"], r["recording"], channel
            assert obj not in objects
            objects.add(obj)
        costs[key] = len(lengths), sum(lengths)
    print("Distinct objects with positive byte counts and SHA-256 entries", len(objects))
    return costs


def summary(rows, costs):
    if not rows:
        return "0 0 0 0 0"
    starts = {key for key, _ in rows}
    days = {key[:2] for key in starts}
    n, size = zip(*(costs[key] for key in starts))
    return f"{len(rows)} {len(days)} {len(starts)} {sum(n)} {sum(size)}"


def report(label, rows, costs):
    # Runs assigned before removing incomplete hunter pairs, within split and site.
    run, prev, first = {}, {}, {}
    for dep, day in sorted({key[:2] for key, _ in rows}):
        site, t = dep[:3], datetime.strptime(day, "%Y%m%d")
        if site not in prev or (t - prev[site]).days > 2:
            first[site] = site + day
        run[dep, day] = first[site]
        prev[site] = t
    print("\n"+label)
    print("group | all B days starts objects bytes | paired B days starts objects bytes")

    def line(name, subset):
        print(name, summary(subset, costs), summary([x for x in subset if x[1]], costs), sep=" | ")

    line("total", rows)
    paired_days = {k[:2] for k, paired in rows if paired}
    line("dates with a pair", [r for r in rows if r[0][:2] in paired_days])
    if label == "test":
        for sign, name in [(True, "Sep9-11"), (False, "other")]:
            line(name, [x for x in rows if (run[x[0][:2]] == "ble20180909") == sign])
    for dep, day in run:
        line(dep+" "+day, [x for x in rows if x[0][:2] == (dep, day)])


def budgets(rows, costs):
    print("\nAll scanned starts per deployment, regardless of whale or calibration status")
    files = defaultdict(list)
    for r in csv.DictReader(io.StringIO(checked("dive-starts/recordings.csv"))):
        files[r["recorder"].replace("_amar", "")].append([int(z) for z in r["bytes"].split()])
    for name in sorted({k[0] for k,_ in rows}):
        parts = files[name]
        print(name, len(parts), sum(map(len,parts)), sum(map(sum,parts)))
    paired = [(k,y) for k,y in rows if y and k[0] in TEST]
    first = {min(k[:2] for k,_ in paired if k[0]==dep) for dep in {k[0] for k,_ in paired}}
    n = Counter(k[:2] for k,_ in paired if not "20180909" <= k[1] <= "20180911")
    biggest = min(n, key=lambda key: (-n[key],key[1],key[0]))
    for label,chosen in [("first per deployment",first), ("most paired outside Sep run",{biggest})]:
        print(label, sorted(chosen), summary([x for x in paired if x[0][:2] in chosen],costs))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    all_rows = list(cases())
    sizes = inventory({k for k, _ in all_rows})
    test = [r for r in all_rows if r[0][0] in TEST]
    dev = [r for r in all_rows if r[0][0] == "ble384"]
    assert len(test) == 120 and len({k[1] for k, _ in test}) == 24 and len(dev) == 91
    report("test", test, sizes)
    report("development", dev, sizes)
    print("\nBytes are FLAC payload only. SHA-256 entries checked for format, no audio fetched or verified.")
    print("Excludes calibration, earlier context, detection products, echoes and track identities.")
    budgets(all_rows, sizes)
