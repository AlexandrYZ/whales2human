from collections import Counter, defaultdict
import csv, sys
from datetime import datetime
rows = dict(enumerate(csv.DictReader(open(sys.argv[1])), 2))
pairs = [(int(r['line']), int(r['other_line']), int(r['part'])) for r in csv.DictReader(open('tools/coda-pairs.csv')) if r['table'] == 'S19A']
for calendar in (False, True):
    by = defaultdict(list)
    for i, r in rows.items():
        d = r['Date'].strip()
        r['Tag'] = r['Tag'].strip()
        if not d or not r['Tag']:
            continue
        if calendar:
            d = datetime.strptime(d.replace('-מרץ-', '-03-').replace('-מאי-', '-05-'), '%d-%m-%Y')
        by[d].append(i)
    keep = set()
    for d, ids in by.items():
        tag = Counter((rows[i]['Tag'] for i in ids))
        winner = sorted(tag, key=lambda k: (-tag[k], k))[0]
        keep.update((i for i in ids if rows[i]['Tag'] == winner))
    dup = [(a, b, p) for a, b, p in pairs if a in keep and b in keep]
    print(calendar, len(by), len(keep), 'direct pairs', len(dup), 'part', sum((p for a, b, p in dup)))
    print('by date', Counter((rows[a]['Date'] for a, b, p in dup)))
    outside = defaultdict(set)
    for a, b, p in pairs:
        if a in keep:
            outside[b].add(a)
        if b in keep:
            outside[a].add(b)
    if calendar:
        print('multiple links via excluded row', [(i, sorted(v)) for i, v in outside.items() if i not in keep and len(v) > 1])
