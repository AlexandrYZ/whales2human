"""Check every accepted S07 click on a common set. No recording is saved."""
from collections import Counter
import importlib.util
from pathlib import Path
import sys

import numpy as np
import soundfile as sf
from scipy.signal import sosfiltfilt


def module(path):
    spec = importlib.util.spec_from_file_location('mix',path)
    m = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = m
    spec.loader.exec_module(m)
    return m


mix = module(Path(__file__).with_name('echo.py'))
stereo, run = mix.stereo, mix.run
FS = stereo.FS


def directions(root):
    stereo.verify(root)
    rows = stereo.load_rows(root / run.CSV)
    original = {}
    stereo.measure(rows, root/'S07', Counter(), original)
    seq = sorted((t,c['line']) for c in rows for t in c['t'])
    events, line_ids = map(np.asarray,zip(*seq))
    found = {}
    for clip,c in stereo.join_clips(rows):
        raw, fs = sf.read(root/'S07'/f'{clip}.wav', always_2d=True)
        assert fs == FS and len(c['t'])
        y = sosfiltfilt(mix.SOS, raw, axis=0)
        floor = np.median(np.abs(y),axis=0)
        delays, seq_d = {}, []
        for t in c['t']:
            k = round((t-c['start']+.5)*FS)
            if k-240 < 1200 or k+241 > len(y)-1200:
                continue
            lo, hi = np.searchsorted(events, [t-.003,t+.003])
            if np.any(line_ids[lo:hi] != c['line']):
                continue
            p = k-240 + int(np.argmax(np.abs(y[k-240:k+241]).sum(axis=1)))
            d = mix.lag(raw, y, floor, p)
            if d is not None:
                seq_d.append(d)
                delays[round(t*1e6)] = d
        if len(delays) != len(seq_d):
            print('duplicate rounded mark on line', c['line'],len(delays),len(seq_d))
        assert seq_d == original[c['line']], (c['line'],seq_d,original[c['line']])
        if c['delay'] is not None:
            assert abs(np.median(seq_d)-c['delay']) < 1e-8
        found[c['line']] = c, delays
    return found


def margin(t, labels, delays):
    a, b = [[delays[x] for x, z in zip(t,labels) if z == k and x in delays] for k in (0,1)]
    if min(len(a),len(b)) < 3:
        return None
    return max(min(b)-max(a),min(a)-max(b)), abs(np.median(a)-np.median(b))


def main(root):
    found = directions(root)
    cases = run.attempts(run.near(run.s19(root/run.CSV)[0])[2])
    support = Counter()
    common = []
    print('lines original-class status. Each column = minimum separation / abs median difference (us)')
    print('Order supplied, local, constant, alternating. Negative minimum means interleaved delays.')
    for a,b,t,h,_,reason in cases:
        if {a.line,b.line} - found.keys():
            continue
        left, la = found[a.line]
        right, lb = found[b.line]
        orig = stereo.pair_class(left,right)
        support[orig] += 1
        if reason:
            print(a.line,b.line,orig,reason)
            continue
        assert not (la.keys() & lb.keys()) and set(la.keys()|lb.keys()) <= set(t)
        y, _, _, _ = run.rank(t)
        values = [margin(t,z,la|lb) for z in [h]+y]
        print(a.line,b.line,orig,len(la)+len(lb),'of',len(t),
              *['NA' if v is None else '%.3f/%.3f'%v for v in values])
        if None not in values:
            common.append(values)
    print('covered', sorted(support.items()), 'common', len(common))
    arr = np.array(common)
    for gate in (0,4):
        print('all >',gate,*(arr[:,:,0] > gate).sum(axis=0))
    print('medians > 4',*(arr[:,:,1] > 4).sum(axis=0))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
