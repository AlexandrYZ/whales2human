"""How far can the spacing of the pulses be trusted that whales/*.csv.gz give, and which other peaks are there? See spacings.md

python3 spacings.py tell                      all numbers of the page, from peaks.csv.gz, entrance-lot.csv and the tables here
python3 spacings.py peaks KEPT OUT.csv.gz     peaks.csv.gz from what listen.py kept, a folder for each recorder. No sound is needed
"""

import csv
import gzip
import pathlib
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
ENTRANCE = ("2022", "2023", "2024")  # the recorders in the Northeast Channel, the entrance of the Gulf of Maine
SHORT, LONG = 3.3, 4.3  # ms. T-2310 of @abarsegov trusts nothing under the second
STRONG, LEAD = 12.0, 2.0  # his rule: the best peak from 4.3 to 9 ms is so many times the scatter, and so many times the next one
SAME = 0.1  # ms, his limit for one whale
FAINT = 3  # times the scatter, the faintest peak that is written down
HOURS, AWAY = 3, (-168, -120, 120, 168)  # to other recordings, and as many hours away for chance
APART, NEAR, NEXT = 25, 10, 0.5  # degrees to the next track, degrees by which the bearing may change, hours to the next recording
LARGE, FAST = 5.0, 0.6  # ms, a whale of 12 m, and s from click to click, as in T-4256


# ---------------------------------------------------------------- the peaks


def one(job):
    """All peaks of the mean cepstrum of each whale of the table: spacing in ms, height over the scatter, at how many hydrophones and in how many halves of the clicks it is there"""
    import length
    from scipy.ndimage import median_filter
    from scipy.signal import find_peaks

    import listen
    import tables

    recorder, path = job
    q = length.LAG[length.KEEP] * 1e3
    step, flat = q[1] - q[0], (q > 7) & (q < 11)
    curve = lambda v: v - median_filter(v, int(1.2 / step) | 1)

    def peaks(y, least):
        k, about = find_peaks(y, prominence=least)
        k, high = k[(q[k] >= 1.9) & (q[k] <= 9.3)], about["prominences"][(q[k] >= 1.9) & (q[k] <= 9.3)]
        a, c, bend = y[k - 1], y[k + 1], y[k - 1] - 2 * y[k] + y[k + 1]
        return q[k] + np.divide(0.5 * (a - c), bend, out=np.zeros(len(k)), where=bend < 0) * step, high

    rows, stamp = [], path.name.split(".")[1]
    with np.load(path) as z:
        if not any(k.startswith("pulses") for k in z.files):
            return rows
        whales = tables.alone(listen.whales(z["d"], listen.array(recorder, stamp), len(z["noise"])))
        for i, (*_, clicks) in enumerate(whales):
            share, k = max(((np.isin(clicks, z[k]).sum() / max(len(clicks), len(z[k])), k) for k in z.files if k.startswith("clicks")), default=(0, ""))
            if share < 0.7:  # as tables.py takes them
                continue
            c = z["pulses" + k[6:]].astype(float)
            c = c / np.median(c[..., q > 5], axis=-1, keepdims=True)
            m = curve(c.mean((0, 1)))
            rest = abs(m[flat] - np.median(m[flat]))
            scatter = 1.48 * np.median(rest) or 1.25 * rest.mean()  # some curves are flat over more than half of these lags
            at, high = peaks(m / scatter, FAINT)
            halves, phones = ([peaks(curve(x), 0)[0] for x in v] for v in (c.mean(1), c.mean(0)))
            seen = lambda every, s, near: sum(len(x) > 0 and np.abs(x - s).min() < near for x in every)
            order = np.argsort(-high, kind="stable")
            best = rule(np.column_stack([at, high])[order])
            rows.append([recorder, stamp, i, len(clicks), f"{best:.3f}" if best > 0 else "", " ".join(f"{at[k]:.3f}/{high[k]:.1f}/{seen(phones, at[k], length.PHONES)}/{seen(halves, at[k], length.HALVES)}" for k in order)])
    return rows


