"""Is a whale heard as well in autumn as in spring? Trains of clicks of 2024 laid into other files, before anything else is done with them

python3 pilot.py plants RAW2024          plants.csv: eight loud trains of the spring of 2024, from the files of T-1778, each of another day
python3 pilot.py lay RAW2024 RAW OUT     into each file of pilot.csv two trains at four levels, one at a time: OUT/*.csv. Run it again after a break
python3 pilot.py tell OUT                how many are found again, by season and level. Shows nothing of the whales that are in the files themselves

RAW2024 holds DATE T TIME-105.mseed as ../oregon-lengths/whales.py fetches them, RAW the files of fetch.py. Needs obspy, numpy, scipy, pandas, numba
"""

import io
import pathlib
import sys

import numpy as np
import pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "oregon-pair"))
import pair as p  # noqa: E402
from fetch import pinned, same  # noqa: E402

FS = p.FS
BEFORE, AFTER, EDGE = int(0.002 * FS), int(0.020 * FS), int(0.001 * FS)  # samples kept around a click
LONG, LEAST = 60, 20  # seconds and clicks of a train that is laid in
LEVELS = (50, 54, 58, 62)  # dB of a count: the loudest 0.27 ms of the median click at 3 to 8 kHz
WHOLE = 290  # s, shorter files are not used
LIST = "pilot"  # winter.py takes another list and other pairs
PAIRS = (("2016 autumn", "2017 spring"), ("2021 autumn", "2022 spring"), ("2022 autumn", "2023 spring"))


def read(path):
    """Samples of a file as T-1778 reads them, and what is odd about it"""
    import obspy

    parts = list(obspy.read(io.BytesIO(path.read_bytes())))
    x = np.concatenate([q.data for q in parts]).astype("f4")  # in the order of the file, as there
    gaps = [b.stats.starttime - a.stats.endtime - 1 / FS for a, b in zip(parts, parts[1:])]
    odd = dict(rate=parts[0].stats.sampling_rate, seconds=round(len(x) / FS, 2), gaps=sum(g > 0.02 for g in gaps), gap_s=round(sum(g for g in gaps if g > 0.02), 2), back=sum(g < -0.02 for g in gaps), clipped=int((np.abs(x) >= 0.999 * 2**23).sum()))
    return even(x - np.median(x)), odd


def even(x):
    """A length for which the Fourier transform is fast. A file within 10 ms of 300 s is cut or filled with silence to 300 s, any other one loses less than a second at its end"""
    n = 300 * FS
    if abs(len(x) - n) < 0.01 * FS:
        return np.pad(x, (0, max(n - len(x), 0)))[:n]
    n, left = len(x) + 1, 0
    while left != 1:
        n, left = n - 1, n - 1
        for f in (2, 3, 5, 7, 11):
            while left % f == 0:
                left //= f
    return x[:n]


def loud(w):
    """Level of each cut-out click at 3 to 8 kHz, dB of a count"""
    f = np.fft.rfftfreq(w.shape[-1], 1 / FS)
    z = np.zeros((*w.shape[:-1], w.shape[-1]), "c8")
    z[..., : len(f)] = np.fft.rfft(w * np.hanning(w.shape[-1]) ** 0.1) * 2 * ((f >= 3000) & (f <= 8000))
    e = np.abs(np.fft.ifft(z))
    return 20 * np.log10(np.apply_along_axis(lambda v: np.convolve(v, np.ones(17) / 17, "same").max(), -1, e) + 1e-9)


def floor(x):
    """Median level of the first minute, in the same measure"""
    n = 60 * FS // 4096 * 4096
    w = np.fft.rfft(x[:n].reshape(-1, 4096) * np.hanning(4096))
    f = np.fft.rfftfreq(4096, 1 / FS)
    z = np.zeros((len(w), 4096), "c8")
    z[:, : len(f)] = w * 2 * ((f >= 3000) & (f <= 8000))
    e = np.abs(np.fft.ifft(z))[:, 1024:3072] / np.hanning(4096)[1024:3072]
    return 20 * np.log10(np.median(e))


def trains(x):
    """The trains of T-1778 on one hydrophone, best first: click times and "whale", or why it is none; and whether the station knocks"""
    t, level, _, ping = p.hear(x)
    spec = p.spectra(x, t)
    t, level = t.astype("f4").astype(float), level.astype("f4").astype(float)
    out = [(t[k], "after five better ones" if n >= 5 else "weak" if s < p.ONE else "whale" if p.whale(t[k], spec[k]) else "unlike a whale") for n, (s, k) in enumerate(p.chains(t, level, price=8.0, most=8))]
    heard, knocks = p.lone(t, level, spec, len(x) / FS)
    assert heard == any(why == "whale" for _, why in out)
    return out, knocks, len(t), ping


