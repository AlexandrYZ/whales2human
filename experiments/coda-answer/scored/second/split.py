"""T-3312: descriptive T-3198 listener split. Use PLAN and DATA as for second.py."""
import argparse
import csv
import math
from collections import defaultdict
from datetime import date, datetime, timezone

import numpy as np
from numba import njit
import second as s

NEAR, FAR, NO_MATCH, UNKNOWN = range(4)
NAMES = ('near', 'far', 'no match', 'unknown distance')
TRIALS = 200
REFERENCES = 10
RATES = (0., .1, .2, .3)
DISTANCES = s.PLAN.parents[2] / 'caller-place/experiments/caller-place/near.csv'


def distances():
    groups = defaultdict(list)
    with DISTANCES.open() as f:
        for r in csv.DictReader(f):
            key = r['recorder'], r['recording'], float(r['first'])
            direction = s.vec(float(r['bearing']), float(r['height']))
            group = UNKNOWN if not r['apart'] else NEAR if float(r['apart']) < 2000 else FAR
            groups[key].append((int(r['whale']), *direction, group))
    return {k: np.array(sorted(rows)) for k, rows in groups.items()}


@njit
def partition(values, whales, counts):
    selected = np.empty(len(values), np.int64)
    for i, v in enumerate(values):
        u = s.vec(v[0], v[1])
        group = NO_MATCH
        best = math.cos(6*s.RAD)
        # Sorted by whale number. Only a strictly better angle displaces the first.
        for whale in whales:
            dot = whale[1]*u[0] + whale[2]*u[1] + whale[3]*u[2]
            if dot > best + 1e-15:
                group = int(whale[4])
                best = dot
        selected[i] = group
        counts[group,0,0] += v[3] > 0
        counts[group,0,1] += 1
        if np.isfinite(v[4]):
            counts[group,1,0] += abs(v[4])
            counts[group,1,1] += 1
    return selected


def observed(groups, moves, real=False, power=False):
    if real and datetime.now(timezone.utc) < s.OPEN_AT:
        raise SystemExit(f'Closed until {s.OPEN_AT:%Y-%m-%d %H:%M UTC}')
    whales = distances()
    empty = np.empty((0,5))
    days = np.array([date.fromisoformat(k[:8]).toordinal() for k in groups])
    encounter = np.cumsum(np.diff(days, prepend=days[0]) > 2)
    draws = 1000 if real else 999
    # Draw, encounter, distance group, question (silent/head), sum/count.
    result = np.zeros((draws, encounter[-1]+1, 4, 2, 2))
    total = np.zeros((draws, encounter[-1]+1, 2, 2))
    changes = defaultdict(list) if power else None
    rng = np.random.default_rng(20261226)
    plant_rng = np.random.default_rng(3312)
    reference_rng = np.random.default_rng(3198)
    files = {}
    for (key, rows), e in zip(groups.items(), encounter):
        recorder, duration = rows[0]['recorder'], rows[0]['seconds']
        if recorder not in files:
            files[recorder] = np.load(s.DATA / f'{recorder}.npz')
        clicks, _ = s.clicks(files[recorder], key)
        shifts = np.r_[0., rng.uniform(0, duration, 999)] if real else moves[key]
        starts = np.array([r['first'] for r in rows])
        if power:
            trials = [[] for _ in range(TRIALS)]
            windows = [[] for _ in range(draws)]
            previous = result[:,e,NEAR,0].copy()
        for row in rows:
            if row['out']:
                continue
            first = row['first']
            candidates = whales.get((recorder, key, first), empty)
            a = (first+shifts) % duration
            z = a + (row['last']-first)
            ok = (a>=15) & (z+16<=duration)
            if not real:
                ok &= s.far(a, starts)
            for i in np.flatnonzero(ok):
                moment = (a[i], z[i], row['bearing'], row['height'], False)
                values = s.listeners(*clicks, *moment)
                if len(values):
                    sums = s.listener_sums(values)
                    total[i,e] += sums[::2]
                    selected = partition(values, candidates, result[i,e])
                else:
                    selected = None
                if power:
                    windows[i].append((moment, candidates))
                if power and i < TRIALS:
                    # Even a row with no initial listeners can change after an earlier silence.
                    trials[i].append((moment, candidates, values, selected))
        if power:
            untouched = result[:,e,NEAR,0] - previous
            for i, events in enumerate(trials):
                if not events:
                    continue
                events.sort(key=lambda x:x[0][0])
                for j, rate in enumerate(RATES[1:]):
                    keep = plant(clicks, events, rate, recorder, plant_rng)
                    if keep is None or keep.all():
                        continue
                    # Measure the tested draw and ten other safe moves on exactly the same edits.
                    indices = reference_rng.choice(draws-1, REFERENCES, replace=False)
                    indices += indices>=i
                    changed = np.empty((1+REFERENCES,2))
                    for j2, draw in enumerate(np.r_[i,indices]):
                        counts = np.zeros((4,2,2))
                        for moment, candidates in windows[draw]:
                            partition(remaining(clicks, keep, moment), candidates, counts)
                        changed[j2] = counts[NEAR,0]
                    changes[j,i].append((e,untouched,changed))
    np.testing.assert_allclose(result.sum(2), total, rtol=1e-12, atol=1e-10)
    return result, changes


