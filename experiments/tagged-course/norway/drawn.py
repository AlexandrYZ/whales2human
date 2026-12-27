"""Heading, pitch and depth of sw19_241b by minutes from the drawing in Appendix B of the 3S3 data report (S300F). The tables have no heading of this tag.

    python3 drawn.py PDF TABLE OUT   needs pymupdf; TABLE is the output of table.py, OUT the same table with the tag added
PDF: SHA-256 2cfbbfaf3ab2542139d7bcd93977c110463ae1442be606290e8c674a20178c19. The reading is tried on the pages of tags that are in the table, each against its own rows."""
import hashlib
import re
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "buzz-marks"))
import plots  # noqa: E402

HASH = "2cfbbfaf3ab2542139d7bcd93977c110463ae1442be606290e8c674a20178c19"
PAGES = {184: ("sw19_241a", "2019-08-29"), 220: ("sw19_244a", "2019-09-02"), 300: ("sw19_255b", "2019-09-12"), 313: ("sw19_255c", "2019-09-12"),
         320: ("sw19_255d", "2019-09-12"), 333: ("sw19_259b", "2019-09-16"), 197: ("sw19_241b", "2019-08-29")}
GREY, BLACK = 0.6, 0.0                          # colours of heading and pitch


def line(p, low, high, colour):
    """the line of that colour in the panel whose axis has the labels low and high: seconds after midnight, value"""
    words = [((a + c) / 2, (b + d) / 2, t) for a, b, c, d, t, *_ in p.get_text("words")]
    clock = sorted(w for w in words if re.fullmatch(r"\d\d:\d\d", w[2]))
    sec = np.array([int(t[:2]) * 3600 + int(t[3:]) * 60 for *_, t in clock])
    sec += 86400 * np.r_[0, np.cumsum(np.diff(sec) < 0)]
    kx = np.polyfit([x for x, *_ in clock], sec, 1)
    drawn = p.get_drawings()
    grid = sorted({g["rect"].y0 for g in drawn if g["type"] == "s" and g["rect"].height < .1 and g["rect"].width > p.rect.width / 2})
    first = next(y for x, y, t in words if t == str(low) and x < clock[0][0])
    at = [plots.near(min((y for x, y, t in words if t == str(v) and x < clock[0][0]), key=lambda y: abs(y - first)), grid) for v in (low, high)]
    room = abs(at[0] - at[1]) * .45 if colour == GREY else 1
    pts = {(q.x, q.y) for g in drawn if g["type"] == "s" and g["color"] and abs(g["color"][0] - colour) < .02 and len(g["items"]) > 1 and min(at) - room <= g["rect"].y0 and g["rect"].y1 <= max(at) + room
           for i in g["items"] if i[0] == "l" for q in i[1:3]}
    pts = np.array(sorted(pts))
    return np.polyval(kx, pts[:, 0]), low + (pts[:, 1] - at[0]) / (at[1] - at[0]) * (high - low)


def minutes(p, path, n, starts):
    """per minute from `starts` (seconds after midnight): mean heading, mean pitch, least and first depth"""
    (th, h), (tq, q), (tz, z) = line(p, -100, 100, GREY), line(p, -90, 90, BLACK), plots.page((path, n))[2].T
    out = []
    for s in starts:
        a, b, c = (th >= s) & (th < s + 60), (tq >= s) & (tq < s + 60), (tz >= s) & (tz < s + 60)
        out.append([np.angle(np.exp(1j * np.radians(h[a])).mean()), np.radians(q[b]).mean(), z[c].min(), z[c][0]] if min(a.sum(), b.sum()) >= 10 and c.sum() >= 3 else [np.nan] * 4)
    return np.array(out)


if __name__ == "__main__":
    import pymupdf
    pdf, table, out = sys.argv[1:]
    assert hashlib.sha256(open(pdf, "rb").read()).hexdigest() == HASH, "another version of the file"
    Z, book = dict(np.load(table)), pymupdf.open(pdf)
    for n, (tag, day) in PAGES.items():
        i, zero = Z["Deploy"] == ("sw19_241a" if tag == "sw19_241b" else tag), np.datetime64(day, "s").astype(float)
        m = minutes(book[n - 1], pdf, n, Z["datetime"][i] - zero)
        ok = np.isfinite(m[:, 0])
        if tag != "sw19_241b":
            turn = np.degrees(abs(np.angle(np.exp(1j * (m[ok, 0] - Z["head_mean"][i][ok])))))
            print(f"page {n} {tag}: {ok.sum()} minutes. Heading off by {np.median(turn):.1f} degrees (median), {np.quantile(turn, .9):.1f} (90%), pitch by "
                  f"{np.median(np.degrees(abs(m[ok, 1] - Z['pitch_mean'][i][ok]))):.1f}, least depth by {np.median(abs(m[ok, 2] - Z['depth_min'][i][ok])):.1f} m")
            continue
        k = ok.sum()
        new = {c: v[i][ok] for c, v in Z.items()}
        new |= dict(Deploy=np.full(k, tag), head_mean=m[ok, 0], pitch_mean=m[ok, 1], depth_min=m[ok, 2], depth_mean=np.full(k, np.nan), depth_max=np.full(k, np.nan),
                    tagstart_str=np.full(k, "29-Aug-2019 09:43:14"), tagon=np.zeros(k), Lat=np.full(k, np.nan), Lon=np.full(k, np.nan), Vis_lat=np.full(k, np.nan), Vis_lon=np.full(k, np.nan))
        for c in Z:
            Z[c] = np.concatenate([Z[c], new[c]])
        print(f"page {n} {tag}: {k} minutes added")
    np.savez(out, **Z)
