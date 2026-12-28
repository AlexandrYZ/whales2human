"""Where do the clicks stand in the sound, at the hour of the label or at the hour of the table?

  python3 clicks.py LABELS TABLES      reads some 100 MB from NOAA's open archive. Needs ffmpeg

For each of the five kinds whose column slipped off Hawaii Island: the five moved hours with the most clicks in the label files, as far as the archive has the sound of both times. In each of them the ten seconds with
the most clicks. A click counts as found if within 0.2 ms of its time the sound has a sharper corner (second difference) than at 95 of 100 places 1 to 49 ms before and after. By chance that is one click in twenty."""

import bisect
import datetime as dt
import functools
import sys
import numpy as np
import pandas as pd
from columns import CLASS, columns
from hawaii import KINDS
from labels import archive, far, files
from sound import files as recordings, head, piece

EPOCH, EACH = dt.datetime(1970, 1, 1), 5
recordings, head = functools.cache(recordings), functools.cache(head)


def clicks(f, hour):
    """the seconds of the clicks that the label file has in this hour, universal time"""
    k = np.flatnonzero(hours(f) == hour)
    return np.sort((np.concatenate([f[f["clickTimes"][0, i]][:].ravel() for i in k]) - 719529) * 86400)


def hours(f):
    return (pd.Timestamp("1970-01-01") + pd.to_timedelta(f["tInt"][0] - 719529, unit="D")).round("s").floor("h")


def sound(name, when):
    """the ten seconds of the archive around a time, or None if the recorder has none"""
    f = recordings(name)
    k = bisect.bisect_right([a for a, _ in f], when + dt.timedelta(seconds=1)) - 1
    if k < 0:
        return None
    h = head(f[k][1])
    before = [b for b in h["blocks"] if b[1] <= when]
    if not before or (when - before[-1][1]).total_seconds() > 75 or before[-1][0] + (when - before[-1][1]).total_seconds() * h["rate"] >= h["n"]:
        return None
    return *piece(h, int(before[-1][0] + (when - before[-1][1]).total_seconds() * h["rate"]))[:2], h["rate"]


def found(c, x, first, rate):
    """of the clicks at seconds c that fall into the piece: how many, and how many are found"""
    at = np.rint((c - (first - EPOCH).total_seconds()) * rate).astype(int)
    edge = int(0.05 * rate)
    at = at[(at > edge) & (at < len(x) - edge)]
    sharp, near = np.abs(np.diff(x, n=2)), np.arange(-int(0.0002 * rate), int(0.0002 * rate) + 1)
    peak = np.array([sharp[at[:, None] + near + int(k * rate / 1000)].max(1) for k in range(-49, 50)])
    return len(at), int((peak[49] > np.quantile(np.delete(peak, 49, 0), 0.95, axis=0)).sum())


def main(folder, tables):
    have, online = files(folder), archive()
    for site, kind, t, r, v, right, (source, to), none in columns(folder, tables):
        if site != "Hawaii" or not none:
            continue
        name = {i: f"H{n:02d}" for n, k in r.items() for i in k}
        open_ = functools.cache(lambda n: far(*online[have[n, CLASS[kind]].name]))
        jobs, total, done = [], np.zeros((2, 2), int), 0
        for n in sorted({name[a] for a, b in zip(source, to) if right[a] and a != b}):
            many = pd.Series(open_(n)["nSpec"][0]).groupby(hours(open_(n))).sum()
            jobs += [(many[t.t[a]], a, b) for a, b in zip(source, to) if right[a] and a != b and name[a] == n]
        for _, a, b in sorted(jobs, key=lambda j: -j[0]):
            c = clicks(open_(name[a]), t.t[a])
            begin = c[np.argmax(np.searchsorted(c, c + 10) - np.arange(len(c)))]
            shift = (t.t[b] - t.t[a]).total_seconds()
            got = [sound(name[i], EPOCH + dt.timedelta(seconds=begin + s)) for i, s in ((a, 0), (b, shift))]
            if None in got:
                continue
            z = [found(c + s, *g) for g, s in zip(got, (0, shift))]
            total += z
            print(
                f"   {name[a]} label {t.t[a]:%Y-%m-%d %H} h, table {t.t[b]:%Y-%m-%d %H} h ({name[b]}): found {z[0][1]} of {z[0][0]} clicks at the time of the label, {z[1][1]} of {z[1][0]} at that of the table",
                flush=True,
            )
            done += 1
            if done == EACH:
                break
        print(
            f"{KINDS[kind]}: {total[0][1]} of {total[0][0]} ({total[0][1] / max(total[0][0], 1):.0%}) at the time of the label, {total[1][1]} of {total[1][0]} ({total[1][1] / max(total[1][0], 1):.0%}) at that of the table",
            flush=True,
        )


if __name__ == "__main__":
    main(*sys.argv[1:3])
