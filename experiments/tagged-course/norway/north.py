"""Which north do the headings use? The angle of a compass runs from -180 to +180 degrees. If a declination D was added, the heading runs from -180 + D to 180 + D.
So the lowest heading that the data report (S300F, Appendix B) draws for a tag tells D. Beside it: the declination of IGRF-14 at the place and day of the tag.

    python3 north.py PDF TABLE   needs pymupdf and ppigrf 2.2.0; TABLE is the output of drawn.py"""
import sys
from datetime import datetime, timezone

import numpy as np

import drawn
import plots


def whose(Z, depth):
    """the tag whose depth in the table fits the drawn depth, if it fits five times better than any other"""
    t, z = depth
    best = {}
    for k in sorted(set(Z["Deploy"]) - {new for new, *_ in drawn.ADD.values()}):
        i = Z["Deploy"] == k
        for day in np.unique(Z["datetime"][i] // 86400):
            u = Z["datetime"][i] - day * 86400
            ok = (u > t[0]) & (u + 60 < t[-1])
            if ok.sum() > 20:
                least = [z[a:b].min() if b - a > 2 else np.nan for a, b in zip(np.searchsorted(t, u[ok]), np.searchsorted(t, u[ok] + 60))]
                best[k] = min(best.get(k, np.inf), np.nanmedian(abs(np.array(least) - Z["depth_min"][i][ok])))
    a, b, *_ = sorted(best, key=best.get) + [None] * 2
    return a if b is None or best[a] * 5 < best[b] else None


if __name__ == "__main__":
    import ppigrf
    import pymupdf
    pdf, table = sys.argv[1:]
    Z, book, low, none = np.load(table), pymupdf.open(pdf), {}, []
    for n in range(1, len(book) + 1):
        text = book[n - 1].get_text()
        if "Pitch" not in text or not (p := plots.page((pdf, n))) or len(p[2]) < 100:
            continue
        tag = drawn.ADD[n][0] if n in drawn.ADD else whose(Z, p[2].T)
        tag = {"sw19_250b": "sw19_250a"}.get(tag, tag)     # the report draws tag a of this whale
        if "Heading" not in text:
            none.append(f"{tag} (page {n})")
        elif tag:
            h = drawn.line(book[n - 1], -100, 100, drawn.GREY)[1]
            low.setdefault(tag, []).append((h.min(), h.max(), n))
    print("the report draws pitch but no heading for:", ", ".join(none))
    print("tag, pages, lowest and highest heading drawn, added, IGRF-14 at the place and day, difference")
    gaps = {}
    for k, v in sorted(low.items()):
        i = Z["Deploy"] == {"sw19_241b": "sw19_241a", "sw19_250a": "sw19_250b"}.get(k, k)
        la, lo = (np.nanmedian(Z[c][i]) for c in ("Lat", "Lon"))
        east, north, _ = ppigrf.igrf(lo, la, 0, datetime.fromtimestamp(Z["datetime"][i][0], timezone.utc).replace(tzinfo=None))
        d = float(np.degrees(np.arctan2(east, north)).squeeze())
        a, b = min(x[0] for x in v), max(x[1] for x in v)
        gaps[k] = a + 180 - d
        print(k, len(v), f"{a:.1f} {b:.1f} {a + 180:+.1f} {d:+.1f} {gaps[k]:+.1f}")
    small = [k for k in gaps if abs(gaps[k]) < 1]
    print(len(gaps), "tags,", len(small), "within 1 degree, largest of these", f"{max(abs(gaps[k]) for k in small):.1f}.", "The others:", ", ".join(f"{k} {g:+.1f}" for k, g in gaps.items() if k not in small))
