"""Frozen transfer to disjoint date codes within S429C."""
from datetime import date,timedelta
from hashlib import sha256
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import csv
import re
import runpy
import subprocess
import sys
import tempfile
import numpy as np

HERE = Path(__file__).parent.resolve()
flex = runpy.run_path(str(HERE/'id_clockflex.py'))


def calendar(tag):
    year = 2000+int(tag[2:4])
    day = date(year,1,1)+timedelta(days=int(tag[5:8])-1)
    return day if day.year==year else None


def load(root):
    old,api,_ = flex['loss']['load'](root)
    blocked = {calendar(t)+timedelta(days=d)
               for t in old.DAYS+['sw03_253','sw14_119'] for d in (-1,0,1)}
    records = {}
    with (root/'clall.txt').open('rb') as f:
        next(f)
        for line in f:
            _,v,t,_ = line.split()
            tag = t.strip(b'"').decode()
            records.setdefault(tag,[]).append(float(v))
    days = {}
    for tag in sorted(records):
        if not re.fullmatch(r'(pm|sw)[0-9]{2}_[0-9]{3}[a-z]',tag):
            continue
        day = calendar(tag)
        if not day or day in blocked or day in days:
            continue
        stamps = np.unique(records[tag])
        if len(stamps)>=3000:
            days[day] = tag,stamps
    selected = []
    last = date.min
    for day in sorted(days):
        if (day-last).days>1:
            selected.append(days[day])
            last = day
    selected.sort(key=lambda t:sha256(t[0].encode('ascii')).digest())
    pairs = [(x,y,a,b) for (a,x),(b,y) in zip(selected[::2],selected[1::2])]
    return old,api,pairs
