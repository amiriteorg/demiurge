"""Puts our model into the same place and size as the lines (metres, same corner, z up), and takes the lens bend out of the photos for the splat program."""
import sys,numpy as np,pycolmap,shutil
from pathlib import Path
S=Path(sys.argv[1]);M=sys.argv[2]; T=np.load(S/'place.npz'); w=np.load(S/f'wall-{M}.npz'); a,e,n=w['a'],w['e'],w['n']; B=np.stack([e,-n,np.array([0,0,1.])]); o=a+w['x0']*e; o[2]=w['z0']
s=float(T['s']); R=B@T['R']; t=B@(T['t']-o); rec=pycolmap.Reconstruction(S/'sfm'/M); rec.transform(pycolmap.Sim3d(s,pycolmap.Rotation3d(R),t)); print('det',np.linalg.det(R))
d=S/'splat'; shutil.rmtree(d,ignore_errors=True); (d/'model').mkdir(parents=True); rec.write(d/'model')
u=pycolmap.UndistortCameraOptions(); u.max_image_size=1600; pycolmap.undistort_images(d/'set',d/'model',S/'eth3d/facade_dslr_jpg/facade/images',undistort_options=u)
r=pycolmap.Reconstruction(d/'set/sparse'); print(r.num_images(),[ (c.model,c.width,c.height) for c in r.cameras.values()]); X=np.array([p.xyz for p in r.points3D.values()]); print(np.percentile(X,[2,50,98],axis=0).round(1))
