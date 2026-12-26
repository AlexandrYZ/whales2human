"""After the from-above test: plain four, up beam, mean of 12 beams at the horizon, down beam, from -208 to +800 ms, for the older double trains, the usual trains and the fresh ones. beams2.py KIND PART PARTS"""
import sys; from beams import *
kind,part,parts=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); R,E,Q,M=load(kind); use=[i for i in range(len(R))][part::parts]; res={}; lo,hi=int(.208*FS),int(.8*FS); last=None
for i in sorted(use,key=lambda i:(R[i]['recorder'],R[i]['recording'])):
    r=R[i]; key=(r['recorder'],r['recording'])
    if key!=last: y=sound(r); last=key
    k=np.array(r['k']); k=k[(k>lo+100)&(k<y.shape[1]-hi-200)]
    if len(k)<15: continue
    k=k[np.linspace(0,len(k)-1,min(len(k),150)).astype(int)]; w=np.stack([y[:,j-lo:j+hi] for j in k]); n=w.shape[2]; nf=next_fast_len(n+64); f=np.fft.rfftfreq(nf,1/FS); ph=phones(r['recorder']); Y=rfft(w,nf,axis=2)
    omni=np.median(sum(energy(w[:,j]) for j in range(4))/4,0); g=lambda u:np.median(energy(irfft(beam(Y,f,ph,u),nf,axis=1)[:,:n]),0)
    res[str(i)]=np.array([omni,g(unit(0,90)),np.mean([g(u) for u in RING[::2]],0),g(unit(0,-90))])
np.savez(T/f'beams2-{kind}-{part}.npz',**res); print(kind,part,len(res))
