"""Matches the details between all photos and solves where every photo was taken, the lens, and the 3D points (COLMAP)."""
import os; os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['VECLIB_MAXIMUM_THREADS']='1'
import pycolmap, numpy as np, time, sys, glob, multiprocessing as mp
from pathlib import Path
S=Path(sys.argv[1]); img=S/'eth3d/facade_dslr_jpg/facade/images'; out=S/'sfm'; db=out/'db.db'
names=sorted(os.path.basename(p)[:-4] for p in glob.glob(str(out/'f/*.npz')))
def load():
    global D
    D=[]
    for n in names:
        x=np.load(out/'f'/(n+'.npz'))['d'].astype(np.float32); D.append(x/np.linalg.norm(x,axis=1,keepdims=True))
def one(ab):
    a,b=ab; s=D[a]@D[b].T; r=np.arange(len(s)); i=s.argmax(1); best=s[r,i]; j=s.argmax(0); s[r,i]=-1; second=s.max(1)
    ok=(j[i]==r)&(np.arccos(np.clip(best,-1,1))<.8*np.arccos(np.clip(second,-1,1)))&(best>.7)
    return a,b,np.c_[np.flatnonzero(ok),i[ok]].astype(np.uint32)
if __name__=='__main__':
    t=time.time(); load()
    if db.exists(): db.unlink()
    pycolmap.Database.open(db).close(); r=pycolmap.ImageReaderOptions(); r.camera_model='OPENCV'
    pycolmap.import_images(db,img,camera_mode=pycolmap.CameraMode.SINGLE,options=r)
    d=pycolmap.Database.open(db); ims=sorted(d.read_all_images(),key=lambda i:i.name); assert [os.path.basename(i.name) for i in ims]==names
    for im in ims:
        f=np.load(out/'f'/(os.path.basename(im.name)+'.npz')); d.write_keypoints(im.image_id,f['k']); d.write_descriptors(im.image_id,pycolmap.FeatureDescriptors(pycolmap.FeatureExtractorType.SIFT,f['d']))
    print('imported',time.time()-t,flush=True)
    pr=[(a,b) for a in range(len(ims)) for b in range(a+1,len(ims))]; n=0
    with mp.get_context('fork').Pool(7) as p:
        for c,(a,b,m) in enumerate(p.imap_unordered(one,pr,chunksize=4)):
            if len(m)>=20: d.write_matches(ims[a].image_id,ims[b].image_id,m); n+=1
            if c%300==0: print(c,n,round(time.time()-t),flush=True)
    d.close(); pairs=out/'pairs.txt'; pairs.write_text('\n'.join(f'{ims[a].name} {ims[b].name}' for a,b in pr))
    pycolmap.verify_matches(db,pairs); print('verified',time.time()-t,flush=True)
    maps=pycolmap.incremental_mapping(db,img,out)
    for i,m in maps.items(): print(i,m.summary(),flush=True)
    print('done',time.time()-t)
