"""How far is the caller, from the bend of the wave front over the half metre of the array alone (no echo used)?
Arm by arm u_h = -c*delay_h/arm_h. A far caller gives |u|=1. One at R metres gives |u|^2 = 1 - (a/R)*P, P = sum u_h(1-u_h^2): odd in u, so errors of arm lengths and angles (even in u) cannot copy it. Usual trains (whales, far) are the control."""
from testd import *; from beams import ARM
FS=16000; UP=32
def delays(m):
    n=1024; F=np.fft.rfft(m*np.r_[np.hanning(16)[:8],np.ones(136),np.hanning(32)[16:]],n,axis=1); out=[]
    for h in (1,3,0):
        c=np.fft.irfft(F[h]*np.conj(F[2]),n*UP); c=np.r_[c[-10*UP:],c[:10*UP+1]]; i=int(c.argmax()); i=min(max(i,1),len(c)-2); d=.5*(c[i-1]-c[i+1])/(c[i-1]-2*c[i]+c[i+1]); out.append(((i-10*UP+d)/UP/FS, c[i]*n*UP/n/np.sqrt((np.fft.irfft(F[h],n)**2).sum()*(np.fft.irfft(F[2],n)**2).sum())))
    return np.array(out)
rows=[]
for kind in ('fresh','old','usual'):
    R,E,Q,M=load(kind)
    for r,m in zip(R,M):
        g='double' if kind!='usual' and dbl(r) else 'usual' if kind=='usual' and not (lambda x:x[3]>.2 and x[4]<.1)(r['sets'][0]) else None
        if g is None: continue
        d=delays(m); x,y,z=ARM[r['recorder']]; u=-1500*d[:,0]/np.array([x,y,z]); rows.append((r['recorder'],r['recording'][:8],g,*u,d[:,1].min(),r['bearing'],r['height'],r['loud']))
import collections
for n in DUE:
    q=[r for r in rows if r[0]==n]; u=np.array([r[3:6] for r in q],float); like=np.array([r[6] for r in q]); g=np.array([r[2]=='double' for r in q]); day=np.array([r[1] for r in q]); y=(u**2).sum(1)-1; ok=(like>.8)&(abs(y)<.25); az=np.degrees(np.arctan2(u[:,1],u[:,0])); b=np.array([r[7] for r in q]); e=(az-b+180)%360-180
    print(n,'trains double/usual',g.sum(),(~g).sum(),'kept',(ok&g).sum(),(ok&~g).sum(),'| my bearing less that of the table, middle and middle distance',np.median(e[ok]).round(2),np.median(abs(e[ok]-np.median(e[ok]))).round(2),'| |u|^2-1 double',np.percentile(y[ok&g],(10,50,90)).round(3),'usual',np.percentile(y[ok&~g],(10,50,90)).round(3), '| my height double',np.percentile(np.degrees(np.arcsin(np.clip(u[ok&g,2],-1,1))),(10,50,90)).round(1))
    s=u/np.linalg.norm(u,axis=1,keepdims=True); P=(s*(1-s**2)).sum(1); a=np.mean(ARM[n])
    def fit(j,extra=None):
        X=np.c_[s[j]**2,s[j,0]*s[j,1],s[j,0]*s[j,2],s[j,1]*s[j,2],s[j],-a*P[j]*g[j],-a*P[j]*~g[j]]; w=np.ones(len(j))
        for _ in range(15): c=np.linalg.lstsq(X*w[:,None],y[j]*w,rcond=None)[0]; e=y[j]-X@c; sc=1.48*np.median(abs(e))+1e-9; w=np.sqrt(1/np.maximum(1,abs(e)/(1.5*sc)))
        return c,sc
    j=np.flatnonzero(ok); c,sc=fit(j); rng=np.random.default_rng(1); ud=np.unique(day[j]); B=[]
    for _ in range(1000): pick=rng.choice(ud,len(ud)); B.append(fit(np.concatenate([j[day[j]==d] for d in pick]))[0][-2:])
    B=np.array(B); lo,hi=np.percentile(B,(2.5,97.5),0)
    print(f"   1/R of the double callers {c[-2]:+.4f} per m ({lo[0]:+.4f} to {hi[0]:+.4f}), of the usual ones {c[-1]:+.4f} ({lo[1]:+.4f} to {hi[1]:+.4f}); double less usual {np.mean(B[:,0]-B[:,1]):+.4f} ({np.percentile(B[:,0]-B[:,1],2.5):+.4f} to {np.percentile(B[:,0]-B[:,1],97.5):+.4f}); scatter of |u|^2 {sc:.4f}. R of the double callers {1/c[-2]:.1f} m" )
    oc=np.histogram(az[ok&g],np.arange(-180,181,45))[0]; print('   double trains by 45 degrees of bearing',oc,'usual',np.histogram(az[ok&~g],np.arange(-180,181,45))[0])
print('\n|u|^2-1 by bearing: middle value (trains), double / usual, and what a caller at 15 m on the floor would give')
for n in DUE:
    q=[r for r in rows if r[0]==n and r[6]>.8]; u=np.array([r[3:6] for r in q],float); y=(u**2).sum(1)-1; hz=np.hypot(u[:,0],u[:,1]); az=np.degrees(np.arctan2(u[:,1],u[:,0])); g=np.array([r[2]=='double' for r in q]); a=np.mean(ARM[n]); s=u/np.linalg.norm(u,axis=1,keepdims=True); P=-(a/15)*(s*(1-s**2)).sum(1)
    for lo in range(-180,180,30):
        m=(az>=lo)&(az<lo+30); f=lambda k:f"{np.median(y[k]):+.3f}+-{1.25*y[k].std()/max(k.sum(),1)**.5:.3f} ({k.sum()})" if k.sum()>2 else '-'; print(n,lo,f(m&g),'/',f(m&~g),'| foretold',np.round(np.median(P[m&g]),3) if (m&g).sum() else '-','| middle likeness between hydrophones',np.round(np.median([r[6] for r,k in zip(q,m&g) if k]),2) if (m&g).any() else '-')