def cut(x, t):
    k = (t * FS).astype(int)
    k = k[(k > BEFORE) & (k < len(x) - AFTER)]
    fade = np.ones(BEFORE + AFTER, "f4")
    fade[:EDGE] = np.sin(np.linspace(0, np.pi / 2, EDGE)) ** 2
    fade[-EDGE:] = fade[:EDGE][::-1]
    return x[k[:, None] + np.arange(-BEFORE, AFTER)] * fade, k


def plants(raw):
    rows = []
    for path in sorted(raw.glob("2024-0[456]-*-105.mseed")):
        x, _ = read(path)
        for t in (t for t, why in trains(x)[0] if why == "whale"):
            t = t[t < t[0] + LONG]
            if len(t) < LEAST:
                continue
            w, k = cut(x, t)
            rows.append((path.name[:10], path.name[11:13] + ":" + path.name[13:15], len(k), round(k[-1] / FS - k[0] / FS, 1), round(np.median(loud(w)) - floor(x), 1), " ".join(str(v) for v in k)))
        print(path.name, len(rows), flush=True)
    q = pd.DataFrame(rows, columns=["date", "time", "clicks", "seconds", "over_noise_db", "samples"]).sort_values("over_noise_db", ascending=False).drop_duplicates("date")
    q.head(8).to_csv(HERE / "plants.csv", index=False)
    print(q.drop(columns="samples").head(20).to_string())


def sources(raw):
    """The eight trains as cut-out clicks at a median level of 0 dB, and their samples from the first one on"""
    out = []
    for r in pd.read_csv(HERE / "plants.csv").itertuples():
        x, _ = read(raw / f"{r.date}T{r.time.replace(':', '')}-105.mseed")
        k = np.array(r.samples.split(), int)
        w, same = cut(x, (k + 0.5) / FS)
        assert (same == k).all()
        out.append((w / 10 ** (np.median(loud(w)) / 20), k - k[0]))
    return out


def laid(x, clicks, at, start, level):
    y = x.copy()
    for w, k in zip(clicks * 10 ** (level / 20), at + start):
        y[k - BEFORE : k + AFTER] += w
    return y


def found(y, times):
    """What becomes of the train that was laid in: "whale", why it is none, or "no train". It is ours if ten clicks or more and 70% of the train
    lie in the pieces that were laid in, from 2 ms before a click to 20 ms after it: a train can also follow an echo in them. And does the station knock?"""
    out, knocks, _, _ = trains(y)
    inside = lambda t: ((t[:, None] >= times - BEFORE / FS) & (t[:, None] < times + AFTER / FS)).any(1)  # noqa: E731
    mine = [why for t, why in out if (m := inside(t)).sum() >= 10 and m.mean() >= 0.7]
    return "whale" if "whale" in mine else mine[0] if mine else "no train", knocks


def planned():
    """What has to be laid in: two trains at four levels into each file of pilot.csv, the same ones into the i-th file of every season"""
    q = pd.read_csv(HERE / f"{LIST}.csv")
    q["i"] = 2 * q.groupby(["season", "hours"]).cumcount() + (q.hours == "others")  # so each train comes three times in each season and band of hours
    assert len(q) == 144 and (q.groupby("season").size() == 24).all() and not q.duplicated("date").any()
    return q, [(r.season, r.date, r.i, (r.i + 3 * j) % 8, level) for r in q.itertuples() for j in range(2) for level in LEVELS]


def lay(raw24, raw, out):
    out.mkdir(parents=True, exist_ok=True)
    source, q, pins = sources(raw24), planned()[0], pinned(HERE / f"{LIST}.csv")
    for r in q.sort_values(["i", "season"]).itertuples():
        path = out / f"{r.date}.csv"
        if path.exists():
            continue
        x, odd = read(same(raw / r.file.replace(":", ""), pins[r.file]))
        _, knocks, clicks, ping = trains(x)
        odd |= dict(noise_db=round(float(p.noise(x)), 1), floor_db=round(float(floor(x)), 1), clicks=clicks, ping_s=round(ping[0], 4) if ping else np.nan, knocks=int(knocks))
        rows = []
        for j in range(2):
            n = (r.i + 3 * j) % 8
            w, at = source[n]
            start = int(np.random.default_rng([r.i, j]).uniform(1, WHOLE - 1 - at[-1] / FS) * FS)  # the same in every season
            for level in LEVELS:
                why, b = found(laid(x, w, at, start, level), (at + start) / FS) if odd["seconds"] >= WHOLE else ("short file", 0)
                rows.append(dict(season=r.season, hours=r.hours, date=r.date, i=r.i, plant=n, level=level, found=int(why == "whale"), why=why, dropped=int(b)) | odd)
        pd.DataFrame(rows).to_csv(path.with_suffix(".part"), index=False)
        path.with_suffix(".part").rename(path)
        print(r.i, r.season, flush=True)


