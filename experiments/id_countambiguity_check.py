"""Recount exact seconds with scalar logs and independently fit with BFGS."""
import csv
from hashlib import sha256
from math import log
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit

here = Path(__file__).parent.resolve()
source = Path(sys.argv[1])
if sha256(source.read_bytes()).hexdigest()!='31ad58ae20c3e3bc0dee35c00caa2697a3740bc2677747f2e2e8036bd5682057':
    raise ValueError(source)


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


data = read(here/'id-countambiguity-decisions.csv')
summaries = read(here/'id-countambiguity-summary.csv')
x = []
labels = []
for r,t in zip(data,read(source),strict=True):
    assert all(r[k]==t[k] for k in ('panel','file','day','second'))
    h = list(map(float,t['heights'].split()))
    assert len(h)==13 and min(h)>0
    delta = [log(a)-log(b) for a,b in zip(h,h[1:])]
    m = max(delta)
    k = delta.index(m)+1
    delta.remove(m)
    margin = m-max(delta)
    assert k==int(r['predicted']) and abs(m-float(r['maximum']))<1e-10
    assert abs(margin-float(r['margin']))<1e-10
    picks = sorted(map(int,t['picks'].split()[:k]))
    tol = 120 if t['panel']=='S04' else 192
    truth = sorted(map(int,t['targets'].split()))
    full = int(len(truth)==k and max(abs(a-b) for a,b in zip(picks,truth))<=tol)
    assert full==int(r['full'])
    x.append([m,margin]+[int(k==j) for j in range(1,13)])
    labels.append(full)

for panel in ('Remote','S04'):
    test = np.array([r['panel']==panel for r in data])
    train = ~test
    a = np.array(x)
    a[:,:2] = (a[:,:2]-a[train,:2].mean(0))/a[train,:2].std(0)
    y = np.array(labels)
    for name in ('prior','M','MD','k','Mk','MDk'):
        if name=='prior':
            p = np.full(test.sum(),y[train].mean())
        else:
            ids = [i for i,k in enumerate('MD'+'k'*12) if k in name]
            z = np.column_stack((np.ones(len(data)),a[:,ids]))
            fit = z[train]
            def obj(b):
                v = fit@b
                return (np.logaddexp(0,v)-y[train]*v).sum()+b[1:]@b[1:]/2,fit.T@(expit(v)-y[train])+np.r_[0,b[1:]]
            result = minimize(obj,np.zeros(z.shape[1]),method='BFGS',jac=True,tol=1e-10)
            assert max(abs(result.jac))<1e-5
            p = expit(z[test]@result.x)
        assert np.max(abs(p-np.array([float(r[name]) for r in data if r['panel']==panel])))<1e-7
        errors = (y[test]-p)**2
        for s in summaries:
            if s['panel']!=panel:
                continue
            sub = s['subset']
            groups = {}
            for r,err in zip([r for r in data if r['panel']==panel],errors):
                if (sub=='all' or (sub=='exclude_one' and r['predicted']!='1') or sub=='day_'+r['day']
                    or sub=='k_'+r['predicted'] or (sub.startswith('drop_') and sub!='drop_'+r['day'])):
                    groups.setdefault(r.get(s['weight'],'overall'),[]).append(err)
            assert sum(map(len,groups.values()))==int(s['n'])
            assert abs(sum(sum(v)/len(v) for v in groups.values())/len(groups)-float(s[name]))<1e-7
print('Verified all gap choices, full-time flags, probabilities and Brier totals.')
