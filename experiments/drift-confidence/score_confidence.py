"""T-3245. Held-out persistence calibration for opposite click tracks."""
from collections import Counter, defaultdict
from pathlib import Path
from random import Random
from statistics import fmean
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "opposite-drift"))
import score as parent


def original_rows():
    """Two CSVs changed in #3158. Restore pinned bytes in a temporary tree."""
    here, data = parent.HERE, parent.DATA
    root = here.parents[1]
    version = "a2aac97bdf342700b94b5f4587fc325d2dbad2a6"
    manifest = here / "inputs.sha256"
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        dest = base / "experiments/opposite-drift"
        dest.mkdir(parents=True)
        shutil.copyfile(manifest, dest / manifest.name)
        for line in manifest.read_text().splitlines():
            _, name = line.split()
            path = base / name
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.name in ("days.csv", "recorders.csv"):
                path.write_bytes(subprocess.check_output(
                    ["git", "show", f"{version}:{name}"], cwd=root))
            else:
                shutil.copyfile(root / name, path)
        try:
            parent.HERE, parent.DATA = dest, dest.parent / "whale-minutes"
            return parent.collect()  # includes all 66 original hash checks
        finally:
            parent.HERE, parent.DATA = here, data


def calibrated(rows):
    sizes = Counter(r["date"] for r in rows)
    labels = parent.labels(rows)
    days = Counter(labels.values())
    cells = defaultdict(list)
    for r in rows:
        r["block"] = labels[r["date"]]
        r["speed"] = "flat" if not r["db"] else "small" if abs(r["db"]) < 10 else "large"
        r["s"] = parent.sign(r["db"])
        r["agree"] = r["s"] * r["vote"]
        r["weight"] = 1 / (days[r["block"]] * sizes[r["date"]])
        if r["s"]:
            cells[r["archive"], r["speed"]].append(r)
    for r in rows:
        train = [x for x in cells[r["archive"], r["speed"]] if x["block"] != r["block"]]
        num = sum(x["weight"] * x["s"] * (x["y"]-x["base"]) for x in train)
        correction = num / (2 + sum(x["weight"] for x in train))
        p = min(.95, max(.05, r["base"] + r["s"] * correction))
        r.update(cal=p, across=p+.05*r["vote"], reverse=p-.05*r["vote"],
                 reduce=p-.05*r["s"], correction=correction)
        r["saving"] = (p-r["y"])**2 - (r["across"]-r["y"])**2


def summary(label, rows):
    def loss(key):
        return fmean(parent.means(rows, lambda r: (r["y"]-r[key])**2).values())

    gains = parent.means(rows, lambda r: r["saving"])
    print("panel", label, len(rows), len(gains), sum(v > 1e-12 for v in gains.values()),
          *(loss(k) for k in ("base", "adjusted", "cal", "across", "reverse", "reduce")),
          fmean(gains.values()))
    return gains


def main():
    issued = [r for r in original_rows() if r["side"] == "opposite"]
    rows = [r for r in issued if r["y"] is not None]
    if (len(issued), len(rows), len(set(parent.labels(rows).values()))) != (644, 455, 53):
        raise ValueError("Check T-3245 sample")
    calibrated(rows)
    original = fmean(parent.means(rows, lambda r: r["gain"]).values())
    if abs(original-.00535) > .00001:
        raise ValueError("Check T-3245 score")
    print("original", original)
    keys = "recorder file minute B A db da h vote y cal across reverse reduce saving".split()
    print("columns", *keys)
    for r in issued:
        print("row" if r["y"] is not None else "missing", *(r.get(k) for k in keys))
    gains = summary("all", rows)
    for key in ("archive", "speed", "agree"):
        for value in sorted({r[key] for r in rows}):
            summary(str(value), [r for r in rows if r[key] == value])
    for name in ("ADEON", "AEON"):
        for speed in ("small", "large"):
            coeff = [.1+r["correction"] for r in rows
                     if r["archive"] == name and r["speed"] == speed]
            print("persistence", name, speed, min(coeff), max(coeff))
    for block, gain in gains.items():
        print("block", block, sum(r["block"] == block for r in rows), gain,
              fmean(x for k, x in gains.items() if k != block))
    rng = Random(3245)
    v = list(gains.values())
    boot = sorted(fmean(rng.choices(v, k=len(v))) for _ in range(20000))
    print("interval", boot[499], boot[19499])
    print("improved", sum(r["saving"] > 1e-12 for r in rows),
          "worse", sum(r["saving"] < -1e-12 for r in rows))
    print("worst", min(rows, key=lambda r: r["saving"]))


if __name__ == "__main__":
    main()
