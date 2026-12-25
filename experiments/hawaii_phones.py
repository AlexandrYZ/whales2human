"""How loud is each phone, and does one front phone carry a copy of another?

Looked at after the result of hawaii_center.py, to check a point raised by
@sergey-nechaev in #433. No score of that program is changed here.

  hawaii_phones.py files FOLDER OUT [filename ...]   whole FLACs -> two tables
  hawaii_phones.py dates FOLDER OUT                  first 20 MB of 33 FLACs -> one table
  hawaii_phones.py summary                           the numbers of the page, from the tables
"""

from collections import Counter
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.signal import butter, sosfilt
import soundfile as sf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from hawaii_center import check, classify, manifest, match, measure, prepare, read  # noqa:E402
from hawaii_quiet import cells, rows, stream  # noqa:E402

BAND = butter(3, [3000, 20000], btype="bandpass", fs=500000, output="sos")
OFF = {"off10": 0.10, "off15": 0.15, "off20": 0.20}
FILES = "file tests level1 level2 level3 level4 level5 level6 start1 start2 start3 start4 start5 start6 leak12 leak13 leak23 quiet_cells part_of_3_on_2 part_of_2_on_3".split()
TESTS = "file time_s lag12 lag14 lag46 phone3 phone5 size1 size3 size3_at_zero off10 off15 off20 off15_late".split()
DATES = "file generation channels quiet_cells level1 level2 level3 level4 level5 level6 leak12 leak13 leak23 other_leaks".split()


def products(y):
    """Of filtered samples: for each 10 ms cell, the sum of products of every two phones."""
    c = y.reshape(len(y), -1, 5000)
    return np.einsum("ict,jct->cij", c, c)


def quiet(s):
    """Cells at or under the median on phones 4, 5 and 6, so a bad front phone cannot choose them."""
    power = np.einsum("cii->ci", s)
    low = power <= np.median(power, axis=0)
    return low[:, 3 if low.shape[1] == 6 else 0 :].all(axis=1)


def level(s):
    return np.sqrt(np.median(np.einsum("cii->ci", s), axis=0) / 5000)


def leak(s, i, j):
    """Correlation of two phones at zero delay in the typical quiet cell."""
    return float(np.median(s[:, i, j] / np.sqrt(s[:, i, i] * s[:, j, j])))


def size(ref, other, t, lags):
    """How much of `other` has the shape of the pulse of `ref` at t, as a share of its size."""
    x = ref[t - 25 : t + 55].astype(float)
    return max((float(x @ other[t + k - 25 : t + k + 55] / (x @ x)) for k in lags), key=abs)


def whole(path, row):
    raw = read(path)
    got = measure(raw, row, True)
    s = np.concatenate([products(32768 * y) for y in stream(path, "low")])  # raw 16-bit counts
    inner = s[100:5900]
    q = quiet(inner)
    keep = cells(path, got["calls"]).reshape(-1)  # the frozen choice of hawaii_quiet.py, for the slopes
    b = inner[keep].sum(axis=0)
    name = path.name
    line = [name, len(got["calls"]), *level(inner).round(1), *level(s[1:400]).round(1)]
    line += [round(leak(inner[q], *p), 3) for p in ((0, 1), (0, 2), (1, 2))]
    line += [int(keep.sum()), round(b[1, 2] / b[2, 2], 3), round(b[1, 2] / b[1, 1], 3)]

    w = [prepare(v) for v in raw]
    after = [prepare(raw[2] - np.float32(c) * raw[1]) for c in OFF.values()]
    after.append(prepare(raw[2] - np.float32(0.15) * np.roll(raw[1], 5000)))  # control, 50 ms too late
    tests = []
    for t, m, long_lag, b46, p3, p5, r3, r5, a, c in sorted(got["calls"]):
        at = t + m
        near = range(round(p3) - 8, round(p3) + 9)
        shape = [
            size(w[1][0], w[0][0], at, range(-m - 8, -m + 9)),
            size(w[1][0], w[2][0], at, near),
            size(w[1][0], w[2][0], at, [0]),
        ]
        new = [classify(match(w[1], v, at, 180), p3) for v in after]
        tests.append([name, f"{t / 1e5:.5f}", m * 10, long_lag * 10, b46 * 10, a, c, *(f"{v:.3f}" for v in shape), *new])
    return line, tests


def start(path, row):
    """The first 4 s of a file cut off by a byte range."""
    with sf.SoundFile(path) as f:
        x = f.read(2000000, dtype="int16").T.astype(float)
    if len(x) not in (3, 6) or x.shape[1] != 2000000:
        raise ValueError("Unsupported format, abstain")
    s = products(sosfilt(BAND, x))[1:]
    q = quiet(s)
    pairs = {f"{i + 1}{j + 1}": round(leak(s[q], i, j), 3) for i in range(len(x)) for j in range(i + 1, len(x))}
    front = [pairs.pop(k) for k in ("12", "13", "23")]
    other = " ".join(f"{k}:{v}" for k, v in pairs.items() if abs(v) >= 0.1)
    levels = [*level(s).round(1), "", "", ""][:6]
    return [row["file"], row["generation"], len(x), int(q.sum()), *levels, *front, other or "none"]


