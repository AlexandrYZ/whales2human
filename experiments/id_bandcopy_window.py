"""Plan #2686 raw sample requests from derived tables without reading audio."""
from collections import Counter, defaultdict
import csv
from math import ceil
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

ref = '134c8a46e5189ab56f957459d065f6b47d9ef5fd'
fs = 500000
block = 512*1024
proxy = 137600609


def source(name,rev=ref):
    return subprocess.check_output(['git','show',rev+':experiments/'+name])


def read(name,rev=ref):
    return list(csv.DictReader(source(name,rev).decode().splitlines()))


def write(key,rows):
    with Path(__file__).with_name(f'id-bandcopy-window-{key}.csv').open('w',newline='') as f:
        out = csv.DictWriter(f, fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


outside = [r for r in read('id-bandcopy-history-queries.csv','12982dbf5') if r['label']=='outside']
assert len(outside)==12
used = Counter(int(r[k]) for r in outside for k in ('query','recent','rival'))
minutes = {r['file']:int(r['seconds'])*fs for r in read('hawaii-codas-minutes.csv')}
archive = {int(r['row']):int(r['clicks']) for r in read('who-clicks/codas-voices.csv')}
names = {}
for path in ('far-groups.sha256','beat-clicks.md5','hawaii-codas.md5'):
    for line in source(path).decode().splitlines():
        digest,name,*_ = line.split()
        names[Path(name).stem] = digest
with TemporaryDirectory() as work:
    base = Path(work)
    for name in ('hawaii-codas.csv','hawaii-codas-minutes.csv','hawaii-codas-encounters.csv','who-clicks/codas.py'):
        (base/Path(name).name).write_bytes(source(name))
    model = runpy.run_path(str(base/'codas.py'))
    runs = model['runs'](base,model['TEST'])
    requested = {r['row'] for r in model['needed'](runs)}
index = {r['row']:r for r in runs}
files = {index[i]['file'] for i in used}
keep = set(used)
for file in files:
    known = sorted(i for i in archive.keys() & index.keys() if index[i]['file']==file)
    if known and not keep.intersection(known):
        keep.add(known[0])


def merge(parts):
    out = []
    for a,b in sorted(parts):
        if out and a<=out[-1][1]:
            out[-1] = (out[-1][0],max(out[-1][1],b))
        else:
            out.append((a,b))
    return out


windows = {}
records = []
for i in sorted(keep):
    r = index[i]
    file = r['file']
    clicks = []
    for t in r['at']:
        starts = [round((t+delay/1000-.004)*fs) for delay in r['lag']]
        if min(starts)>=200 and max(starts)+10200<=minutes[file]:
            clicks.append([(a-200,a+10200) for a in starts])
    parts = merge([v for click in clicks for v in click])
    windows[i] = parts
    records.append(dict(row=i,file=file,hash_type={32:'md5',64:'sha256'}[len(names[file])],
                        uses=used[i],original_request=int(i in requested),archived=archive.get(i,''),
                        marks=len(r['at']),in_bounds=len(clicks),
                        first=parts[0][0] if parts else '',stop=parts[-1][1] if parts else '',
                        merged_frames=sum(b-a for a,b in parts)))


def estimate(label,ids,kind):
    ranges = defaultdict(list)
    for i in ids:
        spans = windows[i]
        if spans:
            ranges[index[i]['file']].extend(spans if kind=='exact' else [(spans[0][0],spans[-1][1])])
    spans = [(f,a,b) for f,p in ranges.items() for a,b in merge(p)]
    blocks = {(f,n) for f,a,b in spans
              for n in range(int(a*proxy/minutes[f]/block),ceil(b*proxy/minutes[f]/block))}
    frames = sum(b-a for f,a,b in spans)
    return dict(panel=label,mode=kind,runs=len(ids),objects=len(ranges),spans=len(spans),
                frames=frames,seconds=frames/fs,pcm_bytes=12*frames,
                linear_proxy=round(sum((b-a)*proxy/minutes[f] for f,a,b in spans)),
                blocks=len(blocks),block_proxy=block*len(blocks),
                extra_seek_proxy=block*(len(blocks)+len(ranges)+len(spans)))


totals = [estimate(label,ids,kind) for label,ids in [
    ('missing',keep-archive.keys()),('validation',keep & archive.keys()),
    ('members',set(used)),('all',keep)] for kind in ('exact','envelope')]
write('runs',records)
write('cost',totals)
print(*totals,sep='\n')
print('files with no validation',sorted(files-{index[i]['file'] for i in keep & archive.keys()}))
print(Counter((bool(r['uses']),bool(r['archived']),r['original_request'],r['hash_type']) for r in records))
print('bounds exceptions',[r for r in records if r['marks']!=r['in_bounds'] or
                           r['archived'] and r['archived']!=r['in_bounds']])
spans = []
for file in sorted(files):
    for mode in ('exact','envelope'):
        intervals = []
        for i in keep:
            if index[i]['file']==file and windows[i]:
                intervals.extend(windows[i] if mode=='exact' else [(windows[i][0][0],windows[i][-1][1])])
        for a,b in merge(intervals):
            spans.append(dict(file=file,mode=mode,start=a,stop=b,seconds=(b-a)/fs))
write('spans',spans)
