"""Both detectors over whole days of the open sound of MARS

    python3 scan.py DAYS.txt OUT [WORKERS] [MB_A_SECOND]

OUT/DAY.npz holds the finds and the noise of both. It shows no counts. Stopped and started again it goes on with the days that are missing.
"""

import pathlib
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import Pool

import numpy as np

import detector as d

URL = "https://pacific-sound-16khz.s3.us-west-2.amazonaws.com/{0}/{1}/MARS-{0}{1}{2}T000000Z-16kHz.wav"
PIECE = 3 * 4_000_000  # bytes, whole samples of 24 bits
STREAMS = 12


def fetch(url, a, z):
    for wait in (2, 5, 15, 60, 300, 900, 0):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"Range": f"bytes={a}-{z}"}), timeout=120).read()
            if len(r) == z - a + 1:
                return r
        except OSError:
            pass
        time.sleep(wait)
    raise RuntimeError(f"no sound: {url} {a}")


def where(head):
    """First byte and number of bytes of the sound in a WAV file. The word "data" stands in its comment too"""
    at = 12
    while head[at : at + 4] != b"data":
        if head[at : at + 4] == b"fmt ":
            assert head[at + 8 : at + 24] == bytes.fromhex("01000100803e000080bb000003001800")  # one channel, 16,000 a second, 24 bits
        at += 8 + int.from_bytes(head[at + 4 : at + 8], "little")
    return at + 8, int.from_bytes(head[at + 4 : at + 8], "little")


def samples(raw):
    b = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(np.int32)
    return ((b[:, 0] | b[:, 1] << 8 | b[:, 2] << 16) ^ 0x800000) - 0x800000


def pace():
    """MB a second for one worker. By day no more than 15 for all: somebody lives behind this line"""
    return (RATE if time.localtime().tm_hour in (23, 0, 1, 2, 3, 4, 5, 6, 7) else min(RATE, 15)) / WORKERS


def one(day):
    out = OUT / f"{day}.npz"
    if out.exists():
        return day
    url = URL.format(*day.split("-"))
    at, size = where(fetch(url, 0, 4095))
    ears = {"NEW": d.Detector(d.NEW), "OLD": d.Detector(d.OLD)}
    todo, ahead, began, got = list(range(at, at + size, PIECE)), [], time.time(), 0
    with ThreadPoolExecutor(STREAMS) as pool:
        while todo or ahead:
            while todo and len(ahead) < STREAMS:
                a = todo.pop(0)
                ahead.append(pool.submit(fetch, url, a, min(a + PIECE, at + size) - 1))
            raw = ahead.pop(0).result()
            got += len(raw)
            x = samples(raw)
            for ear in ears.values():
                ear.push(x)
            time.sleep(max(0, got / 1e6 / pace() - (time.time() - began)))
    keep = {}
    for k, ear in ears.items():
        start, length, noise = ear.end()
        keep |= {f"{k}_start": start.astype(np.int32), f"{k}_length": length.astype(np.int8), f"{k}_noise": (10 * np.log10(np.maximum(noise, 1e-3))).astype(np.float32)}
    half = OUT / f"{day}.half.npz"
    np.savez_compressed(half, **keep)
    half.rename(out)
    return day


if __name__ == "__main__":
    DAYS, OUT = pathlib.Path(sys.argv[1]).read_text().split(), pathlib.Path(sys.argv[2])
    WORKERS, RATE = int(sys.argv[3]) if len(sys.argv) > 3 else 4, float(sys.argv[4]) if len(sys.argv) > 4 else 30
    OUT.mkdir(exist_ok=True)
    left = [day for day in DAYS if not (OUT / f"{day}.npz").exists()]
    with Pool(WORKERS) as pool:
        for i, day in enumerate(pool.imap_unordered(one, left), len(DAYS) - len(left) + 1):
            print(time.strftime("%d %b %H:%M", time.gmtime()), i, "of", len(DAYS), day, flush=True)
