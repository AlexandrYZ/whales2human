"""After the score: how much does it matter to compare with whales silent for *about* as long, as in the exploratory look at 2023?

    python3 -I range.py WORK"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import silence as s

for years in ["2023"], ["2022", "2024"]:
    t, _ = s.load(Path(sys.argv[1]), years, True)
    t = t[t[:, 8] <= s.CROWD]
    out = []
    for c in t[t[:, 3] == 1]:
        p = t[(t[:, 3] == 0) & (t[:, 0] == c[0]) & (t[:, 1] != c[1]) & (t[:, 5] >= c[5] / 2) & (t[:, 5] <= c[5] * 2) & (abs(t[:, 6] - c[6]) <= 5)]
        same, about = p[p[:, 4] == c[4]], p[(p[:, 4] >= c[4] / 1.5 - 1e-9) & (p[:, 4] <= c[4] * 1.5 + 1e-9)]
        if len(set(same[:, 1])) >= 3:
            out.append((c[9], same[:, 9].mean(), np.mean([about[about[:, 1] == r, 9].mean() for r in np.unique(about[:, 1])])))
    a, b, c = np.sum(out, 0)
    print(f"{' and '.join(years)}: {a:.0f} of {len(out)} callers hunt again. Expected from others silent for exactly as long {b:.1f}, for about as long (factor 1.5, mean over recordings) {c:.1f}")