def write(kept, out):
    import multiprocessing

    import listen

    out = pathlib.Path(out).resolve()
    if HERE.parents[1] in out.parents:
        raise SystemExit(f"{out} lies in the repository, take a place outside of it")
    found = []
    for name, r in listen.recorders().items():
        if r["samples_per_s"] != "16000":
            continue
        want = set(pd.read_csv(HERE / "whales" / f"{name}.csv.gz", dtype=str).recording)
        jobs = [(name, f) for f in sorted((pathlib.Path(kept) / name).glob("*.npz")) if f.name.split(".")[1] in want]
        with multiprocessing.Pool(listen.JOBS) as pool:
            found += [x for rows in pool.imap(one, jobs, chunksize=10) for x in rows]
        print(name, len(jobs), "recordings", flush=True)
    with open(out, "xb") as f, gzip.GzipFile("", "wb", 9, f, mtime=0) as g:
        text = "\n".join([",".join(["recorder", "recording", "whale", "clicks", "by_2310", "peaks"]), *(",".join(map(str, x)) for x in found), ""])
        g.write(text.encode())
    print(len(found), "whales")


# ---------------------------------------------------------------- what the page says


def table():
    """Every whale of the recorders with 16,000 samples a second, with its peaks. No row of the table is left out"""
    names = [r["recorder"] for r in csv.DictReader((HERE / "recorders.csv").open()) if r["samples_per_s"] == "16000"]
    w = pd.concat([pd.read_csv(HERE / "whales" / f"{n}.csv.gz", dtype=dict(recording=str)).assign(recorder=n) for n in names], ignore_index=True)
    p = pd.read_csv(HERE / "peaks.csv.gz", dtype=dict(recording=str, recorder=str)).drop(columns="clicks")
    w = w.merge(p, on=["recorder", "recording", "whale"], how="left", validate="one_to_one")
    w["peaks"] = [np.array([[float(v) for v in x.split("/")] for x in s.split()]).reshape(-1, 4) if isinstance(s, str) else np.zeros((0, 4)) for s in w.peaks]
    w["t"] = pd.to_datetime(w.recording, format="%Y%m%dT%H%M%SZ").to_numpy().astype("datetime64[s]").astype(float) / 3600
    w["place"] = np.where(w.recorder.isin(ENTRANCE), "Entrance of the Gulf of Maine", np.where(w.recorder.str.startswith("BLE"), "Blake Escarpment", "The seven other places"))
    double = w.recorder.isin(["VAC2018-510", "VAC2019-510"]) & (w.interval >= 1.4) & (w.low >= 0.9)
    day = pd.read_csv(HERE / "days.csv", dtype=str, keep_default_na=False)
    other = set(zip(day.recorder[day.kind == "other"], day.day[day.kind == "other"]))
    w["use"] = ~double & np.array([(r, s[:8]) not in other for r, s in zip(w.recorder, w.recording)])
    w = w.sort_values(["recorder", "recording", "whale"], ignore_index=True)
    w["visit"] = w.recorder + "-" + ((w.t // 24).groupby(w.recorder).diff() > 1).groupby(w.recorder).cumsum().astype(str)
    w["tallest"] = w.peaks.map(tallest)
    return w


def rule(p, strong=STRONG, lead=LEAD):
    """The spacing by the rule of T-2310, or nothing"""
    p = p[(p[:, 0] > LONG) & (p[:, 0] < 9)]
    return p[0, 0] if len(p) and p[0, 1] >= strong and (len(p) < 2 or p[0, 1] >= lead * p[1, 1]) else np.nan


def tallest(p):
    """The tallest peak from 4.3 to 9 ms with six times the scatter, which both halves and three hydrophones show, or nothing"""
    p = p[(p[:, 0] > LONG) & (p[:, 0] < 9) & (p[:, 1] >= 6) & (p[:, 2] >= 3) & (p[:, 3] == 2)]
    return p[0, 0] if len(p) else np.nan


def back(w, column):
    """For each whale the share of the whales of other recordings within three hours that have its spacing, and the same five and seven days away. Every whale has one vote"""
    near, far = np.full(len(w), np.nan), np.full(len(w), np.nan)
    for _, g in w[np.isfinite(w[column])].groupby("recorder"):
        t, s, r = g.t.to_numpy(), g[column].to_numpy(), pd.factorize(g.recording)[0]
        like = np.abs(s[:, None] - s) < SAME
        gap = t - t[:, None]
        k = (np.abs(gap) <= HOURS) & (r[:, None] != r)
        away = [np.abs(gap - h) <= HOURS for h in AWAY]
        with np.errstate(invalid="ignore"):  # a whale without company has no share
            near[g.index] = (like & k).sum(1) / k.sum(1)
            shares = np.array([(like & m).sum(1) / m.sum(1) for m in away])
            far[g.index] = np.nansum(shares, 0) / np.isfinite(shares).sum(0)
    return near, far


def drawn(v, visit, rng, times=2000):
    """95% limits of a mean, whole visits drawn again. A visit is days in a row with whales"""
    rows = [np.flatnonzero(visit == k) for k in np.unique(visit)]
    s, n = np.array([v[k].sum() for k in rows]), np.array([len(k) for k in rows])
    k = rng.integers(0, len(rows), (times, len(rows)))
    return np.percentile(s[k].sum(1) / n[k].sum(1), [2.5, 97.5])


def going_on(w):
    """Pairs of rows: a track alone in its direction, and one alone in the same direction in the next recording. Judged by all tracks of the table"""
    out, off = [], lambda a, b: np.abs((a - b + 180) % 360 - 180)
    for name, g in w.groupby("recorder"):
        every = pd.read_csv(HERE / "recordings" / f"{name}.csv.gz", dtype=dict(recording=str)).recording.sort_values().to_numpy()
        hour = pd.to_datetime(pd.Series(every), format="%Y%m%dT%H%M%SZ").to_numpy().astype("datetime64[s]").astype(float) / 3600
        by = {k: v for k, v in g.groupby("recording")}
        for a, b, gap in zip(every, every[1:], np.diff(hour)):
            if gap > NEXT or a not in by or b not in by:
                continue
            one, two = by[a], by[b]
            for i, x in one.bearing.items():
                o = two.index[off(two.bearing, x) < APART]
                if (off(one.bearing, x) < APART).sum() == 1 and len(o) == 1 and off(two.bearing[o[0]], x) < NEAR and (off(one.bearing, two.bearing[o[0]]) < APART).sum() == 1:
                    out.append((i, o[0]))
    return np.array(out)


def tell():
    w, rng = table(), np.random.default_rng(0)
    print(f"{len(w):,} whales at {w.recorder.nunique()} recorders, {w.pulses.notna().sum():,} with a spacing in the table, {(w.peaks.map(len) > 0).sum():,} with peaks in peaks.csv.gz")
    held = w.pulses.notna() & np.array([len(p) > 0 and np.abs(p[:, 0] - s).min() < 0.006 for p, s in zip(w.peaks, w.pulses)])
    print(f"The spacing of the table is one of the peaks in {held.sum():,}")
    v = w[w.use]
    print(f"Left out below: {(w.pulses.notna() & ~w.use).sum()} spacings of the double clicks of Virginia Canyons and of days marked other")

    print("\nDoes a spacing come back? Of the whales in other recordings within 3 hours, the share within 0.1 ms, and the same 5 and 7 days away. One vote for each whale with company at both times")
    near, far = back(v.reset_index(drop=True), "pulses")
    v = v.reset_index(drop=True).assign(near=near, far=far)
    for place, g in v.groupby("place"):
        for low, high in ((1.9, SHORT), (SHORT, LONG), (LONG, 9.1)):
            k = g[(g.pulses >= low) & (g.pulses < high)]
            b = k.dropna(subset=["near", "far"])
            a, c = (100 * drawn(b[x].to_numpy(), b.visit.to_numpy(), rng) for x in ("near", "far"))
            print(f"  {place}, {low} to {min(high, 9.0)} ms: {len(k):,} whales, {len(b):,} count | {100 * b.near.mean():.1f}% ({a[0]:.1f} to {a[1]:.1f}), 5 and 7 days away {100 * b.far.mean():.1f}% ({c[0]:.1f} to {c[1]:.1f})")

    print("\nThe same track in the next recording? Alone within 25 degrees in both, by all tracks of the table, and the bearing changes by less than 10")
    pairs = going_on(w)
    pairs = pairs[w.use.to_numpy()[pairs].all(1)]
    gulf = pairs[w.recorder.isin(ENTRANCE).to_numpy()[pairs[:, 0]]]
    s, long, t, r = w.pulses.to_numpy(), w.tallest.to_numpy(), w.t.to_numpy(), w.recorder.to_numpy()
    both = np.concatenate([gulf, gulf[:, ::-1]])
    both = both[np.isfinite(s[both]).all(1)]

    def against(title, mine, k):
        x, y = mine[both[k, 0]], s[both[k, 1]]
        ok = np.isfinite(x)
        chance = [np.mean(np.abs(s[m] - a) < SAME) for a, i in zip(x[ok], both[k, 0][ok]) for m in (np.isfinite(s) & (r == r[i]) & (np.abs(t - t[i]) >= 24),)]
        print(f"  {title}: {ok.sum()} of {k.sum()} tracks, alike in {(np.abs(x[ok] - y[ok]) < SAME).sum()}, by chance {np.sum(chance):.1f}")

    short, longer = s[both[:, 0]] < SHORT, s[both[:, 0]] >= LONG
    print(f"  Entrance of the Gulf of Maine, {len(gulf)} pairs. Each of the two tracks is asked in turn, if both have a spacing")
    against("its spacing under 3.3 ms", s, short)
    print(f"    the next one then has {np.median(s[both[short, 1]]):.1f} ms in the middle, and 4.3 ms or more in {(s[both[short, 1]] >= LONG).sum()}")
    against("the same tracks with their tallest peak from 4.3 ms on", long, short)
    against("its spacing 4.3 ms or more", s, longer)
    a, b = (w.by_2310.to_numpy()[gulf[:, k]] for k in (0, 1))
    x, y = (long[gulf[:, k]] for k in (0, 1))
    for title, k in (("both", np.isfinite(a) & np.isfinite(b)), ("one", np.isfinite(a) ^ np.isfinite(b)), ("none", ~np.isfinite(a) & ~np.isfinite(b))):
        k &= np.isfinite(x) & np.isfinite(y)
        print(f"  The tallest peaks from 4.3 ms on, {title} of the two passing the rule of T-2310: {k.sum()} pairs, alike in {(np.abs(x[k] - y[k]) < SAME).sum()}")

    print("\nTracks that show it, one in each of three recordings that follow each other")
    for name, stamps in (("2023", ("20230720T002138Z", "20230720T004138Z", "20230720T010138Z")), ("2024", ("20241111T010124Z", "20241111T012124Z", "20241111T014124Z"))):
        for x in w[(w.recorder == name) & w.recording.isin(stamps)].itertuples():
            print(f"  {name} {x.recording}: bearing {x.bearing:.0f}, spacing of the table {x.pulses}, tallest peak from 4.3 ms on {x.tallest:.2f}")

    print("\nLong spacings at Blake Escarpment")
    g = v[(v.place == "Blake Escarpment") & (v.pulses >= 5)].dropna(subset=["near"])
    for title, k in (("come back", g.near > 0), ("do not", g.near == 0)):
        print(f"  5 ms or more, {title} within 3 hours: {k.sum()} whales, a click every {g.interval[k].median():.2f} s in the middle")
    k = v[(v.place == "Blake Escarpment") & (v.pulses < SHORT)]
    print(f"  under 3.3 ms: {len(k)} whales, a click every {k.interval.median():.2f} s")

    wideband(w)
    fast(w, rng)
    k = w[w.recorder.isin(ENTRANCE)].assign(day=lambda t: t.recording.str[:8]).merge(pd.read_csv(HERE / "days.csv", dtype=str, keep_default_na=False)[["recorder", "day", "kind"]], on=["recorder", "day"])
    k = k[k.kind == "sperm"].groupby(["recorder", "day"]).pulses.agg(["size", lambda v: (v >= SHORT).mean()])
    print(f"\nOf {len(k)} days marked sperm at the entrance {(k.iloc[:, 1] < 0.15).sum()} would lose the mark without the spacings under 3.3 ms, with {k['size'][k.iloc[:, 1] < 0.15].sum()} tracks")
    print("\nBy the rule of T-2310, whales with a spacing: " + ", ".join(f"{place} {g.by_2310.notna().sum():,} of {len(g):,}" for place, g in w.groupby("place")))


def wideband(w):
    """The short spacings of Blake Escarpment against those that @rskvazh read with a single hydrophone at 512 kHz, just before and after the same recordings (T-2222)"""
    r = pd.read_csv(HERE.parent / "adeon-wideband-ipi-days.csv")
    r = r[(r.site == "ble") & (r[["bef_z_joint_h", "aft_z_joint_h"]] >= 4.5).all(axis=1) & ((r.bef_ipi_ms - r.aft_ipi_ms).abs() <= 0.15) & (r[["bef_ipi_ms", "aft_ipi_ms"]].mean(axis=1) < SHORT)]
    mine = {k: g.pulses.dropna().to_numpy() for k, g in w[w.recorder.isin(["BLE2018-384", "BLE2019-705"])].groupby("recording")}
    r = r[[x.split(".")[1] in mine for x in r.primary_recording]]
    same = [any(abs(s - a) <= 0.15 and abs(s - b) <= 0.15 for s in mine[x.split(".")[1]]) for x, a, b in zip(r.primary_recording, r.bef_ipi_ms, r.aft_ipi_ms)]
    print(f"\nBlake Escarpment, recordings with one short spacing in T-2222 before and after: {len(r)}. A whale with it, within 0.15 ms, in the table: {sum(same)}")


def fast(w, rng):
    """The second planned test of T-4256 at the entrance: one whale a day by lot, size and pace from the same blocks of clicks. Are most of the fast ones 12 m or longer?"""
    lot = pd.read_csv(HERE / "entrance-lot.csv", dtype=dict(recorder=str, recording=str)).dropna(subset=["blocks_ms"])
    lot = lot[lot.pace <= FAST].reset_index(drop=True)
    near = []
    for x in lot.itertuples():
        g = w[(w.recorder == x.recorder) & (w.recording == x.recording)]
        off = np.abs((g.bearing - x.bearing + 180) % 360 - 180)
        near.append(g.tallest[off.idxmin()] if off.min() < 3 else np.nan)
    lot["tallest"], lot["week"] = near, lot.recorder + pd.Series([str(pd.Timestamp(x[:8]).toordinal() // 7) for x in lot.recording])
    short = lot.blocks_ms < LONG
    print(f"\nFast whales at the entrance, one a day by lot (T-4256): {len(lot)}, of 12 m or longer {(lot.blocks_ms >= LARGE).sum()}")
    print(f"  {short.sum()} have a spacing under 4.3 ms. Their tallest peaks from 4.3 ms on: {', '.join(f'{x:.1f}' for x in sorted(lot.tallest[short]))} ms")
    for title, large, k in (
        ("as published", lot.blocks_ms >= LARGE, lot.blocks_ms > 0),
        ("without those under 4.3 ms", lot.blocks_ms >= LARGE, ~short),
        ("those under 4.3 ms by their tallest peak from 4.3 ms on", lot.blocks_ms.where(~short, lot.tallest) >= LARGE, lot.blocks_ms > 0),
    ):
        a = 100 * drawn(large[k].to_numpy(float), lot.week[k].to_numpy(), rng, 10000)
        print(f"  {title}: {large[k].sum()} of {k.sum()}, {100 * large[k].mean():.0f}% ({a[0]:.0f} to {a[1]:.0f})")


if __name__ == "__main__":
    step, *rest = sys.argv[1:] or [""]
    if step == "tell" and not rest:
        tell()
    elif step == "peaks" and len(rest) == 2:
        write(*rest)
    else:
        sys.exit(__doc__)
