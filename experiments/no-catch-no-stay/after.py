"""After the score, exploratory: (1) why ascents are not at risk, (2) both seas together,
(3) what forecast gain a real link of known size would have given."""
import sys, numpy as np
from multiprocessing import Pool
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import score
from score import load, fit, forecast, H
import gate, model
def gain(z,ok):
    f=io.StringIO()
    with contextlib.redirect_stdout(f): forecast(z,ok)
    return float(f.getvalue().split('gain of the cue ')[1].split()[0])
def one(a):
    sea,hr,s=a; rng=np.random.default_rng(5*10**6+s); S=gate.SEA[sea]; u,A,G,R=model.world(S,rng,hr=hr)
    j=np.array([rng.choice(np.flatnonzero(S['u']==x)) for x in u]); d=gate.PA[sea][j]; pad=lambda x,v:np.pad(x,((0,0),(0,max(0,H-x.shape[1]))),constant_values=v)[:,:H]
    z=dict(u=u,A=A,G=pad(G,-1),R=pad(R,0),d=pad(d,0)); z['F']=gate.feats(z['d']); return gain(z,(z['G']>=0)&(z['d']>=100))
if __name__=='__main__':
    r=[]
    for sea in 'ND':
        z=load(sea); ok=z['ok']&(z['rc']>0) if sea=='N' else z['ok']; n=len(z['A']); t=np.maximum(z['A']-2,0); I=np.arange(n)
        nob=z['G'][I,t]<0; sh=~nob&(z['d'][I,t]<100); si=~nob&~sh&~ok[I,t]
        print(sea,f'{n} ascents: {nob.sum()} before any buzz, {sh.sum()} from above 100 m, {si.sum()} already silent, {n-(nob|sh|si).sum()} at risk')
        b,se,_,_=fit(z,ok=ok); r.append((b,se)); print('  real gain',gain(z,ok))
        with Pool(4) as P:
            for hr in (1,2):
                g=np.array(P.map(one,[(sea,hr,s) for s in range(300)],chunksize=10)); print(f'  made-up link x{hr}: gain, middle {np.median(g):+.5f}, 90% of worlds {np.quantile(g,.05):+.5f} to {np.quantile(g,.95):+.5f}, at or below the real one {np.mean(g<=gain(z,ok)):.0%}',flush=True)
    b,se=np.array(r).T; w=1/se**2; m=(b*w).sum()/w.sum(); s=w.sum()**-.5
    print(f'both seas, weighted by precision: hazard x{np.exp(m):.2f} ({np.exp(m-1.96*s):.2f} to {np.exp(m+1.96*s):.2f})')
