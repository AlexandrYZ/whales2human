"""Looked at after the score of T-5392. Nothing here was planned, and none of it decides a question of plan.md.

about.csv sorts the tests by what they ask, sorted after the score:
  others     what an animal does beside, after or like others
  itself     what an animal does by itself, with the hour, the season or the place
  no animal  echoes, water, instruments and made-up numbers
"""
import importlib.util, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('score', os.path.join(HERE, 'score.py'))
Q = importlib.util.module_from_spec(spec)
spec.loader.exec_module(Q)
S = Q.S
ABOUT = {r['id']: r['about'] for r in S.rows('about.csv')}
KINDS = 'elsewhere', 'same place', 'some new places'


def places(name, t):
    print(f'\n{name}')
    for k in KINDS[:2]:
        Q.say(k, [x for x in t if Q.group(x[0]) == k])
    lo, hi = Q.middle(Q.gap(t))
    print(f'  same place less elsewhere: 95% {lo:+.2f} to {hi:+.2f}')


def parent():
    """the 48 tests of T-2563 with their places, as (promise, passed)"""
    here, S.HERE = S.HERE, os.path.join(HERE, '..', 'promised-power')
    where = {p['id']: p for p in S.rows('places.csv')}
    t = [(r, y) for s in ('main', 'open') for r, y, _ in S.scored(s) if S.decides(r)]
    S.HERE = here
    Q.group.__defaults__[0].update(where)
    return t


def worth(w, f):
    """chance to pass, limit .025 one-sided, if the part f of the size is there and the promise for all of it is w"""
    return S.N.cdf(f * (S.N.inv_cdf(w) + 1.96) - 1.96)


def blocks(t, name, of):
    """the three questions with larger units than owners; of gives the unit of a test"""
    t = [(dict(r, owner=of(r)), y) for r, y in t]
    n = Counter(r['owner'] for r, _ in t)
    print(f'\n{name}: {len(n)} units, the largest holds {max(n.values())} of {len(t)} tests')
    f, (lo, hi) = Q.fit(t)
    print(f'  all tests: f {f:.2f} ({lo:.2f} to {hi:.2f}), {Q.first(lo, hi)}')
    lo, hi = Q.middle(Q.gap(t))
    print(f'  same place less elsewhere: 95% {lo:+.3f} to {hi:+.3f}')
    both(t)


def both(t):
    """how much nearer the cut by place is than the flat rate and than one cut for all"""
    for k in 'flat .29', 'cut .368':
        g = {}
        for r, y in t:
            a = g.setdefault(r['owner'], [0, 0.])
            a[0] += 1
            a[1] += (Q.FORECASTS[k](r) - y) ** 2 - (Q.FORECASTS['cut by place'](r) - y) ** 2
        v = [sum(g[o][1] * j for o, j in c.items()) / sum(g[o][0] * j for o, j in c.items()) for c in Q.redraw(g)]
        lo, hi = Q.middle(v)
        print(f'  cut by place against {k}: squared error less by {sum(x for _, x in g.values()) / len(t):+.3f} ({lo:+.3f} to {hi:+.3f}), '
              f'nearer in {sum(x > 0 for x in v) / len(v):.1%} of the draws')


def joined(pairs):
    """name of the group that each member of the pairs falls into, if whatever touches is one group"""
    top = {}

    def root(x):
        while top.setdefault(x, x) != x:
            x = top[x]
        return x
    for a, b in pairs:
        a, b = sorted((root(a), root(b)))
        top[b] = a
    return lambda x: root(x)


def main():
    t = Q.scored()
    print('passes foretold by the cuts of 24 December')
    for k in KINDS:
        x = [r for r, _ in t if Q.group(r) == k]
        print(f'  {k:16}{sum(Q.at(r, Q.PLACE[k]) for r in x):5.1f} of {len(x)}, passed {sum(y for r, y in t if Q.group(r) == k)}')
    print(f'  all with .368   {sum(Q.at(r, Q.FROZEN) for r, _ in t):5.1f} of {len(t)}, passed {sum(y for _, y in t)}')
    print('what a promise is worth: promise, elsewhere (.24 of the size), same place (.57)')
    for w in .8, .9, .95, .99:
        print(f'  {w:.0%}: {worth(w, .24):.0%}, {worth(w, .57):.0%}')
    print('what the tests ask, by place:', dict(sorted(Counter((ABOUT[r['id']], Q.group(r)) for r, _ in t).items())))
    for k in 'others', 'itself', 'no animal':
        Q.say(k, [x for x in t if ABOUT[x[0]['id']] == k])
    animals = [x for x in t if ABOUT[x[0]['id']] != 'no animal']
    Q.say('all about animals', animals)
    places('Only tests about animals', animals)
    print('  squared error, only animals')
    Q.third(animals)
    places('Only tests about others', [x for x in t if ABOUT[x[0]['id']] == 'others'])
    places('Only outcomes not known beforehand', [x for x in t if x[0]['known'] == 'no'])
    places('Animals, and only outcomes not known beforehand', [x for x in animals if x[0]['known'] == 'no'])
    places('Doubtful outcomes towards a pass', Q.scored(flip='for'))
    places('Doubtful outcomes against a pass', Q.scored(flip='against'))
    late = [x for x in t if not x[0]['early']]
    places('Without plans begun before the cutoff', late)
    print('  squared error, without plans begun before the cutoff')
    Q.third(late)
    print('\nDoes the place add to one cut for all? Whole owners drawn')
    both(t)
    who = {r['id']: r['owner'] for r in S.rows('promises.csv')}
    link = joined((who[x['a']], who[x['b']]) for x in S.rows('links.csv'))
    blocks(t, 'Owners with tests on the same recordings drawn together (links.csv)', lambda r: link(r['owner']))
    big = Counter(link(r['owner']) for r, _ in t).most_common(1)[0][0]
    places('Without the largest of these groups', [x for x in t if link(x[0]['owner']) != big])
    Q.say('all', [x for x in t if link(x[0]['owner']) != big])
    where = {p['id']: p['tested'].split('; ') for p in S.rows('places.csv')}
    sea = joined((x[0], y) for i, x in where.items() for y in x)
    blocks(t, 'Places drawn anew in place of owners, places of one test together', lambda r: sea(where[r['id']][0]))
    one = {}
    for x in t:
        one.setdefault(x[0]['plan'], x)
    blocks(list(one.values()), 'First counted test of each plan, whole owners drawn', lambda r: r['owner'])
    print('\nAnimals only, same place less elsewhere without each owner')
    for o in sorted({r['owner'] for r, _ in animals}):
        lo, hi = Q.middle(Q.gap([x for x in animals if x[0]['owner'] != o], 2000))
        print(f'  without {o:20}{lo:+.2f} to {hi:+.2f}')
    old = parent()
    print('\nTogether with the 48 tests of T-2563')
    Q.say('all', old + t)
    places('Together, by place', old + t)
    places('Together, by place, without the tests on no animal here', old + animals)


if __name__ == '__main__':
    main()
