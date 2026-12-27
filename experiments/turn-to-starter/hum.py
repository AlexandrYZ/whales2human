"""How often does the hum of BLE2018-384 occur? 72 recordings that begin in minute 46 of an hour, spread evenly over the deployment, and one hour in full on four days. Reads the public archive, some 1.4 GB, keeps nothing.

    python3 hum.py OUT.csv JOBS"""
import csv, io, multiprocessing, pathlib, sys
import numpy as np, soundfile
from scipy.signal import spectrogram
sys.path[:0] = [str(pathlib.Path(__file__).parent), "experiments/adeon", "experiments/start-stop"]
import gate, lander


def one(a):
    """seconds in which 4.3 to 5.3 kHz is 6 dB or more above the middle second of the recording: the longest run, pauses of 2 s allowed"""
    n, name = a; x, fs = soundfile.read(io.BytesIO(lander.fetch(name)), dtype="float32", always_2d=True); f, t, P = spectrogram(x[:, 0], fs, nperseg=1024, noverlap=0)
    b = P[(f > 4300) & (f < 5300)].mean(0); k = fs // 1024; q = 10 * np.log10(np.median(b[:len(b) // k * k].reshape(-1, k), 1) + 1e-20); s = k * 1024 / fs; on = np.flatnonzero(q > np.median(q) + 6)
    best = (0, 0, 0.0)
    for r in np.split(on, np.flatnonzero(np.diff(on) > 3) + 1) if len(on) else []:
        if len(r) > best[0]: best = len(r), r[0], float(np.median(q[r]) - np.median(q))
    m = int(n[9:11]) * 3600 + int(n[11:13]) * 60 + int(n[13:15]); clock = lambda v: f"{int(m + v) // 60 % 60:02d}:{int(m + v) % 60:02d}"
    return dict(recording=n, seconds=round(len(x) / fs), hum_s=round(best[0] * s) if best[0] * s >= 20 else 0, begins=clock(best[1] * s) if best[0] * s >= 20 else "", ends=clock((best[1] + best[0]) * s) if best[0] * s >= 20 else "", louder_db=round(best[2], 1) if best[0] * s >= 20 else "")


if __name__ == "__main__":
    import inputs
    F = {k.split(".")[1]: sorted(v, key=lambda f: not f[0].endswith(".flac"))[0][0] for k, v in inputs.listing(gate.SOUND).items() if "." in k}; names = sorted(F); m46 = [n for n in names if n[11:13] == "46"]
    todo = [m46[i] for i in np.linspace(0, len(m46) - 1, 72).astype(int)]; other = [n for i in np.linspace(50, len(names) - 50, 4).astype(int) for n in names[i:i + 3]]; todo = sorted({*todo, *other})
    with multiprocessing.Pool(int(sys.argv[2])) as p: R = p.map(one, [(n, F[n]) for n in todo], chunksize=1)
    with open(sys.argv[1], "w", newline="") as f: w = csv.DictWriter(f, R[0], lineterminator="\n"); w.writeheader(); w.writerows(R)
    a = [r for r in R if r["recording"][11:13] == "46"]; b = [r for r in R if r not in a]; print("minute 46:", sum(r["hum_s"] > 0 for r in a), "of", len(a), "| other minutes:", sum(r["hum_s"] > 0 for r in b), "of", len(b), "| recordings by minute of their start", {m: sum(n[11:13] == m for n in names) for m in sorted({n[11:13] for n in names})})
    for r in a: print(r["recording"], r["seconds"], r["hum_s"], r["begins"], r["ends"], r["louder_db"])
