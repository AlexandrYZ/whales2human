"""Fetches the files of slots.csv, pilot.csv or another list from OOI and writes their size and SHA-256

python3 fetch.py LIST.csv RAW [CONNECTIONS]     LIST-inputs.csv. Run it again after a break, files that are there stay
"""

import hashlib
import pathlib
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

ROOT = "https://rawdata.oceanobservatories.org/files/CE04OSBP/LJ01C/HYDBBA105/"


def fetch(raw, date, file):
    """Path of the file on the disk. A file that is cut off is asked for again"""
    path = raw / file.replace(":", "")
    for k in range(8):
        if path.exists():
            return path
        try:
            with urllib.request.urlopen(ROOT + date.replace("-", "/") + "/" + file, timeout=120) as f:
                data = f.read()
                if len(data) != int(f.headers["Content-Length"]):
                    raise OSError("cut off")
            part = path.with_suffix(".part")
            part.write_bytes(data)
            part.rename(path)
            return path
        except urllib.error.HTTPError as e:
            if e.code == 404:
                raise
        except OSError:
            pass
        time.sleep(2**k)
    raise SystemExit(f"{file} does not come")


def pinned(name):
    """{file: SHA-256} as they were fetched"""
    return pd.read_csv(name.with_name(name.stem + "-inputs.csv")).set_index("file").sha256.to_dict()


def same(path, sha256):
    if hashlib.sha256(path.read_bytes()).hexdigest() != sha256:
        raise SystemExit(f"{path.name} is not the file that was fetched first")
    return path


def main(name, raw, connections=5):
    q = pd.read_csv(name)
    raw.mkdir(parents=True, exist_ok=True)

    def one(r):
        data = fetch(raw, r.date, r.file).read_bytes()
        return r.file, len(data), hashlib.sha256(data).hexdigest()

    with ThreadPoolExecutor(connections) as pool:
        got = []
        for x in pool.map(one, q.itertuples()):
            got.append(x)
            if len(got) % 20 == 0:
                print(time.strftime("%H:%M:%S", time.gmtime()), len(got), "of", len(q), flush=True)
    pd.DataFrame(got, columns=["file", "bytes", "sha256"]).to_csv(name.with_name(name.stem + "-inputs.csv"), index=False)
    print(len(got), "files", sum(x[1] for x in got) / 1e9, "GB")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), *map(int, sys.argv[3:]))
