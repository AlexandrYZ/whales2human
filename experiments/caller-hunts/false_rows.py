"""How often would the search for calls take the start of a hunt for a call? Click lists of tagged whales in seven seas: they hold hunting clicks and no codas. Counts only.

python3 false_rows.py CLICKS.txt       clicks of S429C. The 118 tags that met no sonar, by ../buzz-marks/holds.csv"""
import collections, csv, pathlib, sys
if "--help" in sys.argv or len(sys.argv) != 2: print(__doc__); raise SystemExit
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from steady import SILENT, SPAN, beside, steady


def rows(t):
    """The softest rule of the search, T-3213: 5 to 14 clicks, each at most 0.5 s after the last, 0.06 to 0.35 s apart on average, and no other click for 1.5 s on either side."""
    cut = np.flatnonzero(np.diff(t) > .5); a, b = np.r_[0, cut + 1], np.r_[cut, len(t) - 1]; n = b - a + 1; gap = (t[b] - t[a]) / np.maximum(n - 1, 1); free = np.r_[np.inf, t[a[1:]] - t[b[:-1]], np.inf]
    ok = (n >= 5) & (n <= 14) & (gap >= .06) & (gap <= .35) & (free[:-1] >= 1.5) & (free[1:] >= 1.5); return a[ok], b[ok]


place = {r["recording"]: r["place"] for r in csv.DictReader(open(HERE.parent / "buzz-marks" / "holds.csv")) if "sonar" not in r["place"]}; clicks = collections.defaultdict(list); up = np.array([1.0, 0, 0])
with open(sys.argv[1]) as f:
    next(f)
    for line in f:
        _, t, tag, _ = line.split()[:4]
        if (tag := tag.strip('"')) in place: clicks[tag].append(float(t))
print("place, tags, hunts that begin out of silence, such rows, of these just before a hunt, just after one"); all_ = collections.defaultdict(lambda: np.zeros(5, int))
for tag, t in clicks.items():
    t = np.sort(t); a, b = rows(t); keep = np.ones(len(t), bool)
    for i, j in zip(a, b): keep[i:j + 1] = False
    flag = steady(t[keep], np.tile(up, (keep.sum(), 1)), up, t[-1] + SILENT + 1); s = np.flatnonzero(flag); hunts = 1 + (np.diff(s) > SILENT).sum() if len(s) else 0; x = beside(flag, t[a], t[b] - t[a]) if len(a) else np.zeros((0, 5), bool)
    all_[place[tag]] += [1, hunts, len(a), x[:, 2].sum(), x[:, 4].sum()]
for p, v in sorted(all_.items()): print(f"  {p:18s}", *v)
print("  all               ", *sum(all_.values()))
