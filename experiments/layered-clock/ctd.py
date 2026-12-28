"""Extract speed profiles only. Anonymous file counts or summaries in the report."""
from pathlib import Path
import hashlib,sys,json
import numpy as np
import h5py
from nav import names,ReadRange
def read(repo):
    records=[]
    for i,name in enumerate(names(repo)):
        with ReadRange('Recordings/'+name) as stream,h5py.File(stream,'r')as f:
            profiles=list(f['depth_profiles'].values()) if 'depth_profiles' in f else []
            r=[]
            for profile in profiles:
                speed=np.asarray(profile["sound_velocity"][:],dtype='<f8')
                depth=np.asarray(profile["depth"][:],dtype='<f8')
                assert speed.shape==depth.shape
                digest=hashlib.sha256(depth.tobytes()+speed.tobytes()).hexdigest()
                ok=np.isfinite(depth)&np.isfinite(speed)
                sample=dict(index=i+1,n=int(ok.sum()),invalid=int((~ok).sum()),z=[float(depth[ok].min()),float(depth[ok].max())],c=[float(speed[ok].min()),float(speed[ok].max())],sha256=digest)
                if not records:
                    print('units',profile['sound_velocity'].attrs['unit'],profile['depth'].attrs['unit'],flush=True)
                r.append(sample)
            print(i+1,'profiles',len(r),r,flush=True)
            records+=r
    return records
if __name__=='__main__':
    (Path(sys.argv[2])/'ctd.json').write_text(json.dumps(read(Path(sys.argv[1])),indent=2)+'\n')
