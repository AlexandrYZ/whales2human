#!/usr/bin/env python3
"""Pins the recordings without copying them, as NOAA's bucket lists them.

    python3 recordings.py OUT        in the folder of work.py, after whole.py. OUT is its folder of results

files.csv: for every deployment that was read one SHA-256 over the lines "path bytes MD5" of all its files, in order of time.
recordings.csv: path, bytes and MD5 of every file with a stretch of the second pass, an hour before to an hour after the calls, or of the third count, 68 minutes before to 72 minutes after its call. All numbers of the page come from these.
"""
import csv, datetime, hashlib, json, pathlib, sys
import whale as w

BEFORE, AFTER = 68 * 60, 72 * 60           # s, third count
clock = lambda s: datetime.datetime.strptime(s, "%Y%m%d_%H%M%S").replace(tzinfo=datetime.timezone.utc).timestamp()


def main(out):
    read, call = {}, {}
    for r in csv.DictReader(open("around.csv")): a, b = r["call"].split("@"); call.setdefault(r["deployment"], []).append(clock(a) + float(b))
    for p in pathlib.Path(out).glob("*.calls.json"): d = json.loads(p.read_text()); read.setdefault(d["deployment"], set()).update(w.stamp(n) for n, _ in d["new"])
    with open("files.csv", "w", newline="") as f, open("recordings.csv", "w", newline="") as g:
        F, G = csv.writer(f, lineterminator="\n"), csv.writer(g, lineterminator="\n"); F.writerow(["deployment", "files", "bytes", "first", "last", "sha256_of_the_list"]); G.writerow(["deployment", "file", "bytes", "md5"])
        for d in [r["deployment"] for r in csv.DictReader(open("deployments.csv"))]:
            L = w.recordings(d); T = [clock(w.stamp(x[0])) for x in L] + [float("inf")]; read.setdefault(d, set()).update(w.stamp(x[0]) for x, a, b in zip(L, T, T[1:]) if any(a < c + AFTER and min(b, a + 4500) > c - BEFORE for c in call.get(d, []))); F.writerow([d, len(L), sum(n for _, n, _ in L), w.stamp(L[0][0]), w.stamp(L[-1][0]), hashlib.sha256("".join(f"{a} {n} {m}\n" for a, n, m in L).encode()).hexdigest()]); mine = [x for x in L if w.stamp(x[0]) in read[d]]; G.writerows((d, *x) for x in mine); print(d, len(L), "files,", len(mine), "of them read around calls,", round(sum(n for _, n, _ in mine) / 1e9), "GB")


if __name__ == "__main__": main(*sys.argv[1:])
