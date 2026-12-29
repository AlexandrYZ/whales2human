"""Are the trains that we call large sperm whales? Pictures for two reviewers who know neither date nor answer. Added after the count, no verdict

python3 look.py draw RAW OUT BLIND        each large train of trains.csv, and as many recordings of the same summers without a whale, each as BLIND/NN.png with its number in it. The key goes to OUT/key.csv
python3 look.py answers OUT A.csv B.csv   A and B: number, answer ("sperm whale", "not", "cannot tell"). Writes looked.csv beside the other temporary files

RAW holds the sound as summers.py measure fetches it. The brief for the reviewers is ../oregon-seasons/brief.md
"""

import pathlib
import sys

import numpy as np
import pandas as pd

import summers

pilot, lengths = summers.pilot, summers.lengths
import judges  # noqa: E402  of ../oregon-seasons
from fetch import outside, same, save  # noqa: E402

HERE = summers.HERE


def sample():
    f, t = pd.read_csv(HERE / "files.csv"), pd.read_csv(HERE / "trains.csv")
    big, r = t[lengths.large(t)][["date", "time", "train"]].assign(yes=1), np.random.default_rng(531)
    none = f[~f.heard & (f.seconds >= pilot.WHOLE)].sample(len(big), random_state=int(r.integers(1 << 30)))[["date", "time"]].assign(train=-1, yes=0)
    q = pd.concat([big, none]).merge(pd.read_csv(HERE / "summers.csv")[["date", "time", "file"]], on=["date", "time"]).merge(f[["date", "time", "sha256"]], on=["date", "time"])
    assert len(q) == 2 * len(big)
    q = q.sample(frac=1, random_state=int(r.integers(1 << 30))).reset_index(drop=True)
    return q.assign(number=range(1, len(q) + 1))


def draw(raw, out, blind):
    out, blind = outside(out), outside(blind)
    out.mkdir(parents=True, exist_ok=True)
    blind.mkdir(parents=True)
    q = sample()
    q[["number", "date", "time", "train", "yes"]].to_csv(out / "key.csv", index=False)
    for s in q.itertuples():
        x, _ = pilot.read(same(raw / s.file.replace(":", ""), s.sha256))
        if s.yes:
            whales = [t for t, why in pilot.trains(x, pilot.ping(s.date))[0] if why == "whale"]
            c = (whales[int(s.train)] * pilot.FS).astype(int)
            most = max(c, key=lambda a: ((c >= a) & (c < a + judges.PIECE * pilot.FS)).sum())
            start = min(max(most / pilot.FS - 0.5, 0), len(x) / pilot.FS - judges.PIECE)
            clicks = c[(c >= start * pilot.FS) & (c < (start + judges.PIECE) * pilot.FS)]
        else:
            clicks, start = judges.shown(x, s, out)
        judges.picture(x, clicks, start, blind / f"{s.number:02d}.png")
        print(s.number, "of", len(q), flush=True)


def answers(out, a, b):
    key = pd.read_csv(out / "key.csv")
    for n, f in (("a", a), ("b", b)):
        v = pd.read_csv(f).set_index("number").answer.str.strip()
        assert v.index.is_unique and set(v.index) == set(key.number) and v.isin(judges.ANSWERS).all(), "an answer is missing"
        key[n] = key.number.map(v)
    save(key, "looked.csv")
    both = (key.a == judges.ANSWERS[0]) & (key.b == judges.ANSWERS[0])
    for name, k in (("large trains", key.yes == 1), ("recordings without a whale", key.yes == 0)):
        print(f"{name}: both say sperm whale of {(both & k).sum()} of {k.sum()}, the first of {(key.a[k] == judges.ANSWERS[0]).sum()}, the second of {(key.b[k] == judges.ANSWERS[0]).sum()}")
    day = key[both & (key.yes == 1)].groupby(key.date.str[:4]).date.nunique()
    print("days with a large train that both confirm:", day.to_dict(), "of", key[key.yes == 1].groupby(key.date.str[:4]).date.nunique().to_dict())


if __name__ == "__main__":
    {"draw": draw, "answers": answers}[sys.argv[1]](*map(pathlib.Path, sys.argv[2:5]))
