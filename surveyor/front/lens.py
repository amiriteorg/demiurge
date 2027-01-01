"""What error is left in the lens after nine numbers describe it? Writes two more models: sfm/full with 12 numbers, sfm/map with a map of the rest."""
import sys,numpy as np,pycolmap,os
S=sys.argv[1]
def field(rec,half=None):
    uv=[];r=[];who=[]
    for im in rec.images.values():
        cam=rec.cameras[im.camera_id]; g=im.cam_from_world() if callable(im.cam_from_world) else im.cam_from_world
        pts=[(p.xy,p.point3D_id) for p in im.points2D if p.has_point3D()]; xy=np.array([a for a,_ in pts]); X=np.array([rec.points3D[i].xyz for _,i in pts]); q=X@g.rotation.matrix().T+g.translation
        pr=np.array([cam.img_from_cam(v) for v in q]) ; uv.append(xy); r.append(xy-pr); who.append(np.full(len(xy),im.image_id))
    return np.vstack(uv),np.vstack(r),np.concatenate(who)
def grid(uv,r,nx=18,ny=12):
    i=(uv[:,1]/4032*ny).astype(int).clip(0,ny-1)*nx+(uv[:,0]/6048*nx).astype(int).clip(0,nx-1); n=np.bincount(i,minlength=nx*ny); m=np.stack([np.bincount(i,r[:,a],nx*ny)/np.maximum(n,1) for a in (0,1)],1); return m,n
def report(rec,lab):
    uv,r,w=field(rec); ids=np.unique(w); a=np.isin(w,ids[::2]); ma,na=grid(uv[a],r[a]); mb,nb=grid(uv[~a],r[~a]); k=(na>60)&(nb>60)
    both=(ma[k]*mb[k]).sum(1).mean()   # what two halves of the photos share is the lens, not noise
    print(f'{lab}: residual {np.sqrt((r**2).sum(1).mean()/2):.2f} px per axis; shared pattern {np.sqrt(max(both,0)/2):.3f} px per axis ({k.sum()} cells)',flush=True)
rec=pycolmap.Reconstruction(S+'/sfm/0'); report(rec,'9-number lens'); c=list(rec.cameras.values())[0]; print(c)
rec2=pycolmap.Reconstruction(S+'/sfm/0')
for cid,c in rec2.cameras.items():
    p=c.params; c2=pycolmap.Camera(camera_id=cid,model='FULL_OPENCV',width=c.width,height=c.height,params=list(p[:8])+[0,0,0,0]); c.model=c2.model; c.params=c2.params
o=pycolmap.BundleAdjustmentOptions(); o.refine_principal_point=True; o.refine_extra_params=True; o.refine_focal_length=True
try: o.ceres.solver_options.max_num_iterations=200
except Exception: pass
pycolmap.bundle_adjustment(rec2,o); os.makedirs(S+'/sfm/full',exist_ok=True); rec2.write(S+'/sfm/full'); report(rec2,'12-number lens, centre free')
# the map: take the shared pattern out of the photos' details, solve again
rec3=pycolmap.Reconstruction(S+'/sfm/full'); uv,r,w=field(rec3)
import scipy.interpolate as I
from scipy.ndimage import gaussian_filter
nx,ny=24,16; i=(uv[:,1]/4032*ny).astype(int).clip(0,ny-1),(uv[:,0]/6048*nx).astype(int).clip(0,nx-1); n=np.zeros((ny,nx)); np.add.at(n,i,1); F=[]
for a in (0,1):
    m=np.zeros((ny,nx)); np.add.at(m,i,np.clip(r[:,a],-1.5,1.5)); F.append(gaussian_filter(m,.8)/np.maximum(gaussian_filter(n,.8),5))
f=[I.RegularGridInterpolator(((np.arange(ny)+.5)*4032/ny,(np.arange(nx)+.5)*6048/nx),F[a],bounds_error=False,fill_value=None) for a in (0,1)]
for im in rec3.images.values():
    for p in im.points2D:
        if p.has_point3D(): q=p.xy.copy(); p.xy=q-np.array([f[0]((q[1],q[0])),f[1]((q[1],q[0]))]).ravel()
pycolmap.bundle_adjustment(rec3,o); report(rec3,'12 numbers and the map'); os.makedirs(S+'/sfm/map',exist_ok=True); rec3.write(S+'/sfm/map')
