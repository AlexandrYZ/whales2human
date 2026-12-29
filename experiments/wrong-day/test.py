"""Constructed coincidences, conditioning on uniqueness, and inclusive boundaries."""
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import match
import prepare


def train(seed, shift, amplitude, frequency):
    # Independent copies of a synthetic rhythm, adapting the #4664 array test.
    x = np.random.default_rng(seed).standard_normal((4, 14*16000)).astype("f4")
    from links import lander
    axis = np.array([.305, -.855, .419])
    axis /= np.linalg.norm(axis)
    delays = -16000*.385/(2*np.sqrt(2)*1468) * (np.sign(lander.VERT) @ axis)
    dt = np.arange(-32, 33)[None, :] - delays[:, None]
    pulse = np.exp(-.5*(dt/2.6)**2) * np.cos(2*np.pi*dt*frequency/16000)
    for j, amp in enumerate([28, 28, amplitude, 28, 28]):
        center = 9*16000 + j*11200 + shift + 320*(j == 2)
        x[:, center-32:center+33] += amp*pulse
    return x/128


def test(out):
    _, links = prepare.parents(prepare.stage(out))
    from probe import Probe
    w, t = "N01A", "N02B"
    assert match.eligible(t, w) and not match.eligible(t, "N01B")
    assert not match.eligible("N03A", "N14B")  # Two windows of 24 Dec.
    cal = {"T":np.eye(3)*(links.lander.EDGE*1468)/(.385*links.lander.C)}
    x = train(99, 0, 4.85, 3240)
    target = links.detect(x, cal, 0)
    witness = links.detect(train(345, -3133, 28, 3240), cal, 0)
    seqs = list(links.trains(witness))
    assert len(seqs) == 1
    seq = tuple(map(int, seqs[0]))
    xyz = np.array(seqs)[:, [0, 3, 4]]-seq[1]
    lookup = [w], [seq], xyz, match.cKDTree(xyz), {w: 1}
    offers, donors = match.candidates(t, target.t, target.u, lookup)
    (s, f, m), = match.unique(offers[w])
    assert m == 0 and not match.unique(offers[w]*2)
    v = (target.v[target.t == f[1]]+target.v[target.t == f[2]])[0]/2
    q = match.predict(s, f)["q"]
    assert Probe(x, 0).score(q, v)[0] and match.screen(s, f) == (1, 1)
    assert match.alternatives(f, donors[f, "A"])[2:] == (q, q)
    # Relative drift can pass while a fixed shift fails.
    seq = 0, 10000, 20000, 30000, 40000
    assert match.screen(seq, (0, 10020, 30060, 40080)) == (1, 0)
    assert match.screen(seq, (0, 10016, 30000, 40000)) == (1, 1)
    assert match.screen(seq, (0, 10017, 30000, 40000)) == (0, 0)
    print("Different-date synthetic match can pass both checks. Uniqueness and bounds OK.")


if __name__ == "__main__":
    test(Path(sys.argv[1]).resolve())
