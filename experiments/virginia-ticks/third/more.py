import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from doubts import *
import datetime
rng=np.random.default_rng(4); used={(r['recorder'],r['day']) for r in A['old']}
def place(x,b,ww=None):
    V=np.clip(pcs(np.stack([r['v'][b] for r in x]),100,420),-1,.05); w=weight(np.array([r['noise'] for r in x])); return running(V),w
for n,due in DUE.items():
    f=G[n]['fresh double']; m=107.5+5*np.arange(62); q=lambda c:f"{m[c.argmax()]:.1f} ms ({(c.max()-np.median(c))/scat(c):.1f} scatters)"
    for lab,x in (('fresh, days not used before',[r for r in f if (n,r['day']) not in used]),('fresh, all',f)):
        e,w=place(x,1); c=np.average(e,axis=0,weights=w); wk=np.array([int(datetime.datetime.strptime(r['day'],'%Y%m%d').timestamp()//(7*86400)) for r in x]); u=np.unique(wk); hit=[]
        for _ in range(4000): j=np.concatenate([np.flatnonzero(wk==k) for k in rng.choice(u,len(u))]); d=m[np.average(e[j],axis=0,weights=w[j]).argmax()]; hit.append(due[0]<=d<=due[1])
        N=20000; top=(c.max()-np.median(c))/scat(c); hs=0
        seg=pcs(np.stack([r['v'][1] for r in x]),100,420)
        for _ in range(N): s=rng.integers(64,size=len(x)); z=running(np.average(seg[np.arange(len(x))[:,None],(np.arange(64)[None]+s[:,None])%64],axis=0,weights=w)); hs+=(z.max()-np.median(z))/scat(z)>=top
        print(f'{n} up beam, {lab}: {len(x)} trains in {len(u)} weeks, {q(c)}; whole weeks drawn again: inside {np.mean(hit):.1%}; axis of each train turned at random: as high in {hs} of {N}')
    x=D[n]; L=np.array([r['loud'] for r in x]); H=np.array([r['height'] for r in x]); lo,hi=due
    ex=np.array([r['v'][1][(t>=lo)&(t<hi)].mean()-r['v'][1][((t>=lo-60)&(t<lo-15))|((t>=hi+15)&(t<hi+60))].mean() for r in x])*1e5
    for lab,v in (('loudness',L),('height',-H)):
        o=np.argsort(v); 
        for k,j in zip(('lowest third','middle','highest third'),np.array_split(o,3)):
            y=[x[i] for i in j]; e,w=place(y,1); c=np.average(e,axis=0,weights=w); b=[np.average(ex[j][s],weights=w[s]) for s in rng.integers(len(j),size=(2000,len(j)))]; print(f'   {lab} {k} (middle {np.median(v[j])*(1 if lab=="loudness" else -1):.1f}): {q(c)}, echo/click {np.average(ex[j],weights=w):.1f}e-5 ({np.percentile(b,2.5):.1f} to {np.percentile(b,97.5):.1f})')
    print('   loudness against depth of the height below the horizon, rank correlation',np.round(stats.spearmanr(L,-H),4),'; bearings by 45 degrees',np.histogram([r['bearing'] for r in x],np.arange(-180,181,45))[0])
# double rule on the mean click, own code
for kind in ('fresh',):
    R,E,Q,M=load(kind); k=0; same=0
    for r,mm in zip(R,M):
        s=mm*np.r_[np.hanning(16)[:8],np.ones(136),np.hanning(32)[16:]]; a=np.fft.irfft(abs(np.fft.rfft(s,2048,axis=1))**2,axis=1); a=(a/a[:,:1]).mean(0)[:400]; i=30+int(a[30:145].argmax()); d=a[i]>.2 and a[max(2*i-4,0):2*i+5].max()<.1; k+=d; same+=d==dbl(r)
    print('double rule by the mean click of the train instead of the single clicks:',k,'double of',len(R),', same verdict as the column values in',same)
