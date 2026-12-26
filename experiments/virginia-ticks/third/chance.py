"""How often would the highest place lie in the window, as high as it does, without an echo? Shifted time axes, sound before the click, later sound, the other recorder, and who carries it"""
from testd import *
from scipy import stats
rng=np.random.default_rng(3); R,E,Q,_=load('fresh'); ok=np.array([dbl(r) for r in R]); a,noise=rel(E)
def high(c): return (c.max()-np.median(c))/scat(c)
C={}
for n,due in DUE.items():
    m=ok&np.array([r['recorder']==n for r in R]); A=a[m]; w=weight(noise[m]); c,mid,_=curve(A,w); top=high(c); i=c.argmax(); C[n]=(c,mid)
    print(n,f'highest {mid[i]:.1f} ms, {top:.2f} scatters; effective number of trains by weight {w.sum()**2/(w**2).sum():.1f} of {len(w)}, greatest weight {w.max()/w.sum():.3f}; share of samples of 100-420 ms over the cut {np.mean(A[:,(AT>=100)&(AT<420)]>.05):.4f}')
    b=np.clip(A,-1,.05)
    # 1 each train turned by its own random step round the 100-420 ms circle
    seg=pieces(b,100,420); N=20000; hs=np.empty(N); ps=np.empty(N)
    for d in range(N):
        s=rng.integers(seg.shape[1],size=len(seg)); q=seg[np.arange(len(seg))[:,None],(np.arange(seg.shape[1])[None]+s[:,None])%seg.shape[1]]; z=running(np.average(q,axis=0,weights=w)); hs[d]=high(z); ps[d]=mid[z.argmax()]
    inn=(ps>=due[0])&(ps<=due[1]); print(f'  trains turned at random round the axis: highest in the window {inn.mean():.1%}; as high as seen anywhere {np.mean(hs>=top):.2%}; both {np.mean(inn&(hs>=top)):.3%}')
    # 2 sound before the click: each train a random 320 ms piece from -700 to -25 ms (background again from -200 to -25)
    pre=pieces(b,-700,-25); ps2=np.empty(N); hs2=np.empty(N)
    for d in range(N):
        s=rng.integers(pre.shape[1]-64+1,size=len(pre)); q=pre[np.arange(len(pre))[:,None],s[:,None]+np.arange(64)[None]]; z=running(np.average(q,axis=0,weights=w)); hs2[d]=high(z); ps2[d]=mid[z.argmax()]
    inn=(ps2>=due[0])&(ps2<=due[1]); print(f'  sound before the click, random piece for each train: highest in the window {inn.mean():.1%}; as high as seen anywhere {np.mean(hs2>=top):.2%}; both {np.mean(inn&(hs2>=top)):.3%}')
    for lo in (-700,-600,-500,-400,-345,420,500,580): c2,m2,_=curve(A,w,lo,lo+320); print(f'  same measure from {lo} to {lo+320} ms: highest at {m2[c2.argmax()]:.1f} ms, {high(c2):.2f} scatters, {10*np.log10(max(c2.max()-np.median(c2),1e-9)):.1f} dB over its middle')
    # 3 train by train: window +-7.5 ms round the place the OLD trains gave (267, 332), against flanks 15 to 60 ms away
    for at in (267,332):
        g=(abs(AT-at)<=7.5); f=(abs(AT-at)>15)&(abs(AT-at)<=60); v=b[:,g].mean(1)-b[:,f].mean(1); sd=np.array([1.48*np.median(abs(x-np.median(x))) for x in running(pieces(b,100,420))]); u=v/sd
        t=np.average(v,weights=w); boot=np.array([np.average(v[j],weights=w[j]) for j in rng.integers(len(v),size=(4000,len(v)))]); print(f'  {at} ms (place of the older trains) less its flanks: above in {np.sum(v>0)} of {len(v)} trains (sign test p={stats.binomtest(int((v>0).sum()),len(v),.5,"greater").pvalue:.4f}), rank test p={stats.wilcoxon(v,alternative="greater").pvalue:.5f}, middle {np.median(u):+.2f} own scatters, weighted mean {t:.2e} ({np.percentile(boot,2.5):.1e} to {np.percentile(boot,97.5):.1e})')
    # 4 leave out the trains that carry most
    g=(abs(AT-mid[i])<=7.5); con=w*(b[:,g].mean(1)-np.median(seg,1)); o=np.argsort(-con)
    for k in (1,3,5,10):
        keep=np.setdiff1d(np.arange(len(w)),o[:k]); c3,m3,_=curve(A[keep],w[keep]); print(f'  without the {k} trains that add most at the highest place: {m3[c3.argmax()]:.1f} ms, {high(c3):.2f} scatters')
    # 5 choice of weights and of the cut
    for lab,ww in (('all trains alike',np.ones(len(w))),('1/noise^2 without a cap',1/noise[m]**2),('1/noise',1/noise[m])):
        for cut in (.01,.02,.05,.1,1e9):
            c4,m4,_=curve(A,ww,cut=cut); print(f'  weights {lab}, cut {cut}: {m4[c4.argmax()]:.1f} ms {high(c4):.1f} scatters',end=';'); 
        c5=np.median(running(pieces(b,100,420)),0); print(f' middle train instead of mean: {mid[c5.argmax()]:.1f} ms {high(c5):.1f}')
    h=[np.average(np.clip(rel(E,s)[0][m],-1,.05),axis=0,weights=w) for s in (2,3)]
    for s,z in zip(('odd','even'),h): z=running(pieces(z,100,420)); print(f'  {s} clicks: {mid[z.argmax()]:.1f} ms {high(z):.1f}',end=';')
    print()
np.savez(T/'curves.npz',**{n:np.array(v) for n,v in C.items()})
