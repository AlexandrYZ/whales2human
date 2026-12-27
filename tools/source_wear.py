#!/usr/bin/env python3
"""How often were the recordings behind a plan used before, and where did table rows come from?

  python3 -I tools/source_wear.py S01 S19A S06     earlier uses of each source
  python3 -I tools/source_wear.py plan.md          the same for every source a plan names
  python3 -I tools/source_wear.py --list 20        described sources used least
  python3 -I tools/source_wear.py --count          recount the tables in tools/source-wear.md from the CSV files
  python3 -I tools/source_wear.py --rebuild REF    rebuild source-wear.csv from git history up to REF

A use is a merged pull request with a row in the SOURCES.md use log that names the source ID. Exit code 1 if every
named source has WORN or more uses, 2 if no source is found. A new ID can hold old recordings: check "Which recordings
overlap" in SOURCES.md. Standard library and git only. Only --rebuild writes a file."""
import argparse, collections, csv, re, subprocess, sys
from datetime import datetime, timezone
from math import comb
from pathlib import Path
WORN = 25
ROOT = Path(__file__).resolve().parents[1]
TABLE, GRADES = ROOT / 'tools/source-wear.csv', ROOT / 'tools/source-wear-rows.csv'
DOMINICA = {'S01', 'S19A', 'S06', 'S04'}

def git(*a):
    return subprocess.run(['git', '-C', str(ROOT), *a], capture_output=True, text=True, check=True).stdout

def use_log(text):
    """Pull request number -> source IDs its use-log rows name."""
    log = text[text.find('\n## Use log') + 1:]; log = log[:log.find('\n## ', 10)]; rows = {}
    for l in log.split('\n'):
        c = re.split(r'(?<!\\)\|', l)
        if not l.startswith('| 2026-') or len(c) < 4: continue
        m = re.search(r'/pull/(\d+)', c[2]) or re.search(r'#(\d+)', c[2])
        if not m: continue
        s = rows.setdefault(int(m[1]), set())
        s |= {x.upper() for x in re.findall(r'\]\((?:SOURCES\.md)?#(s[\w-]+?)[-)]', l.lower())}
        s |= {x.upper() for x in re.findall(r'\[(S[\w-]*\d\w*|S-\w+)\]', l)}
    return rows

def table_links(text):
    i = text.find('## Discoveries so far'); t = text[i:text.find('## How to join', i)] if i >= 0 else ''
    return [m[1] for l in t.split('\n') if (m := re.match(r'^\| \[.*?\]\((discoveries/[^)#]+|theories/[^)#]+)', l))]

def rebuild(ref):
    born = {}
    for l in git('log', '--first-parent', '--reverse', '--format=%H %s', ref, '--', 'README.md').splitlines():
        h, s = l.split(' ', 1); m = re.search(r'#(\d+)', s)
        for x in table_links(git('show', f'{h}:README.md')): born.setdefault(x, int(m[1]) if m else None)
    new = {n for n in born.values() if n}; rows = use_log(git('show', f'{ref}:SOURCES.md')); used = collections.Counter(); out = []
    for l in git('log', '--first-parent', '--reverse', '--format=%cI %s', ref).splitlines():
        m = re.match(r'(\S+) Merge pull request #(\d+) from ([^/]+)/', l)
        if not m or not rows.get(int(m[2])): continue
        s = rows.pop(int(m[2]))
        out.append([m[2], datetime.fromisoformat(m[1]).astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), min(used[x] for x in s), int(bool(s & DOMINICA)), int('SADEON' in s), int(int(m[2]) in new), int(m[3] == 'abarsegov')])
        used.update(s)
    with TABLE.open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow('pr merged earlier_uses_of_least_used dominica_table adeon new_row abarsegov'.split()); w.writerows(out)
    print(len(born), 'rows ever,', len(new), 'from a pull request,', sum(r[5] for r in out), 'of these name a source;', len(out), 'pull requests written')

def fisher(a, n, b, m):
    N, K = n + m, a + b; p = lambda x: comb(n, x) * comb(m, K - x) / comb(N, K); q = p(a)
    return sum(p(x) for x in range(max(0, K - m), min(K, n) + 1) if p(x) <= q * (1 + 1e-9))

def count():
    T = [{k: (v if k == 'merged' else int(v)) for k, v in r.items()} for r in csv.DictReader(TABLE.open())]
    u = lambda t: t['earlier_uses_of_least_used']
    def show(name, X): y = sum(t['new_row'] for t in X); print(f'{name:44s} {y:3d} of {len(X):4d}  {100 * y / len(X):.1f}%')
    show('all', T)
    for a, b in ((0, 0), (1, 4), (5, 24), (25, 99), (100, 10**9)): show(f'least used source: {a}' + ('' if a == b else ' or more' if b > 10**6 else f' to {b}') + ' earlier uses', [t for t in T if a <= u(t) <= b])
    for name, X in (('all', T), ('before 25 December', [t for t in T if t['merged'] < '2026-12-25']), ('from 25 December', [t for t in T if t['merged'] >= '2026-12-25']), ('without @abarsegov', [t for t in T if not t['abarsegov']])):
        f, w = [t['new_row'] for t in X if u(t) < WORN], [t['new_row'] for t in X if u(t) >= WORN]
        print(f'{name:22s} fresh {sum(f)}/{len(f)} = {100 * sum(f) / len(f):.2f}%   worn {sum(w)}/{len(w)} = {100 * sum(w) / len(w):.2f}%   Fisher p {fisher(sum(f), len(f), sum(w), len(w)):.2g}')
    show('names S01, S19A, S06 or S04', [t for t in T if t['dominica_table']])
    for k, name in ((1, '@abarsegov'), (0, 'everybody else')):
        show(name, [t for t in T if t['abarsegov'] == k]); show(name + ', ADEON recordings', [t for t in T if t['abarsegov'] == k and t['adeon']])
    print('README rows by our reading:', dict(collections.Counter(r['kind'] + (' ' + r['standing']).rstrip() for r in csv.DictReader(GRADES.open()))))

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('what', nargs='*'); a.add_argument('--list', type=int); a.add_argument('--count', action='store_true'); a.add_argument('--rebuild', metavar='REF')
    o = a.parse_args()
    if o.rebuild: return rebuild(o.rebuild)
    if o.count: return count()
    text = (ROOT / 'SOURCES.md').read_text(encoding='utf-8'); used = collections.Counter(s for v in use_log(text).values() for s in v)
    name = {m[1].upper(): m[2] for m in re.finditer(r'^## (S-?[A-Z0-9][\w-]*)\s+(.*)$', text, re.M)}
    if o.list:
        for s in sorted((s for s in name if used[s]), key=lambda s: (used[s], s))[:o.list]: print(f'{used[s]:5d}  {s:10s} {name[s][:80]}')
        return 0
    ids = []
    for w in o.what:
        p = Path(w); ids += re.findall(r'(?<![\w-])S-?[A-Z0-9][A-Z0-9-]*\b', p.read_text(encoding='utf-8')) if p.is_file() else [w.upper()]
    ids = [s for s in dict.fromkeys(ids) if s in name or used[s]]
    if not ids: print('no source ID of SOURCES.md found', file=sys.stderr); return 2
    for s in sorted(ids, key=lambda s: used[s]): print(f'{used[s]:5d} earlier uses  {"worn " if used[s] >= WORN else "fresh"}  {s:10s} {name.get(s, "")[:70]}')
    if min(used[s] for s in ids) >= WORN:
        print('\nAll worn. Name encounters nobody has scored for this question, or call a positive result exploratory.'); return 1
    return 0

if __name__ == '__main__': sys.exit(main())
