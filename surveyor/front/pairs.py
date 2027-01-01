"""Test 2, step 1: ours against the laser. Reference cameras are used only here, to know which spot of the scan a photo detail shows."""
import sys, numpy as np, pycolmap
from pathlib import Path
from scipy.spatial.transform import Rotation as Ro
S=Path(sys.argv[1]); rec=pycolmap.Reconstruction(S/'sfm'/sys.argv[2]); rng=np.random.default_rng(0)
base=S/'eth3d/facade_dslr_jpg/facade/dslr_calibration_jpg'
cams={int(l.split()[0]):np.array(l.split()[4:],float) for l in open(base/'cameras.txt') if l[0]!='#'}
L=[l for l in open(base/'images.txt') if l[0]!='#'][::2]; ref={}
for l in L:
    p=l.split(); q=np.array(p[1:8],float); ref[p[9].split('/')[-1]]=(Ro.from_quat([q[1],q[2],q[3],q[0]]).as_matrix(),q[4:],cams[int(p[8])])
def to_ray(uv,c):  # THIN_PRISM_FISHEYE, inverted step by step
    fx,fy,cx,cy,k1,k2,p1,p2,k3,k4,s1,s2=c; u=np.stack([(uv[:,0]-cx)/fx,(uv[:,1]-cy)/fy],1); x=u.copy()
    for _ in range(30):
        r2=(x**2).sum(1); d=k1*r2+k2*r2**2+k3*r2**3+k4*r2**4
        dx=x[:,0]*d+2*p1*x[:,0]*x[:,1]+p2*(r2+2*x[:,0]**2)+s1*r2; dy=x[:,1]*d+2*p2*x[:,0]*x[:,1]+p1*(r2+2*x[:,1]**2)+s2*r2
        x=u-np.stack([dx,dy],1)
    th=np.linalg.norm(x,axis=1); f=np.where(th>1e-9,np.tan(th)/np.maximum(th,1e-9),1); return np.c_[x*f[:,None],np.ones(len(x))]
scan=np.load(S/'scan.npy')
scan=scan[rng.random(len(scan))<1]
# --- what spot of the scan does a photo detail show
CELL=1/1700.
def depth_map(R,t):
    X=scan@R.T.astype(np.float32)+t.astype(np.float32); k=X[:,2]>1.5; X=X[k]; u=X[:,0]/X[:,2]; v=X[:,1]/X[:,2]; k=(abs(u)<1.1)&(abs(v)<.8); u,v,z=u[k],v[k],X[k,2]
    w,h=int(2.2/CELL)+2,int(1.6/CELL)+2; i=((v+.8)/CELL).astype(int)*w+((u+1.1)/CELL).astype(int)
    d=np.full(w*h,np.inf,np.float32); np.minimum.at(d,i,z); near=z<d[i]+.03; a=np.bincount(i[near],z[near],w*h); n=np.bincount(i[near],minlength=w*h)
    with np.errstate(all='ignore'): m=(a/n).reshape(h,w)
    return m
names={im.name.split('/')[-1]:im for im in rec.images.values()}
print('photos placed',len(names),'of 76; details',len(rec.points3D),'error px %.2f'%rec.compute_mean_reprojection_error())
pts=[(i,p) for i,p in rec.points3D.items() if p.track.length()>=5 and p.error<1.2]
pick=rng.choice(len(pts),min(40000,len(pts)),replace=False); byimg={}
for a in pick:
    i,p=pts[a]; e=p.track.elements; o=e[rng.integers(len(e))]; byimg.setdefault(o.image_id,[]).append((i,o.point2D_idx))
P=[];Q=[];W=[]
def triangulate(i,without):
    A=[];B=[]
    for o in rec.points3D[i].track.elements:
        if o.image_id==without: continue
        im=rec.images[o.image_id]; g=im.cam_from_world() if callable(im.cam_from_world) else im.cam_from_world; R=g.rotation.matrix(); c=-R.T@g.translation
        r=R.T@np.append(rec.cameras[im.camera_id].cam_from_img(im.points2D[o.point2D_idx].xy),1); z=np.linalg.norm(rec.points3D[i].xyz-c); r/=np.linalg.norm(r); M=(np.eye(3)-np.outer(r,r))/z**2; A.append(M); B.append(M@c)
    return np.linalg.solve(sum(A),sum(B))
for iid,lst in byimg.items():
    nm=rec.images[iid].name.split('/')[-1]; R,t,c=ref[nm]; D=depth_map(R,t); uv=np.array([rec.images[iid].points2D[k].xy for _,k in lst]); r=to_ray(uv,c)
    a=((r[:,1]+.8)/CELL).astype(int); b=((r[:,0]+1.1)/CELL).astype(int); ok=(a>3)&(b>3)&(a<D.shape[0]-4)&(b<D.shape[1]-4)
    for (i,_),ra,y,x,g in zip(lst,r,a,b,ok):
        if not g: continue
        w=D[y-2:y+3,x-2:x+3]; 
        if np.isfinite(w).sum()<12: continue
        # a smooth, unbroken bit of wall: fit a plane to 1/depth
        yy,xx=np.mgrid[-2:3,-2:3]; f=np.isfinite(w); M=np.c_[xx[f],yy[f],np.ones(f.sum())]; s,res,_,_=np.linalg.lstsq(M,1/w[f],rcond=None); e=abs(1/(M@s)-w[f])
        if e.max()>.03: continue
        z=1/s[2]; Q.append(R.T@(ra*z-t)); P.append(triangulate(i,iid)); W.append(z)
P,Q,W=np.array(P),np.array(Q),np.array(W); print('compared',len(P),'distance from the camera, median %.1f m'%np.median(W),'extent',(Q.max(0)-Q.min(0)).round(1)); np.savez(S/f'pairs{sys.argv[2]}.npz',P=P,Q=Q,W=W)
