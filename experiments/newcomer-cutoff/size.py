"""Exact conditional bounds, fcc9312ce. No sensor data."""
from pathlib import Path
import runpy
import numpy as np

src = runpy.run_path(str(Path(__file__).with_name("compare.py")))


def audit(data, arm, s):
    estimates = np.array([src['prediction'](d[arm]) for d in data])
    A,h,_ = map(np.array, zip(*(src['axes'](d['new']) for d in data)))
    # Whiten in geographic coordinates. Stack both axes per case.
    # x'y = m'h and ||x||^2 = m'Am in ordinary Euclidean coordinates.
    L = np.linalg.cholesky(A)
    x = np.einsum('nji,nj->ni',L,estimates)
    y = np.linalg.solve(L,h[...,None])[...,0]
    r = y - s*x
    z = np.sum(y*y)
    sep = np.array([d['run']=='ble20180909' for d in data])
    jul = np.array([d['day']=='ble20200706' for d in data])
    print(arm, 'total n', len(data), 'loss, zero, cross', *[f'{q:.8f}' for q in
          (np.sum(r*r), z, np.sum(x*y))])
    for name, change in [('all',sep|~sep), ('Sep run',sep), ('outside',~sep), ('July 6',jul)]:
        norm = np.linalg.norm
        weight = np.trace(A[change], axis1=1,axis2=2).sum()
        g = np.sum(x*y)
        assert g>0 and norm(r)**2<z and s>0 and min(norm(y[change]),norm(r[change]))>0
        # Two different directions. Do not identify one with the other.
        zero = -y[change] * g / norm(y[change])**2
        target = np.sqrt(z-norm(r[~change])**2)
        tie = -r[change] * ((target/norm(r[change])-1)/s)
        values = []
        for k, delta in enumerate([zero,tie]):
            dm = np.linalg.solve(L[change].swapaxes(1,2),delta[...,None])[...,0]
            radius = np.sqrt(np.einsum('ij,ijk,ik->',dm,A[change],dm)/weight)
            assert np.isclose(radius,norm(delta)/np.sqrt(weight))
            for fraction in [.99,1.]:
                m = estimates.copy()
                m[change] += fraction*dm
                num = np.sum(m*h)
                den = np.einsum('ni,nij,nj->',m,A,m)
                assert den>0
                value = num/den if k==0 else 100*(2*s*num-s*s*den)/z
                if fraction<1:
                    assert value>0
                    values.extend([radius,value])
                else:
                    assert abs(value)<1e-10
        print(f'{name:8s} {change.sum():3d}',*(f'{v:.8f}' for v in values))


if __name__ == '__main__':
    data = src['reader']()
    g,a,_ = src['components'](data['development'],'pooled')[-1].sum(0)
    print('affected n | slope-zero RMS, slope at 99% | loss-tie RMS, saving % at 99%')
    audit(data['test'],'pooled',g/a)
    audit([x for x in data['test'] if x['double']],'double',g/a)
    print('All full-distance changes hit the respective target to 1e-10.')
