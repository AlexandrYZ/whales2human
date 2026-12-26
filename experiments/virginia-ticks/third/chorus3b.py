"""Intervals between the double pulses: all time differences up to 6 s against chance, and chains of double pulses alike in level and delay"""
from chorus3 import *
def chains(t,db,ms,lo=.3,hi=6.):
    """Longest-first chains: next event within +-12% of the running interval, level within 3 dB, delay within .2 ms; seeds are all pairs lo..hi apart"""
    used=np.zeros(len(t),bool); out=[]; cand=[]
    for i in range(len(t)):
        for j in range(i+1,len(t)):
            g=t[j]-t[i]
            if g>hi: break
            if g<lo or abs(db[i]-db[j])>3 or abs(ms[i]-ms[j])>.2: continue
            c=[i,j]; gap=g
            while True:
                k=np.flatnonzero((abs(t-t[c[-1]]-gap)<.12*gap)&(abs(db-np.median(db[c]))<3)&(abs(ms-np.median(ms[c]))<.2))
                if len(k)==0: break
                k=k[abs(t[k]-t[c[-1]]-gap).argmin()]; gap=.5*gap+.5*(t[k]-t[c[-1]]); c.append(int(k))
            if len(c)>=5: cand.append(c)
    for c in sorted(cand,key=len,reverse=True):
        if not used[c].any(): used[c]=True; out.append(c)
    return out
for f in ('a2','a3'):
    y,fs,pk,h,base=events(f,1500,6 if f=='a3' else 7); pk_=(pk>200)&(pk<len(y)-200); pk,h=pk[pk_],h[pk_]; r=np.array([pair(y,fs,i) for i in pk]); d=(r[:,0]>.2)&(r[:,2]<.1)&(abs(r[:,1]-4.3)<.4); t=pk[d]/fs; db=10*np.log10(h[d]*base[pk[d]]); ms=r[d,1]; L=len(y)/fs
    print(f,'double pulses with a delay near 4.3 ms:',len(t))
    D=(t[None]-t[:,None]); D=D[(D>0)&(D<6)]; ed=np.arange(0,6.01,.25); H=np.histogram(D,ed)[0]; rng=np.random.default_rng(1)
    J=np.array([np.histogram((lambda q:(lambda D:D[(D>0)&(D<6)])(q[None]-q[:,None]))(np.sort((t+rng.uniform(-15,15,len(t)))%L)),ed)[0] for _ in range(200)])
    print('  time differences by 0.25 s, seen/chance (scatters):',' '.join(f'{a:.2f}:{x/max(m,1e-9):.2f}({(x-m)/s:+.1f})' for a,x,m,s in zip(ed,H,J.mean(0),J.std(0))))
    for lab,tt in (('seen',t),('times shuffled within 15 s',np.sort((t+rng.uniform(-15,15,len(t)))%L))):
        C=chains(tt,db,ms); g=np.array([np.median(np.diff(tt[c])) for c in C]); n=np.array([len(c) for c in C])
        print(f'  chains of 5 or more, {lab}: {len(C)}, of 7 or more: {(n>=7).sum()}, of 10 or more {(n>=10).sum()}; longest {n.max() if len(n) else 0}; middle interval of those of 7 or more:',np.round(np.sort(g[n>=7]),2)[:60], 'of 5 or more 10/50/90%:',np.percentile(g,(10,50,90)).round(2) if len(g) else '')
        if f=='a3' and lab=='seen':
            for c in C[:3]: print('   ',len(c),np.diff(tt[c]).round(2),db[c].round(1))