def laid_in():
    """The trains of pilot-plants.csv. Stops if one is missing, stands there twice or has no answer"""
    q = pd.read_csv(HERE / f"{LIST}-plants.csv")
    assert sorted(zip(q.season, q.date, q.i, q.plant, q.level)) == sorted(planned()[1]), "not every train is there once"
    assert q.found.isin([0, 1]).all() and q.dropped.isin([0, 1]).all() and np.isfinite(q.seconds).all() and (q.groupby("date").seconds.nunique() == 1).all()
    return q.assign(whole=q.seconds >= WHOLE, good=q.found * (1 - q.dropped))


def usable(pairs, show=print):
    """The pairs of seasons that pass: 22 whole files of 24 or more in each, half of the loudest trains found or more in each, and in autumn 0.8 times as many of all trains found as in spring or more"""
    q, out = laid_in(), []
    top = q[q.whole & (q.level == max(LEVELS))].groupby("season").good.mean()
    for pair in pairs:
        (a, n, na), (b, m, nb) = ((int(g.good[g.whole].sum()), int(g.whole.sum()), g.date[g.whole].nunique()) for g in (q[q.season == s] for s in pair))
        ok = na >= 22 and nb >= 22 and top[pair[0]] >= 0.5 and top[pair[1]] >= 0.5 and 5 * a * m >= 4 * b * n
        show(f"{pair[0]}: {a} of {n} trains found in {na} whole files. {pair[1]}: {b} of {m} in {nb}. Of the loudest {top[pair[0]]:.0%} and {top[pair[1]]:.0%}. {'passes' if ok else 'DOES NOT PASS'}")
        out += [pair] if ok else []
    return out


def handicap(low, high):
    """How much worse does the station hear in the first season of a pair? The smallest share, first over second, of the trains found: all together, and at each level at which the second finds half or more.
    At most 1. low and high: found, a row for each file and a column for each level"""
    if min(len(low), len(high)) < 22 or min(low[:, -1].mean(), high[:, -1].mean()) < 0.5:
        return np.nan
    x, y = low.mean(0), high.mean(0)
    return min([1, x.mean() / y.mean()] + [a / b for a, b in zip(x, y) if b >= 0.5])


def ears(show=print):
    """The shares of the second season of a pair are taken times this, as if they had been heard with the ears of the first"""
    q, out = laid_in(), {}
    for a, b in PAIRS:
        x, y = (q[q.whole & (q.season == s)].pivot_table(index="date", columns="level", values="good") for s in (a, b))
        out[b] = handicap(x.to_numpy(), y.to_numpy())
        show(
            f"{a}, {len(x)} whole files, and {b}, {len(y)}: percent of the trains found at {', '.join(map(str, x.columns))} dB {(100 * x.mean()).round().astype(int).tolist()} and {(100 * y.mean()).round().astype(int).tolist()}. The shares of {b} are taken times {out[b]:.2f}"
        )
    return out


def tell(out):
    pd.concat([pd.read_csv(out / f"{d}.csv") for d in planned()[0].date], ignore_index=True).to_csv(HERE / f"{LIST}-plants.csv", index=False)
    q = laid_in()
    f = q.drop_duplicates("date")
    print(
        f.groupby("season")
        .agg(
            files=("date", "size"),
            whole=("whole", "sum"),
            gaps=("gaps", "sum"),
            clipped=("clipped", lambda v: (v > 0).sum()),
            noise=("noise_db", "median"),
            floor=("floor_db", "median"),
            clicks=("clicks", "median"),
            ping=("ping_s", "median"),
            without_ping=("ping_s", lambda v: v.isna().sum()),
            knocks=("knocks", "sum"),
        )
        .to_string()
    )
    w = q[q.whole]
    print("what became of the trains:")
    print(w.assign(why=w.why.where(w.good == 1, w.why.where(w.found == 0, "whale, but the station knocks"))).pivot_table(index="season", columns="why", values="good", aggfunc="size", fill_value=0).to_string())
    print("where the station knocks before anything is laid in, files:", w[w.knocks == 1].groupby("season").date.nunique().to_dict(), "; knocking only with the train, trains:", w[(w.knocks == 0) & (w.dropped == 1)].groupby("season").size().to_dict())
    print("percent of the trains found, by level:")
    print((100 * w.pivot_table(index="season", columns="level", values="good")).round(0).assign(all=(100 * w.groupby("season").good.mean()).round(1)).to_string())
    usable(PAIRS)
    r = np.random.default_rng(144)
    for a, b in PAIRS:
        x, y = (w[w.season == s].groupby("i").good.mean().to_numpy() for s in (a, b))
        many = [r.choice(x, len(x)).mean() / r.choice(y, len(y)).mean() for _ in range(9999)]
        print(f"{a} / {b}: {x.mean() / y.mean():.2f} ({np.percentile(many, 2.5):.2f} to {np.percentile(many, 97.5):.2f})")


if __name__ == "__main__":
    {"plants": plants, "lay": lay, "tell": tell}[sys.argv[1]](*map(pathlib.Path, sys.argv[2:]))
