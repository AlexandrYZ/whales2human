"""Read parts of a WhaleSonic file from the ETH share over HTTP ranges. Counts bytes and stops at a cap."""
import io,base64,time,urllib.request
B='https://libdrive.ethz.ch/public.php/webdav/Recordings/'
class Part(io.RawIOBase):
    def __init__(s,name,size,cap=4e9,block=1<<18):
        s.u=B+name;s.n=size;s.p=0;s.c={};s.got=0;s.cap=cap;s.b=block
    def readable(s):return True
    def seekable(s):return True
    def tell(s):return s.p
    def seek(s,o,w=0):s.p=o if w==0 else s.p+o if w==1 else s.n+o;return s.p
    def fetch(s,a,z):
        if s.got+z-a>s.cap:raise RuntimeError('cap reached')
        for t in range(6):
            try:
                q=urllib.request.Request(s.u,headers={'Range':f'bytes={a}-{z-1}','Authorization':'Basic '+base64.b64encode(b'teraP2NGnZWWSAi:').decode()})
                with urllib.request.urlopen(q,timeout=60) as r:
                    if r.status!=206:raise RuntimeError('no ranges')
                    d=r.read()
                if len(d)==z-a:s.got+=len(d);return d
            except (OSError,EOFError) as e:
                if t==5:raise
            time.sleep(2**t)
        raise RuntimeError('short read')
    def readinto(s,m):
        z=min(s.p+len(m),s.n);a=s.p
        if z<=a:return 0
        if z-a>4*s.b:d=s.fetch(a,z)
        else:
            d=b''
            for i in range(a//s.b,(z-1)//s.b+1):
                if i not in s.c:s.c[i]=s.fetch(i*s.b,min((i+1)*s.b,s.n))
                d+=s.c[i]
            o=a-a//s.b*s.b;d=d[o:o+z-a]
        m[:len(d)]=d;s.p+=len(d);return len(d)