def table(name):
    return list(csv.DictReader((HERE / name).open(), delimiter="\t"))


def append(path, head, lines):
    new = not path.exists()
    with path.open("a") as f:
        for line in ([head] if new else []) + lines:
            f.write("\t".join(map(str, line)) + "\n")


def summary():
    files, tests, dates = (table(f"hawaii-phones{x}.tsv") for x in ("", "-tests", "-dates"))
    assert len(files) == 46 and len(tests) == sum(int(r["tests"]) for r in files) and len(dates) == 33
    print("Tests by month and day:", dict(Counter(r["file"][9:13] for r in tests)))
    july = [r for r in tests if r["file"][5:13] == "20170716"]
    for minute in sorted({r["file"] for r in july}):
        part = [r for r in july if r["file"] == minute]
        z = [float(r["size3_at_zero"]) for r in part if r["phone3"] == "zero"]
        f = next(r for r in files if r["file"] == minute)
        print(minute, len(part), dict(Counter(r["phone3"] for r in part)))
        print("  phone 3 under 20% of phone 2:", sum(abs(float(r["size3"])) < 0.2 for r in part), end="; ")
        print(f"phone 1, median size: {np.median([abs(float(r['size1'])) for r in part]):.2f}", end="; ")
        print("copy of 2 on 3 in near-zero matches, quartiles:", np.percentile(z, [25, 50, 75]).round(3), end="; ")
        print("part of 3 on 2 in quiet cells:", f["part_of_3_on_2"])
    print("All three, under 20%:", sum(abs(float(r["size3"])) < 0.2 for r in july), "of", len(july))
    zero = [r for r in july if r["phone3"] == "zero"]
    for k in (*OFF, "off15_late"):
        print(f"{k}: of {len(zero)} near-zero matches left", sum(r[k] == "zero" for r in zero), end="; ")
        print("near zero in all tests", sum(r[k] == "zero" for r in july), end="; ")
        print("spacing", sum(r["phone3"] == "line" for r in july), "->", sum(r[k] == "line" for r in july))
    pilot = "1705_20171028_204027_033.flac"
    fine = [r for r in tests if r["file"][5:11] in ("201709", "201710")]
    print("October pilot, spacing before and after 15%:", [sum(r[k] == "line" for r in fine if r["file"] == pilot) for k in ("phone3", "off15")])
    rest = [r["phone3"] == "line" for r in fine if r["file"] != pilot]
    print("September and October outside the pilot, spacing:", sum(rest), "of", len(rest))
    print("Whole minutes with a front leak or a front phone under a third of phones 4 to 6:")
    for r in files:
        v = [float(r[f"level{i}"]) for i in range(1, 7)]
        leaks = [k for k in ("leak12", "leak13", "leak23") if abs(float(r[k])) >= 0.1]
        weak = [i + 1 for i in range(3) if v[i] < np.median(v[3:]) / 3]
        if leaks or weak:
            print(" ", r["file"][5:20], "levels", *(round(q) for q in v), "weak", weak, *(f"{k} {r[k]}" for k in leaks))
    print("Sampled dates with a leak:")
    for a, b, name in (("20170714", "20170715_12", "14 July to 15 July 12:00"), ("20170715_12", "20170802", "15 July 18:00 to 1 August"), ("20170802", "20170825", "11 to 24 August"), ("20170825", "20170901", "27 to 30 August")):
        part = [r for r in dates if a <= r["file"][5:20] < b]
        hit = [r for r in part if max(abs(float(r[k])) for k in ("leak12", "leak13", "leak23")) >= 0.1]
        print(f"  {name}: {len(hit)} of {len(part)}; other phones:", [(r["file"][5:20], r["other_leaks"]) for r in part if r["other_leaks"] != "none"])


if __name__ == "__main__":
    mode, args = sys.argv[1], [Path(a) for a in sys.argv[2:]]
    if mode == "files":
        every = {r["filename"]: r for r in manifest() + rows()}
        pins = dict(reversed(r.split()) for r in (HERE / "hawaii-center.sha256").read_text().splitlines())
        assert set(pins) == set(every)
        for name in [a.name for a in args[2:]] or sorted(every, key=lambda n: n[5:]):
            if check(args[0] / name, every[name]) != pins[name]:
                raise ValueError("SHA-256 mismatch")
            line, tests = whole(args[0] / name, every[name])
            append(args[1] / "hawaii-phones.tsv", FILES, [line])
            append(args[1] / "hawaii-phones-tests.tsv", TESTS, tests)
    elif mode == "dates":
        lines = [start(args[0] / r["file"], r) for r in table("hawaii-phones-dates.tsv")]
        append(args[1] / "hawaii-phones-dates.tsv", DATES, lines)
    elif mode == "summary":
        summary()
    else:
        raise SystemExit(__doc__)
