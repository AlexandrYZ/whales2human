"""Own count of double pulses in the three published sounds of Zhang and Katsnelson 2021 (one hydrophone, 9,765 Hz)"""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt, find_peaks, resample_poly, hilbert
D=__import__('os').environ['TICKS'].rstrip('/')+'/chorus/'
def events(f,low,db,skip=.02):
    x,fs=sf.read(D+f+'.wav'); y=sosfiltfilt(butter(4,[low,4700],'band',fs=fs,output='sos'),x); w=int(.008*fs)
    e=np.convolve(y*y,np.ones(w)/w,'same'); blk=int(2*fs); m=np.array([np.median(e[i:i+blk]) for i in range(0,len(e),blk)]); base=np.interp(np.arange(len(e)),np.arange(len(m))*blk+blk/2,m)
    pk,_=find_peaks(e/base,height=10**(db/10),distance=int(skip*fs)); return y,fs,pk,e[pk]/base[pk],base
def pair(y,fs,i,up=8):
    """signed likeness of the greatest second beat 1.9 to 9 ms later, its delay, and the likeness at twice that delay (24 ms piece round the event)"""
    n=int(.012*fs); s=y[max(i-n,0):i+n]*np.hanning(len(y[max(i-n,0):i+n])); q=np.fft.irfft(abs(np.fft.rfft(s,2048))**2,2048*up)[:1024*up]; q/=q[0]; ms=np.arange(len(q))/up/fs*1000
    g=(ms>=1.9)&(ms<=9); j=np.flatnonzero(g)[q[g].argmax()]; t=abs(ms-2*ms[j])<.25; return q[j],ms[j],q[t].max()
if __name__=='__main__':
    rng=np.random.default_rng(0)
    for low in (1500,300):
        for f in ('a1','a2','a3'):
            for db in (6,10):
                y,fs,pk,h,base=events(f,low,db); pk_=pk[(pk>200)&(pk<len(y)-200)]
                if len(pk_)==0: print(low,f,db,'no events'); continue
                r=np.array([pair(y,fs,i) for i in pk_]); d=(r[:,0]>.2)&(r[:,2]<.1); near=d&(abs(r[:,1]-4.3)<.4)
                if db==6: rr=np.array([pair(y,fs,i) for i in rng.integers(400,len(y)-400,3000 if len(y)>1e6 else 300)]); dd=(rr[:,0]>.2)&(rr[:,2]<.1); null=f"random moments: double {dd.mean():.1%}, delay 3.9-4.7 {np.mean(dd&(abs(rr[:,1]-4.3)<.4)):.1%}"
                hist=np.histogram(r[d,1],np.arange(1.9,9.2,.4))[0]
                print(f"{f} from {low} Hz, over {db} dB: {len(pk_)} events ({60*len(pk_)/(len(y)/fs):.0f} a minute), double {d.sum()} ({d.mean():.0%}), delay within 3.9-4.7 ms {near.sum()} ({near.sum()/max(d.sum(),1):.0%} of them, {60*near.sum()/(len(y)/fs):.1f} a minute); "+(f"middle delay of these {np.median(r[near,1]):.2f} ms, middle 80% {np.percentile(r[near,1],10):.2f}-{np.percentile(r[near,1],90):.2f}; " if near.sum() else '')+(null if db==6 else '')); print('    delays from 1.9 ms in 0.4 ms steps:',*hist)
