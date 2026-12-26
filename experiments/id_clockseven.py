"""Full capped and seven-mark search with conservative ambiguity veto."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import runpy
import subprocess
import sys
import numpy as np

HERE = Path(__file__).parent.resolve()
transfer = runpy.run_path(str(HERE/'id_clocktransfer.py'))
scan = transfer['flex']['scan']


def build(folder):
    result = {}
    for width in (7,8):
        exe = Path(folder)/str(width)
        flags = ['-DSEVEN'] if width==7 else []
        subprocess.run(['c++','-std=c++17','-O3','-DCAP',*flags,
                        HERE/'id_clockflex.cpp','-o',exe],check=True)
        result[width] = exe
    return result


def full(old,exe,x,y,width):
    hits = scan(exe,old.windows(x,width),y)
    hits.update((b,a) for a,b in scan(exe,old.windows(y,width),x))
    return hits


def vote(hits,x,y):
    entries = sorted((x[i]-y[j],int(x[i]//60)) for i,j in hits)
    best,edge,valid = 0,None,[]
    for k,(d,_) in enumerate(entries):
        mins = set()
        for j in range(k,len(entries)):
            if entries[j][0]-d>2:
                break
            mins.add(entries[j][1])
        last,n = -2,0
        for m in sorted(mins):
            if m-last>=2:
                last,n = m,n+1
        if n>best:
            best,edge = n,d
        if n>=3:
            valid.append(d)
    return best,edge,bool(valid and valid[-1]-valid[0]>2)
