import sys;sys.path.insert(0,'/home/user/up/experiments/accepted-again/hour')
import again as A,gate as G,numpy as np,io,contextlib
T={n:A.load(n) for n in A.SUMS}
def incl(make,m,W,nest,seed=3):
    rng=np.random.default_rng(seed)
    S={n:A.Side(T[n],m) for n in T}; K={}
    # honest partners with nothing planted / then wrong day
    y={n:make(T[n],m,W,rng)[S[n].rows] for n in T}
    if nest==0:
        r=A.steps(S['development'],S['test'],y['development'],y['test'])
    else:
        for n,s in S.items():
            s.course=m=='course';w=K[n]=G.WrongDays(s);s.scored=np.zeros(len(s.rows),bool);s.scored[w.ours[w.usable]]=True
        if nest==1:
            p={n:K[n].draw(W,rng) for n in K}
            fc=lambda n,v:np.take_along_axis(K[n].M@v,p[n],0)
            r=A.steps(S['development'],S['test'],y['development'],y['test'],fc)
        else:
            out=[]
            for k in range(W):
                p={n:K[n].draw(nest,rng) for n in K}
                r=A.steps(S['development'],S['test'],y['development'][:,[k]],y['test'][:,[k]],lambda n,v:(K[n].M@v)[:,0][p[n]])
                q=np.broadcast_to(r['G2']['square'],r['G2']['error'].shape)
                l,h=A.interval(r['G2']['error'],q,S['test'].t['week'][S['test'].scored],draws=2000)
                out.append(((l<=0)&(h>=0)).mean())
            return np.array(out)
    l,h=A.interval(r['G2']['error'],r['G2']['square'],S['test'].t['week'][S['test'].scored],draws=4000)
    return 100*((l<=0)&(h>=0)).mean(),100*(l>0).mean(),100*(h<0).mean()
def noise(t,m,W,rng): return G.finish(t,m,np.zeros((len(t['hour']),W)),0,rng)
real={'course':74.7,'depth':86.5,'vertical_speed':41.1,'pace':92.5}
for m in A.MEASURES:
    print(m,'\n noise aligned',np.round(incl(noise,m,2000,0),1),'\n noise wrong day',np.round(incl(noise,m,2000,1),1),'\n OU wrong day',np.round(incl(G.finding,m,2000,1),1),flush=True)
    o=100*incl(G.finding,m,300,200)
    print(' OU: per-dataset share of matchings incl 0: mean %.1f, quantiles 5/25/50/75 %s; datasets reaching 95%%: %.0f%%; datasets as low as real %.0f%%'%(o.mean(),np.round(np.quantile(o,[.05,.25,.5,.75]),1),100*(o>=95).mean(),100*(o<=real[m]).mean()),flush=True)
