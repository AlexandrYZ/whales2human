"""Independent bounds in measured coordinates. Run from the repository root."""
from contextlib import redirect_stdout
import io
import math
from pathlib import Path
import runpy
import numpy as np

base = runpy.run_path("experiments/newcomer-cutoff/check.py")
units = base['components']
table = base['read']()
with redirect_stdout(io.StringIO()):
    development, _, _ = base['cohort'](table, True)
    test, paired, _ = base['cohort'](table, False)
fit = sum(development.values())
s = fit[1] / fit[3]


def project(key, full):
    new, tracks = table[key]
    # Solve penalized least squares with an augmented design.
    # Derive each local-coordinate projection.
    design = [[2.,0.],[0.,2.]]
    target = [0.,0.]
    for group in tracks.values():
        ok = [r for r in group if float(r['heard_on']) >= 30 and
              abs((float(new['bearing']) - float(r['bearing']) + 180)%360 - 180) >= 12]
        if not full and len(ok) < 2:
            continue
        for r in ok:
            for a,b,v,w in units(r):
                design.append([a*math.sqrt(w), b*math.sqrt(w)])
                target.append(v*math.sqrt(w))
    m = np.linalg.lstsq(design, target, rcond=None)[0]
    local = np.array([(a*m[0]+b*m[1], v, w) for a,b,v,w in units(new)])
    ref = test[key] if full else paired[key][1]
    x,y,w = local.T
    np.testing.assert_allclose([sum(w*y*y),sum(w*x*y),sum(w*x*x)], ref[[0,1,3]], atol=1e-13, rtol=1e-12)
    return local


def dot(a, b):
    return math.fsum(w * a * b)


def margin(value, q):
    numerator, denominator = dot(value,y), dot(value,value)
    if denominator <= 0:
        raise ValueError("undefined slope")
    if q == 0:
        return numerator
    residual = y - s*value
    return dot(y,y)-dot(residual,residual)


def compute(inside, q):
    # Find the first zero by bisection on the unit weighted-RMS direction.
    origin = margin(x,q)
    if origin <= 0:
        return 0,0,0
    wtotal = math.fsum(w[inside])
    direction = np.where(inside, -y if q==0 else s*x-y, 0)
    mag = math.sqrt(dot(direction, direction))
    if mag == 0:
        raise ValueError("direction zero")
    unit = direction*math.sqrt(wtotal)/mag
    assert abs(dot(unit, unit) / wtotal - 1) < 1e-12
    lo, hi = 0.,1.
    while margin(x+hi*unit,q)>0:
        hi *= 2
    for i in range(85):
        mid = (lo+hi)/2
        if margin(x+mid*unit,q) <= 0:
            hi = mid
        else:
            lo = mid
    # An analytic calculation using the whole-cohort loss difference.
    distance = (origin/mag if q == 0 else origin/(s*(math.hypot(mag, math.sqrt(origin))+mag)))
    expected = distance / math.sqrt(wtotal)
    assert abs(expected-hi)<1e-12
    end = margin(x+unit*expected,q)
    before = margin(x+0.99*unit*expected,q)
    assert abs(end)<1e-10 and before>0
    return hi, before, end


print('s',s)
for source in (test,paired):
    x,y,w=np.concatenate([project(key,source is test) for key in source]).T
    dates = np.repeat([key[1] for key in source],2)
    sept=(dates>='20180909') & (dates<='20180911')
    print(' cohort',len(source),'G',margin(x,0),'saving numerator',margin(x,1),'Z',dot(y,y))
    for name,inside in [('all',np.ones(len(x),bool)),('Sep',sept),('nonSep',~sept),('July',dates=='20200706')]:
        a,b=compute(inside,0),compute(inside,1)
        print(f"{name:8} {int(sum(inside)//2):3} slope={a[0]:.10f} saving={b[0]:.10f} 99%: G={a[1]:.10f} gain={b[1]:.10f} maxabs={max(abs(a[2]),abs(b[2])):.2g}")
