"""Minute tables for both seas. Prints marginals only (no cue against outcome)."""
import warnings; warnings.filterwarnings('ignore')
import sys, os, hashlib, numpy as np, pandas as pd, rdata
from model import ascent
W=sys.argv[1].rstrip('/')+'/'  # folder with s148m/mtab.Rd and zaffina/ (buzz_events.csv, trajectory_index.csv, tr/T*.npz)
for f,h in (('s148m/mtab.Rd','966fe648'),('zaffina/buzz_events.csv','69c6d1d6'),('zaffina/trajectory_index.csv','441ccdbb')):
    assert hashlib.sha256(open(W+f,'rb').read()).hexdigest().startswith(h),f
rows=[]
m=rdata.conversion.convert(rdata.parser.parse_file(W+'s148m/mtab.Rd'))['mtab']
m=m[m.Session=='Baseline'].sort_values(['Tag_ID','Start_UTC'])
drop=dict(short=0,na=0,gap=0)
for tag,x in m.groupby('Tag_ID'):
    x=x.reset_index(drop=True); d=x.depth_first.values.astype(float); t=x.Start_UTC.values.astype(float)
    sh=np.flatnonzero(d<20)
    for a,b in zip(sh[:-1],sh[1:]):
        if b-a<2: continue
        s=x.iloc[a:b+1]
        if (s.depth_mean>=100).sum()<10: continue
        if (np.diff(t[a:b+1])>=90).any(): drop['gap']+=1; continue
        if s[['nBUZZ','depth_first','depth_mean','pitch_mean']].isna().any().any(): drop['na']+=1; continue
        date=str(pd.to_datetime(t[0],unit='s').date())
        for k in range(b-a+1):
            r=s.iloc[k]
            rows.append(('N',date,tag,f'{tag}-{a}',k,r.depth_first,float(r.nBUZZ),float(r.RC_prop),float(r.pitch_mean),float(r.solarnoon)))
print('Norway dropped',drop)
ti=pd.read_csv(W+'zaffina/trajectory_index.csv'); be=pd.read_csv(W+'zaffina/buzz_events.csv')
n20=0
for r in ti.itertuples():
    f=W+f'zaffina/tr/{r.trajectory_id}.npz'
    if r.truncated or r.max_depth_m<300 or not os.path.exists(f): continue
    z=np.abs(np.load(f)['xyz_m'][:,2]); d=z[::1500]
    if len(z)%1500!=1: d=np.append(d,z[-1])
    deep=np.flatnonzero(d>=100); e=np.flatnonzero((d<20)&(np.arange(len(d))>deep[-1]))
    s=np.flatnonzero((d<20)&(np.arange(len(d))<deep[0]))
    if not len(e): n20+=1; continue
    a=s[-1] if len(s) else 0
    bz=np.bincount((be.buzz_start_s[be.trajectory_id==r.trajectory_id]//60).astype(int),minlength=len(d)+1)
    for k in range(a,e[0]+1): rows.append(('D',r.individual_id,r.deployment_id,r.trajectory_id,k-a,d[k],bz[k],np.nan,np.nan,np.nan))
print('Dominica never back under 20 m',n20)
T=pd.DataFrame(rows,columns='sea unit tag dive k depth nbuzz rc pitch noon'.split())
T.to_csv(W+'minutes.csv',index=False)
for sea,x in T.groupby('sea'):
    g=x.groupby('dive'); A=g.depth.apply(lambda d:ascent(d.values)); L=g.size()-1
    print(sea,'dives',len(A),'units',x.unit.nunique(),'length q',L.quantile([.1,.5,.9]).tolist(),'ascent start q',A.quantile([0,.1,.25,.5,.75,.9]).tolist(),'ascent length q',(L-A).quantile([.1,.5,.9]).tolist())
    print('  dives per unit',sorted(g.unit.first().value_counts()),'  share of minutes with a buzz',round((x[x.depth>=100].nbuzz>0).mean(),3))
