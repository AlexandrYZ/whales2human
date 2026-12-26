"""Scan all offsets without supplying any target offset to the matcher."""
import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import numpy as np

HERE = Path(__file__).resolve().parent
loss = runpy.run_path(str(HERE/'id_clockloss.py'))


def scan(exe, windows, y):
    starts, elapsed = windows
    data = [f'{len(starts)} {len(y)}', ' '.join(map(str,y.tolist()))]
    data.extend(str(i)+' '+' '.join(map(str,row)) for i,row in zip(starts,elapsed.tolist()))
    hits = subprocess.check_output([exe], input='\n'.join(data)+'\n', text=True)
    return {tuple(map(int,row.split())) for row in hits.splitlines()}


def evaluate(i,x,y):
    lag,_,mix,starts,copies = api.plant(old,x,y,363900+i)
    source = x[np.array(starts)[:,None]+np.arange(8)]
    keep = np.ones(copies.shape,bool)
    keep[:2,3] = False
    joint = (copies + .0005*(source-source[:,:1]))[keep]
    variants = dict(blank=y,original=mix,joint=np.union1d(y,joint),
                    two=np.union1d(y,copies[:2]))
    rows = []
    for arm,z in variants.items():
        f = scan(exe,old.windows(x,8),z)
        rev = {(a,b) for b,a in scan(exe,old.windows(z,8),x)}
        origins = f|rev
        n,edge = api.peak(origins,x,z)
        wrong = n>=3 and arm in ('original','joint') and abs(edge-lag)>2
        rows.append((i,arm,len(origins),n,int(n>=3 and not wrong),int(wrong)))
    return rows


if __name__ == '__main__':
    old,api,stamps = loss['load'](Path(sys.argv[1]))
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'scan'
        subprocess.run(['c++','-std=c++17','-O3',HERE/'id_clockflex.cpp','-o',exe],check=True)
        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs = [pool.submit(evaluate,*args) for args in loss['pairs'](old,stamps)]
            rows = []
            for job in jobs:
                rows.extend(job.result())
                print(rows[-4:],flush=True)
    with (HERE/'id-clockflex.csv').open('w',newline='') as f:
        out = csv.writer(f,lineterminator='\n')
        out.writerow('pair condition origins minutes hit wrong'.split())
        out.writerows(rows)
