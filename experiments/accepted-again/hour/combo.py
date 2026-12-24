import sys;sys.path.insert(0,'/home/user/up/experiments/accepted-again/hour')
import again as A,gate as G,numpy as np
T={n:A.load(n) for n in A.SUMS};N=('development','test')
W=int(sys.argv[1]);K=199
def wt(f,y,pos):
    w=A.weight(f,y);return np.maximum(w,0) if pos else w
def run(m,make,vel,rng,only=None):
    S=[A.Side(T[n],m,centre='velocity' if vel and m=='course' else None) for n in N]
    WD=[]
    for s in S: s.course=m=='course';WD.append(G.WrongDays(s))
    v=[make(T[n],m,W,rng)[s.rows] for n,s in zip(N,S)] if make else [T[n][m][s.rows][:,None] for n,s in zip(N,S)]
    d=[s.centred(x) for s,x in zip(S,v)]
    c=[s.C@x for s,x in zip(S,d)];a=A.weight(c[0],d[0]);z=[x-a*q for x,q in zip(d,c)]
    wk=S[1].t['week']
    res={}
    for pos in(0,1):
        def g(fd,yd,ft,yt):
            w=wt(fd,yd,pos);return (yt-w*ft)**2,yt**2
        f=[s.P@x for s,x in zip(S,z)];y=[x[s.scored] for s,x in zip(S,z)]
        f0=[s.P@x for s,x in zip(S,v)];y0=[x[s.scored] for s,x in zip(S,v)]
        if make:
            e,q=g(f[0],y[0],f[1],y[1]);g2=A.gain(e,q);g0=A.gain(*g(f0[0],y0[0],f0[1],y0[1]))
            l,h=A.interval(e,q,wk[S[1].scored],draws=4000)
            u=[w.usable for w in WD];obs=A.gain(*g(f[0][u[0]],y[0][u[0]],f[1][u[1]],y[1][u[1]]))
            F=[w.M@x for w,x in zip(WD,z)];r2=np.random.default_rng(8);cnt=np.zeros(W)
            for k in range(K):
                # one matching shared by all worlds in this draw
                p=[w.draw(1,r2)[:,0] for w in WD]
                cnt+=A.gain(*g(F[0][p[0]],y[0][u[0]],F[1][p[1]],y[1][u[1]]))>=obs
            pv=(1+cnt)/(K+1)
            st=(l>0)&(g2>=g0/2)
            res[pos]=dict(g0=np.median(g0)*100,above=100*(l>0).mean(),stands=100*st.mean(),stands_rank=100*(st&(pv<.05)).mean(),rank=100*(pv<.05).mean())
        else:
            r2=np.random.default_rng(9);p=[w.draw(2000,r2) for w in WD]
            y=[x[w.ours[w.usable]] for w,x in zip(WD,z)]
            e,q=g((WD[0].M@z[0])[:,0][p[0]],y[0],(WD[1].M@z[1])[:,0][p[1]],y[1]);q=np.broadcast_to(q,e.shape)
            l,h=A.interval(e,q,wk[WD[1].ours[WD[1].usable]],draws=4000)
            y0=[x[w.ours[w.usable]] for w,x in zip(WD,v)]
            e0,q0=g((WD[0].M@v[0])[:,0][p[0]],y0[0],(WD[1].M@v[1])[:,0][p[1]],y0[1])
            G2=A.gain(e,q);G0=1-e0.sum(0)/q0.sum(0)
            st=(l>0)&(G2>=G0/2)
            res[pos]=dict(incl0=100*((l<=0)&(h>=0)).mean(),above=100*(l>0).mean(),stands=100*st.mean(),stands_rank=100*(st&(G2>np.quantile(G2,.95))).mean(),q95=100*np.quantile(G2,.95))
    for pos in res: print(f'  {m:15s} velocity={int(vel)} positive={pos}',{k:round(float(x),1) for k,x in res[pos].items()},flush=True)
for name,mk in (('RIVAL A',G.offsets),('RIVAL A fixed',lambda *a:G.offsets(*a,fixed=True)),('RIVAL B',G.clock),('FINDING',G.finding),('REAL WRONG DAY',None)):
    print(name)
    for m in ('course','depth','pace'):
        for vel in ((0,1) if m=='course' else (0,)):
            run(m,mk,vel,np.random.default_rng(4))
