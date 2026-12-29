"""Were sperm whales heard off Monterey on the days of slots.csv, or of other lists? Writes monterey.csv: date, yes, and whose answer it is

python3 monterey.py PRESENCE.csv YEAR2016.csv SCAN [LIST.csv ...]

PRESENCE.csv is outputs/files/acoustic_outputs/presence.csv of github.com/woestreich/cachalot_seasonal, commit 3b83f194c4, by Oestreich and others. YEAR2016.csv is 2016.csv of ../monterey-2016 (T-4915), 2016 counted again
with the settings of the other years. SCAN is what ../monterey-2016/scan.py has made of the days of 2023, for which there is no published table. A day without an answer is left out.
"""

import hashlib
import pathlib
import sys

import pandas as pd

from fetch import save

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "monterey-2016"))
PINS = "3d0ddc8f4825ee1089d56fed65c0bb86d9de4265a2be82ef44f9eb751b67d379", "1e40c72572f7d29dcb582c16ab1b58b053cb59226e2cabf75f0dc286aa1cf1af"


def main(presence, year, scan, *lists):
    import count

    for f, pin in zip((presence, year), PINS):
        if hashlib.sha256(f.read_bytes()).hexdigest() != pin:
            raise SystemExit(f"{f} is not the table that we read")
    theirs, again = pd.read_csv(presence).set_index("date").yn, pd.read_csv(year).set_index("date").counted_alike
    out = []
    for d in sorted({d for f in lists or (HERE / "slots.csv",) for d in pd.read_csv(f).date}):
        if d[:4] == "2016":
            out += [(d, int(again[d]), "T-4915")] if d in again.index else []
        elif d in theirs.index:
            out.append((d, int(theirs[d]), "Oestreich and others"))
        elif (scan / f"{d}.npz").exists():
            out.append((d, int(count.rows(scan, d, "NEW") > 0), "our copy of their detector"))
    q = pd.DataFrame(out, columns=["date", "yes", "by"])
    save(q, "monterey.csv")
    print(len(q), "days:", q.by.value_counts().to_dict())  # no answer before the count


if __name__ == "__main__":
    main(*map(pathlib.Path, sys.argv[1:]))
