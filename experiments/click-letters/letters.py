"""Give each sperm whale click one of five letters by its sound. Rhythm is not used.

Use on any recording:  python letters.py FILE T1 T2 ... [--channel 0]     (click times in seconds)
Rebuild the table:     python letters.py --rebuild AUDIO_DIR > new.csv     (reads clicks.csv.gz, needs the recordings)

Method. Sound around the click is cut into seven steps, -1.0 to +2.0 ms every 0.5 ms, each with a 1.8 ms Hann window.
Power is read at 23 pitches, 450 Hz to 7.1 kHz, evenly spaced on a log scale (13% apart), as natural logs.
Background: for each click, the median of six windows from -17 to -4.5 ms; for a recording, the median over its clicks.
Shape = max(sound - background of the recording, -1.5), mean of the seven steps, then mean 0 and standard deviation 1.
Letter = nearest of five centres (letters.json) after adding the pitch-to-pitch differences times .45 and scaling to length 1.
"""
import csv, gzip, json, math, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
PITCH = np.geomspace(450.0, 22000.0, 32)
STEPS = np.arange(32) * .0005 - .003
BEFORE = np.linspace(-.017, -.0045, 6)
CENTRES = json.loads((HERE / "letters.json").read_text())
NAMES = CENTRES["letters"]


def power(x, sr, times):
    """Log power at 32 pitches in 1.8 ms windows centred on `times` (any shape)."""
    n = max(32, int(round(.0018 * sr))); n += n % 2
    nfft = max(256, 1 << math.ceil(math.log2(n * 4))); f = np.fft.rfftfreq(nfft, 1 / sr)
    want = np.minimum(PITCH, min(22000, .475 * sr))
    k = np.clip(np.searchsorted(f, want) - 1, 0, len(f) - 2); a = (want - f[k]) / np.maximum(f[k + 1] - f[k], 1e-5)
    i = np.clip((np.asarray(times) * sr).round().astype(int)[..., None] - n // 2 + np.arange(n), 0, len(x) - 1)
    w = x[i]; w = (w - w.mean(-1, keepdims=True)) * np.hanning(n); m = np.abs(np.fft.rfft(w, nfft)) ** 2
    return np.log(m[..., k] * (1 - a) + m[..., k + 1] * a + 1e-18)


def measure(x, sr, t):
    """Sound (clicks, 7 steps, 23 pitches) and background (clicks, 23) at click times t."""
    t = np.asarray(t, float)
    return power(x, sr, t[:, None] + STEPS[4:11])[..., :23], np.median(power(x, sr, t[:, None] + BEFORE), 1)[:, :23]


def standard(p, floor=.1):
    return (p - p.mean(1, keepdims=True)) / np.maximum(p.std(1, keepdims=True), floor)


def shape(sound, background):
    return standard(np.maximum(sound - np.median(background, 0), -1.5).mean(1))


def vector(z):
    v = np.c_[z, np.diff(z, axis=1) * .45]
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def nearest(z, centres=None):
    c = np.array(CENTRES["centres"]) if centres is None else centres
    v = vector(z); return ((v[:, None] - c[None]) ** 2).sum(2).argmin(1)


def main():
    import soundfile as sf
    if sys.argv[1] == "--rebuild":
        base = Path(sys.argv[2]); groups, rows = {}, list(csv.DictReader(gzip.open(HERE / "clicks.csv.gz", "rt")))
        found = {p.name: p for p in base.rglob("*") if p.suffix in (".wav", ".flac")}
        for r in rows: groups.setdefault((r["source"], r["deployment"] or r["recording"] + "|" + r["channel"]), []).append(r)
        w = csv.writer(sys.stdout); w.writerow(["source", "recording", "t", "letter"]); same = total = 0
        for g in groups.values():
            files = {}
            for r in g: files.setdefault((r["recording"], int(r["channel"])), []).append(r)
            if any(f not in found for f, _ in files): continue
            a, b, o = [], [], []
            for (f, ch), q in files.items():
                x, sr = sf.read(found[f], always_2d=True); s, k = measure(x[:, ch], sr, [float(r["t"]) for r in q]); a.append(s); b.append(k); o += q
            for r, l in zip(o, nearest(shape(np.concatenate(a), np.concatenate(b)))):
                w.writerow([r["source"], r["recording"], r["t"], NAMES[l]]); same += NAMES[l] == r["letter"]; total += 1
        print(f"{same} of {total} letters as in the table", file=sys.stderr); return
    ch = int(sys.argv[sys.argv.index("--channel") + 1]) if "--channel" in sys.argv else 0
    t = [float(v) for v in sys.argv[2:(sys.argv.index("--channel") if "--channel" in sys.argv else None)]]
    x, sr = sf.read(sys.argv[1], always_2d=True)
    for q, l in zip(t, nearest(shape(*measure(x[:, ch], sr, t)))): print(q, NAMES[l])


if __name__ == "__main__":
    main()
