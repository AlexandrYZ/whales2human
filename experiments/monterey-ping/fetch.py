"""Cache only the selected minute per file, outside the repository."""
import hashlib
import struct
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
MINUTE = 60 * 256000 * 3


def read_range(url, start, length):
    span = f"{start}-{start + length - 1}"
    for attempt in range(4):
        try:
            with urlopen(Request(url, headers={"Range": "bytes=" + span}), timeout=90) as r:
                if r.status != 206 or not r.headers["Content-Range"].startswith(f"bytes {span}/"):
                    raise ValueError(f"wrong byte range for {url}")
                data = r.read()
                if len(data) == length:
                    return data
                raise OSError("short read")
        except OSError:
            if attempt == 3:
                raise
            time.sleep(2**attempt)


def fetch(item):
    day, key = item
    url = f"https://pacific-sound-256khz-{day[:4]}.s3.us-west-2.amazonaws.com/{key}"
    header = read_range(url, 0, 65536)
    pos, fmt = 12, None
    while header[pos:pos+4] != b"data":
        name, size = struct.unpack_from("<4sI", header, pos)
        if name == b"fmt ":
            fmt = struct.unpack_from("<HHIIHH", header, pos + 8)
        pos += 8 + size + size % 2
    if fmt != (1, 1, 256000, 768000, 3, 24) or struct.unpack_from("<I", header, pos+4)[0] < 2 * MINUTE:
        raise ValueError((key, fmt))
    path = folder / (day + ".pcm")
    if not path.exists():
        path.write_bytes(read_range(url, pos + 8 + MINUTE, MINUTE))
    print(day, pos + 8 + MINUTE, hashlib.sha256(path.read_bytes()).hexdigest(), flush=True)


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(5) as pool:
        list(pool.map(fetch, (line.split() for line in (HERE / "dates.txt").read_text().splitlines()
                              if line.endswith(".wav"))))
