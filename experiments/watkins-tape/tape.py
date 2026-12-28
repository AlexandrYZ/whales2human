"""How many test clips of the Watkins task in the BEANS benchmark does the tape number alone name? No sound is read. Standard library only, written in review.

  curl -LO https://raw.githubusercontent.com/earthspecies/beans/main/data/file_hashes
  python3 -I tape.py file_hashes

file_hashes is the benchmark's own checksum list. It names the table of each part, followed by the clips of that part.
A cut name starts with the tape: 2 signs for the year and 3 for the tape. The lookup learns "tape -> commonest species" from the training part.
A tape it never met, or none, gets the commonest species of all."""
import random, re, sys
from collections import Counter, defaultdict
part, P = None, {}
for line in open(sys.argv[1], encoding='utf-8', errors='replace'):
    m = re.match(r'data/watkins/(?:annotations\.(\S+)\.csv|([^/\t]+)/([^/\t]+)\.wav)\t', line)
    if not m: continue
    if m[1]:
        if m[1] in P: break                 # the list starts again for the small training part's copies
        part = m[1]; P[part] = []
        if part == 'train-low': del P[part]; break
    else: P[part].append((m[2], m[3][:5]))
train, test = P['train'], P['test']; print({k: len(v) for k, v in P.items()}, 'clips,', len({s for v in P.values() for s, _ in v}), 'species,', len({t for v in P.values() for _, t in v}), 'tapes')
def rule(rows):
    by = defaultdict(Counter)
    for s, t in rows: by[t][s] += 1
    top = Counter(s for s, _ in rows).most_common(1)[0][0]; return by, top
def named(rows, new):
    by, top = rule(rows); return [(max(sorted(by[t]), key=by[t].get) if t in by else top) == s for s, t in new]
by, top = rule(train); ok = named(train, test); n = len(test)
print(f'test clips with a clip of the same tape in training: {sum(t in by for _, t in test) / n:.3f}')
print(f'named rightly by the tape alone: {sum(ok)} of {n} = {sum(ok) / n:.3f}; commonest species for all: {sum(s == top for s, _ in test) / n:.3f}')
T = defaultdict(list)
for (s, t), o in zip(test, ok): T[t].append(o)
r = random.Random(1); K = list(T); B = sorted(sum(map(sum, d)) / sum(map(len, d)) for d in ([T[k] for k in r.choices(K, k=len(K))] for _ in range(5000))); print(f'95% range with the {len(K)} test tapes drawn anew: {B[125]:.3f} to {B[4874]:.3f}')
print('left without each species in turn:', *(f'{v:.3f}' for v in (lambda q: (min(q), max(q)))([sum(o for (s, _), o in zip(test, ok) if s != k) / sum(s != k for s, _ in test) for k in {s for s, _ in test}])))
allc = sum(P.values(), []); tapes = defaultdict(Counter)
for s, t in allc: tapes[s][t] += 1
fair = [s for s, c in tapes.items() if len(c) >= 3 and sum(c.values()) - max(c.values()) >= 10]
print(f'whole tapes apart: {sum(len(c) >= 2 for c in tapes.values())} of {len(tapes)} species have two tapes or more; {len(fair)} have three or more and 10 clips outside the largest')
hit = 0                                       # each tape left out in turn: the lookup has nothing but the commonest species
for k in {t for _, t in allc}: a = [x for x in allc if x[1] != k]; b = [x for x in allc if x[1] == k]; hit += sum(named(a, b))
print(f'each tape left out in turn: {hit / len(allc):.3f}'); print('sperm whale: %d of %d test clips named by the tape' % (sum(o for (s, _), o in zip(test, ok) if s == 'Sperm_Whale'), sum(s == 'Sperm_Whale' for s, _ in test)))
