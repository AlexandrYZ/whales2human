from testd import *
from scipy import stats
at=(np.arange(20000)*8-int(.208*16000))/16.; DEPTH={'VAC2018-510':212,'VAC2019-510':257}
def get(kind):
    R,E,Q,_=load(kind); a,noise=rel(E); Z={}
    for p in (0,1,2): z=np.load(T/f'beams2-{kind}-{p}.npz'); Z.update({int(k):z[k] for k in z.files})
    out=[]
    for i,v in Z.items():
        t=at[:v.shape[1]]; b=np.median(v[:,(t>=-200)&(t<-25)],1); top=v[0,(t>=-2.5)&(t<12.5)].max()-b[0]; r=R[i]; s=[x for x in r['sets'] if (x[1]=='usual')==(kind=='usual')][0]
        out.append(dict(r,v=(v-b[:,None])/top,noise=b[0]/top,dbl=s[3]>.2 and s[4]<.1,ms=s[5],kind=kind,day=r['recording'][:8]))
    return out
A={k:get(k) for k in ('fresh','old','usual')}; t=at[:A['fresh'][0]['v'].shape[1]]
def pcs(v,lo,hi,ms=5): return np.stack([v[...,(t>=lo+i*ms)&(t<lo+(i+1)*ms)].mean(-1) for i in range(int((hi-lo)//ms))],-1)
def stack(x,b,lo,hi,cut=.05):
    w=weight(np.array([r['noise'] for r in x])); c=running(np.average(np.clip(pcs(np.stack([r['v'][b] for r in x]),lo,hi),-1,cut),axis=0,weights=w)); return c,lo+7.5+5*np.arange(len(c)),w
G={}
for n in DUE:
    G[n]={'fresh double':[r for r in A['fresh'] if r['recorder']==n and r['dbl']],'old double':[r for r in A['old'] if r['recorder']==n and r['dbl']],'slow, not double':[r for k in('fresh','old') for r in A[k] if r['recorder']==n and not r['dbl']],'usual':[r for r in A['usual'] if r['recorder']==n and not r['dbl']]}
    print('\n1.',n,'due',DUE[n])
    for g,x in G[n].items():
        for b,lab in ((0,'plain'),(1,'up')):
            c,m,w=stack(x,b,100,420); i=c.argmax(); print(f"   {g} ({len(x)}), {lab}: highest 100-420 ms at {m[i]:.1f} ({(c[i]-np.median(c))/scat(c):.1f} scatters, {(c[i]-np.median(c))*1e5:.1f}e-5)",end='; '); c2,m2,_=stack(x,b,17,100); j=c2.argmax(); print(f"highest 17-100 ms at {m2[j]:.1f}, {1e5*(c2[j]-np.median(c)):.1f}e-5 = {(c2[j]-np.median(c))/scat(c):.1f} of the same scatters",end='; '); c3,m3,_=stack(x,b,420,790); h=c3.argmax(); print(f"420-790: {m3[h]:.1f} ({(c3[h]-np.median(c3))/scat(c3):.1f})")
D={n:G[n]['fresh double']+G[n]['old double'] for n in DUE}
print('\n2. Strength of the echo and distance. Energy 0-20 ms round the click against the energy of the up beam (and the plain four) in the due window, all double trains; for a caller that calls alike in all directions, a flat mirror at the surface: distance/(path of the echo) = root of the ratio')
for n,x in D.items():
    H=DEPTH[n]; w=weight(np.array([r['noise'] for r in x])); d=np.array([r['v'][0][(t>=-5)&(t<20)].sum() for r in x]); lo,hi=DUE[n]
    for b,lab in ((1,'up'),(0,'plain')):
        q=np.array([r['v'][b][(t>=lo)&(t<hi)].sum()-r['v'][b][((t>=lo-60)&(t<lo-15))|((t>=hi+15)&(t<hi+60))].mean()*((t>=lo)&(t<hi)).sum() for r in x]); J=np.random.default_rng(2).integers(len(x),size=(4000,len(x))); f=lambda j:(q[j]*w[j]).sum(-1)/(d[j]*w[j]).sum(-1); v=f(np.arange(len(x))); B=np.percentile(f(J),(2.5,97.5)); print(f"   {n} {lab}: echo/click {10*np.log10(v):.1f} dB ({10*np.log10(max(B[0],1e-9)):.1f} to {10*np.log10(B[1]):.1f}); distance if the surface gives all back {2*H*np.sqrt(v):.1f} m ({2*H*np.sqrt(max(B[0],0)):.1f} to {2*H*np.sqrt(B[1]):.1f}), if it gives back a quarter {4*H*np.sqrt(v):.1f} m")
print('\n3. Any other bounce? Highest running mean of the up beam and the plain four outside the due window, double trains, against the echo itself')
for n,x in D.items():
    for b,lab in ((1,'up'),(0,'plain')):
        c,m,_=stack(x,b,17,420); base=np.median(c); e=c[(m>=DUE[n][0])&(m<=DUE[n][1])].max()-base; o=(m<DUE[n][0]-12)|(m>DUE[n][1]+12); i=np.flatnonzero(o)[c[o].argmax()]; print(f"   {n} {lab}: echo {1e5*e:.1f}e-5, next {1e5*(c[i]-base):.1f}e-5 at {m[i]:.1f} ms, scatter {1e5*scat(c):.2f}e-5; at 80+-15 ms {1e5*(c[abs(m-80)<15].max()-base):.1f}e-5")
print('\n4. Delay of the echo in single trains (own click envelope slid along the up beam, 100-420 ms) against the height of the direct click')
for n,x in D.items():
    H=DEPTH[n]; S=[]
    for r in x:
        env=r['v'][0][(t>=-6)&(t<12)]; u=r['v'][1]; g=np.flatnonzero((t>=100)&(t<420)); base=np.array([np.dot(u[i-12:i-12+len(env)]-np.median(u[g]),env) for i in g]); i=int(base.argmax()); s=1.48*np.median(abs(base-np.median(base))); S.append((t[g][i],(base[i]-np.median(base))/s,r['height'],r['loud'],r['kind']=='fresh',r['interval'],r['ms']))
    S=np.array(S,float); lo,hi=DUE[n]; ins=(S[:,0]>=lo)&(S[:,0]<=hi); print(f"   {n}: strongest place inside the window in {ins.sum()} of {len(S)} trains (fresh {ins[S[:,4]==1].sum()} of {(S[:,4]==1).sum()}; chance {len(S)*(hi-lo)/320:.0f}); among those over 6 scatters {ins[S[:,1]>6].sum()} of {(S[:,1]>6).sum()}")
    k=S[ins&(S[:,1]>4)] if n else 0; print('      delays 10/25/50/75/90%:',np.percentile(k[:,0],(10,25,50,75,90)).round(1),f'ms, i.e. shorter than 2H/c (1500 m/s) by {np.round((2000*H/1500-np.median(k[:,0]))*1.5,1)} m, at 1490 m/s by {np.round((2000*H/1490-np.median(k[:,0]))*1.49,1)} m')
    q=k[k[:,2]<-2]; z=1/np.sin(np.radians(-q[:,2])); rho=stats.spearmanr(q[:,2],q[:,0]); fit=stats.theilslopes(q[:,0]*1.49,z); print(f"      height against delay in {len(q)} trains: rank correlation {rho[0]:+.2f} (p={rho[1]:.4f}; a caller on a flat floor gives a negative one: the steeper down, the nearer, the later). c*delay = {fit[1]:.1f} m {fit[0]:+.2f} m ({fit[2]:+.2f} to {fit[3]:+.2f}) / sin(angle below); minus the second number would be the height of the hydrophones over the floor")
np.save(T/'x.npy',0)
print('\n5. Height of the direct sound against bearing (does the mast lean?): height = a + b cos(bearing - f)')
for n in DUE:
    for lab,x in (('double',D[n]),('usual',G[n]['usual'])):
        h=np.array([r['height'] for r in x]); b=np.radians([r['bearing'] for r in x]); X=np.c_[np.ones(len(h)),np.cos(b),np.sin(b)]; w=np.ones(len(h))
        for _ in range(20): c=np.linalg.lstsq(X*w[:,None],h*w,rcond=None)[0]; e=abs(h-X@c); w=1/np.sqrt(np.maximum(1,e/3))
        print(f"   {n} {lab} ({len(h)}): a {c[0]:+.1f}, b {np.hypot(*c[1:]):.1f} toward {np.degrees(np.arctan2(c[2],c[1])):.0f}; heights 10/50/90% {np.percentile(h,(10,50,90)).round(1)}; share below the horizon {np.mean(h<0):.0%}")