def remaining(clicks, keep, moment):
    lo, hi = clicks[0].searchsorted([moment[0]-15, moment[1]+17])
    visible = np.flatnonzero(keep[lo:hi]) + lo
    return s.listeners(*(x[visible] for x in clicks), *moment)


def plant(clicks, events, rate, recorder, rng):
    # Erase actual clicks, not outcomes. Earlier erasures affect later listener selection.

    t, _, _, vectors = clicks
    keep = None
    buffers = np.zeros((4,2,2))
    for moment, candidates, original, groups in events:
        a, z = moment[:2]
        if keep is None:
            values = original
        else:
            values = remaining(clicks, keep, moment)
            groups = partition(values, candidates, buffers)
        if not len(values) or (recorder=='BLE2018-508' and rng.random()>=.7):
            continue
        for idx in np.flatnonzero(groups==NEAR):
            if rng.random() >= rate:
                continue
            # Median 1.9 s, upper quartile 3 s, capped at 8 s (plan 3198).
            delay = min(8., rng.lognormal(math.log(1.9), math.log(3/1.9)/.67448975))
            begin = a + rng.uniform(0.,3.) + delay
            end = begin + math.exp(rng.uniform(math.log(4.),math.log(30.)))
            lo, hi = t.searchsorted([begin, end])
            if keep is None:
                keep = np.ones(len(t),bool)
            u = s.vec(*values[idx,:2])
            keep[lo:hi] &= vectors[lo:hi] @ u <= s.COS3
    return keep


def report(data):
    for q, name in enumerate(('silent','head')):
        for j in (NEAR,FAR):
            effect, _, width, _, _, n, e, _ = s.score(data[:,:,j,q])
            print(f'{name} {NAMES[j]}: {n:.0f} cases, {e} encounters, {effect:+.4f} [{effect-width:+.4f}, {effect+width:+.4f}]')
        n = data[0,:,:,q,1].sum(0)
        print(f'{name}: dropped {n[NO_MATCH]+n[UNKNOWN]:.0f} of {n.sum():.0f} (no match {n[NO_MATCH]:.0f}, unknown distance {n[UNKNOWN]:.0f})')


def power(data, changes):
    near = data[:,:,NEAR,0]
    rng = np.random.default_rng(33123198)
    # Reuse the ten changed references equally often, independently across recordings.
    # Unchanged recordings retain all 998 other draws. No untouched draw of a
    # changed recording contributes to the baseline or to the interval's SD.
    sample = 1 + np.arange(len(near)-1) % REFERENCES
    trial = np.empty_like(near)
    for j, rate in enumerate(RATES):
        exclude = 0
        for i in range(TRIALS):
            trial[:] = near
            for e, untouched, changed in changes.get((j-1,i), ()):
                trial[:,e] -= untouched
                trial[i,e] += changed[0]
                rng.shuffle(sample)
                trial[:i,e] += changed[sample[:i]]
                trial[i+1:,e] += changed[sample[i:]]
            trial[[0,i]] = trial[[i,0]]
            effect, _, width, *_ = s.score(trial)
            exclude += abs(effect)>width
        print(f'{rate:.0%} planted: {exclude}/{TRIALS} intervals exclude zero ({exclude/TRIALS:.1%})')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['rehearse','real','power'])
    action = parser.parse_args().action
    groups = s.records()
    real = action=='real'
    data, changes = observed(groups, None if real else s.rehearsal(groups), real, action=='power')
    if action=='power':
        power(data, changes)
    else:
        report(data)


if __name__=='__main__':
    main()
