"""What pitch would a detector give that slides ONE fixed call shape along the 17 pitches 39.5 to 47.5 Hz in steps of 0.5 s? Idea and first version: a critic of this work, after the scoring.
Shape: median curve of our calls of score 16 and more, every year with the same weight. Up to 200 shared calls a year (our score 12 and more, seed 1583), search within 4 s of our start."""
import sys;sys.path.insert(0,'work');import numpy as np,pandas as pd
from line_fit import ols,s
from scipy.signal import stft
from scipy.interpolate import PchipInterpolator
C=pd.read_csv('data/my_calls.csv');C['year']=C.date.str[:4].astype(int)
m=pd.read_csv('data/matched_9_2.csv');m['year']=m.date.str[:4].astype(int);m=m[m.score>=12];q=m.groupby('year',group_keys=False)[m.columns.tolist()].apply(lambda d:d.sample(min(200,len(d)),random_state=1583)).reset_index(drop=True)
R=C[C.score>=16].copy();R['c0']=R.chirp_hz-R.chirp_rate;kn=[0,1,3,5,5.5,8];g=R.groupby('year')[['c0','chirp_hz','hz_3s','hz_5s','mid_hz','hz_8s']].median().mean();g=(g-g.c0).values
sh=PchipInterpolator(kn,np.minimum.accumulate(g));print('shape, Hz below the start',dict(zip(kn,g.round(2).tolist())),'| calls',len(q));pit=np.arange(39.5,47.51,.5)
b=q[sys.argv[1]];w=q.assign(p=b).groupby(['date','hour']).p.transform(lambda v:np.roll(v.values,1));k=q.groupby(['date','hour'])[sys.argv[1]].transform('size')>1;x=(w-b)[k]
print(f'chance: published pitch of another shared call of the same hour, same step {(x.abs()<.26).mean():.0%}, within one step {(x.abs()<.51).mean():.0%}')
for dur in(8.,3.):
    G=sh(np.arange(0,dur+.01,.5));out={}
    for (d,h),k in q.groupby(['date','hour']):
        z=np.load(f'data/sample/{d}_{int(h):02d}.npz');fr,tt,S=stft(z['x'].astype(float),250,nperseg=500,noverlap=375,nfft=2000,window='hann',boundary=None,padded=False)
        b=(fr>=34)&(fr<=53);f=fr[b];P=10*np.log10(np.abs(S[b])**2+1e-9);P=np.clip(P-np.median(P,1)[:,None],-5,25)
        for r in k.itertuples():
            i0=int(round((r.day_s-int(z['t0'])-1)/.5));best=(-99,0)
            for i in range(max(0,i0-8),min(i0+9,P.shape[1]-len(G))):
                for p in pit:best=max(best,(P[np.clip(np.round((p+G-f[0])/fr[1]).astype(int),1,len(f)-2),i+np.arange(len(G))].mean(),p))
            out[r.Index]=best[1]
    v=pd.Series(out).reindex(q.index);x=v-q[sys.argv[1]];x-=x.median();print(f'\none shape of {dur:.0f} s against the published pitch: same step {(x.abs()<.26).mean():.0%}, within one step {(x.abs()<.51).mean():.0%}')
    for c in('chirp_hz','mid_hz'):
        for n,a in(('the shape',v),('published',q[sys.argv[1]])):
            e=a-q[c];y=e.groupby(q.year).mean();print(f'  {n} minus our {c}: within 0.5 Hz after one constant {((e-e.median()).abs()<=.5).mean():.0%}; by year',y.round(2).to_dict(),'change',s(ols(y.index.values,y.values)))
