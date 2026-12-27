"""Sparse TPWS transfer. Run from a file so spawned workers can import it."""
from concurrent.futures import ProcessPoolExecutor
from contextlib import redirect_stdout
import csv
import hashlib
import io
from pathlib import Path
import runpy
import sys
import time
import urllib.request

import h5py
import numpy as np
from scipy.io import loadmat


POLICIES = ("stable", "main", "strict", "as1", "as3")
HELPER = "542f89115586040165237c7f8faf9acc41cf79e26482c22011ad6fe3af37c633"


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def library(path):
    if digest(path.read_text(encoding="utf8").encode()) != HELPER:
        raise ValueError("Need T-3864 check.py at the pinned revision")
    return runpy.run_path(str(path))


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def extract(job):
    root, script, file_id, length, columns = job
    basic = library(script)

    class Sparse(basic["DataRange"]):
        def readinto(self, buf):
            p = self.off
            n = min(len(buf), self.length - p)
            if n <= 0:
                return 0
            for start, b in reversed(self.blocks):
                if start <= p and p + n <= start + len(b):
                    buf[:n] = b[p-start:p-start+n]
                    self.off += n
                    return n
            k = min(max(32768, n), self.length - p)
            self.total += k
            require(self.total <= 48_000_000, "range cap")
            cache = root / f"{file_id}-{p}-{k}.part"
            if cache.exists():
                b = cache.read_bytes()
            else:
                end = p+k-1
                req = urllib.request.Request(self.url, headers={"Range": f"bytes={p}-{end}"})
                for retry in range(4):
                    try:
                        with urllib.request.urlopen(req, timeout=60) as resp:
                            require(resp.status == 206 and
                                    resp.headers.get("Content-Range") == f"bytes {p}-{end}/{length}",
                                    "wrong range")
                            b = resp.read(k)
                            if len(b) != k:
                                raise OSError("short read")
                        break
                    except OSError:
                        if retry == 3:
                            raise
                        time.sleep(2**retry)
                cache.write_bytes(b)
            require(len(b) == k, "bad cache")
            self.blocks.append((p, b))
            buf[:n] = b[:n]
            self.off += n
            return n

    root.mkdir(exist_ok=True, parents=True)
    stream = Sparse(file_id, length)
    with h5py.File(stream, "r") as f:
        spec, level, t = (f[x] for x in ("MSP", "MPP", "MTT"))
        freq = f["f"][...].ravel()
        require(spec.shape == (179, t.size) and level.shape == (1, t.size)
                and freq.size == 179 and np.isfinite(freq).all(), "column mismatch")
        ans = {}
        for j in columns:
            stamp = t[0, j] if t.shape[0] == 1 else t[j, 0]
            ans[j] = (stamp, spec[:, j], level[0, j])
        return freq, t.size, ans


def choose(rows, p, policy, species):
    pool = [r for r in rows if int(r[policy]) == species]
    key = lambda g: digest(f"{p}|{g}".encode())
    rank = lambda r: digest(f"{p}|{r['group']}|{r['start']}".encode())
    first = {}
    for r in sorted(pool, key=rank):
        first.setdefault(r["group"], r)
    picked = [first[g] for g in sorted(first, key=key)[:20]]
    groups = sorted({r["group"] for r in pool}, key=key)
    check = [min((r for r in pool if r["group"] == g), key=rank) for g in groups[:20]]
    require(picked == check, "selection")
    print(p, policy, species, "eligible groups sampled", len(pool), len(groups), len(picked))
    require(len(picked) >= (2 if p < 3 else 1), "insufficient support, stop")
    return picked


def period(root, script, p, grid):
    helper = library(script)
    if p < 3:
        _, _, fid, length, _ = helper["FILES"][p]
        raw, ann = helper["inputs"](root, p)
    else:
        fid, length = 206692, 8135905152
        a, b = root / "annot03.mat", root / "raw03.f64"
        if not a.exists():
            with urllib.request.urlopen("https://dataverse.no/api/access/datafile/206694",
                                        timeout=60) as resp:
                data = resp.read(500_000)
            require(len(data) == 49545, "annotation size")
            a.write_bytes(data)
        require(hashlib.md5(a.read_bytes(), usedforsecurity=False).hexdigest()
                == "79da08ed89350ab6001d5723b0923173", "deposit checksum")
        ann = loadmat(a)["ADRIA_JD_03_annot"]
        if not b.exists():
            b.write_bytes(helper["get_mtt"](fid, length))
        raw = np.fromfile(b, "<f8")
    print("period", p, "MTT count SHA256", len(raw), digest(raw.astype("<f8").tobytes()))
    ix = np.argsort(raw)
    t = raw[ix]
    require(np.isfinite(t).all() and (np.diff(t) > 0).all(), "ambiguous MTT")
    require(np.isfinite(ann).all() and set(ann[:, 1]) == {1, 3}, "missing or new class")
    j = np.searchsorted(t, ann[:, 0])
    np.testing.assert_array_equal(t[j], ann[:, 0])
    y = np.zeros(len(t), dtype=np.uint8)
    require(np.unique(j, return_counts=True)[1].max() <= 2, "multiplicity")
    np.add.at(y, j, ann[:, 1].astype(int))
    require(not np.any(y == 2), "new repeat type, stop")
    with redirect_stdout(io.StringIO()):
        helper["panel"](root, p, t, y, ann, 1.5)
    with (root / f"runs{p:02}.csv").open() as f:
        rows = list(csv.DictReader(f))
    print("all runs, annotated length >=3", 1 + (np.diff(t)*86400 > 1.5).sum(), len(rows))
    panel = {k: [r for c in (1, 3) for r in choose(rows, p, k, c)] for k in POLICIES}
    columns = sorted({int(ix[int(r["start"])]) for rs in panel.values() for r in rs})
    jobs = [(root / f"part{p}-{i}", script, fid, length, cols.tolist())
            for i, cols in enumerate(np.array_split(columns, min(4, len(columns))))]
    merged = {}
    with ProcessPoolExecutor(max_workers=4) as pool:
        for f, n, records in pool.map(extract, jobs):
            require(n == t.size, "MTT length")
            if grid is None:
                grid = f
            np.testing.assert_array_equal(f, grid)
            merged.update(records)
    audit = hashlib.sha256(grid.astype("<f8").tobytes())
    for col in columns:
        stamp, s, level = merged[col]
        require(stamp == raw[col] and np.isfinite(s).all() and np.ptp(s) > 0
                and np.isfinite(level), "broken feature join")
        audit.update(np.r_[col, stamp, s, level].astype("<f8").tobytes())
    print("verified columns and feature SHA256", len(columns), audit.hexdigest())

    def features(row):
        i, end = int(row["start"]), int(row["stop"])
        gap = np.diff(t[i:end])*86400
        _, spectrum, level = merged[ix[i]]
        return (np.log(np.median(gap)),
                gap.std()/gap.mean(), int(np.argmax(spectrum)), level)

    return {k: [(r["group"], int(r[k]), *features(r)) for r in rs]
            for k, rs in panel.items()}, grid

def compare(train, test, policy):
    x = np.asarray([r[2:] for r in train])
    y = np.asarray([r[1] for r in train])
    z = np.asarray([r[2:] for r in test])
    codes = np.array([r[1] for r in test])
    tags, groups = np.unique([r[0] for r in test], return_inverse=True)
    scale = x.std(axis=0)
    scale[scale == 0] = 1.
    hits = []
    for size in (2, 3, 4):
        xx = x[:, :size] / scale[:size]
        zz = z[:, :size] / scale[:size]
        mu = np.stack([xx[y == c].mean(axis=0) for c in (1, 3)])
        d = ((zz[:, None, :] - mu)**2).sum(axis=2)
        pred = np.where(d[:, 0] <= d[:, 1], 1, 3)
        # Independent unscaled centroid bisector with inverse variance weights.
        alt = []
        for r in test:
            margin = 0.
            for j in range(size):
                a, b = [[s[j+2] for s in train if s[1] == c] for c in (1, 3)]
                aa, bb = sum(a)/len(a), sum(b)/len(b)
                avg = sum(a+b)/len(train)
                var = sum((v-avg)**2 for v in a+b)/len(train)
                margin += (bb-aa)*(r[j+2] - (aa+bb)/2)/(var or 1.)
            alt.append(1 if margin <= 0 else 3)
        np.testing.assert_array_equal(pred, alt)
        hits.append(pred == codes)
    hit = np.asarray(hits).T
    print(policy, "fit test groups", len(train), len(test), len(tags))
    for c in (1, 3):
        print("code", c, "n correct by model", (codes == c).sum(), *hit[codes == c].sum(axis=0))
    counts = np.stack([codes == c for c in (1, 3)], axis=1).astype(int)

    def metrics(w):
        denom = w @ counts
        keep = (denom > 0).all(axis=1)
        recall = [(w[keep] @ (hit * counts[:, c, None]))/denom[keep, c, None]
                  for c in range(2)]
        mean = (recall[0] + recall[1])/2
        return np.column_stack([*recall, mean, mean[:, 1]-mean[:, 0], mean[:, 2]-mean[:, 1]])

    def show(label, x):
        print(label, *(f"{v:.6f}" for v in x))

    show("observed", metrics(np.ones((1, len(groups)), int))[0])
    if min(counts.sum(axis=0)) < 2:
        print("insufficient groups for uncertainty")
        return
    omit = metrics(groups != np.arange(len(tags))[:, None])
    rng = np.random.default_rng(157)
    draws = rng.integers(len(tags), size=(10000, len(tags)))
    mult = np.zeros_like(draws)
    np.add.at(mult, (np.arange(len(draws))[:, None], draws), 1)
    boot = metrics(mult[:, groups])
    print("invalid bootstrap draws", len(draws)-len(boot))
    show("lower", np.percentile(boot, 2.5, axis=0))
    show("upper", np.percentile(boot, 97.5, axis=0))
    show("omit-min", omit.min(axis=0))
    show("omit-max", omit.max(axis=0))


if __name__ == "__main__":
    root, script = map(Path, sys.argv[1:3])
    root.mkdir(exist_ok=True, parents=True)
    one, grid = period(root, script, 1, None)
    two, grid = period(root, script, 2, grid)
    print("development passed")
    if sys.argv[3] == "test":
        three, grid = period(root, script, 3, grid)
        print("columns recall 1 (timing, +MSP, +MPP), recall 3, mean, MSP gain, MPP gain")
        for k in POLICIES:
            compare(one[k]+two[k], three[k], k)
