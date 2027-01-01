"""A true-scale picture of the main wall, 5 mm per pixel, from the photos and our own model only.

picture.py WORK 0         follows the bulges of the wall
picture.py WORK 0 flat    the first try, on a flat plane"""
import sys, numpy as np, cv2, pycolmap, json
from pathlib import Path
S=Path(sys.argv[1]); rec=pycolmap.Reconstruction(S/'sfm'/sys.argv[2]); T=np.load(S/'place.npz'); s,R0,t0=float(T['s']),T['R'],T['t']  # our model to metres, z up
img=S/'eth3d/facade_dslr_jpg/facade/images'; MM=5.  # mm per pixel
WHERE=len(sys.argv)>3 and sys.argv[3] or sys.argv[2]
X=np.array([s*R0@p.xyz+t0 for p in rec.points3D.values() if p.track.length()>=4 and p.error<1.5])
# main wall: the upright plane with most details
rng=np.random.default_rng(1); best=(0,None)
for _ in range(4000):
    a,b=X[rng.choice(len(X),2,False)]; n=np.cross(b-a,[0,0,1.]); 
    if np.linalg.norm(n)<2: continue
    n/=np.linalg.norm(n); k=(abs((X-a)@n)<.03).sum()
    if k>best[0]: best=(k,(n,a))
n,a=best[1]
for _ in range(5):
    w=X[abs((X-a)@n)<.03]; c=w.mean(0); u,_,vt=np.linalg.svd((w-c)[:,:2],full_matrices=False); d=vt[0]; n=np.array([-d[1],d[0],0]); a=c
cam=np.array([s*R0@(im.projection_center() if callable(im.projection_center) else im.projection_center)+t0 for im in rec.images.values()])
if np.median((cam-a)@n)<0: n=-n
e=np.cross([0,0,1.],n)  # to the right when you look at the house
w=X[abs((X-a)@n)<.03]; u=(w-a)@e; x0,x1=np.percentile(u,[.5,99.5]); z0,z1=np.percentile(w[:,2],[.5,99.5]); z0-=.3; z1+=.3
print('wall: details',len(w),'width %.1f height %.1f m'%(x1-x0,z1-z0),'spread of details about it %.1f mm'%(1000*np.median(abs((w-a)@n))))
W,H=int((x1-x0)*1000/MM),int((z1-z0)*1000/MM); gx,gz=np.meshgrid(x0+(np.arange(W)+.5)*MM/1000,z1-(np.arange(H)+.5)*MM/1000)
# an old wall isn't flat. Its own shape, from our own points: the middle depth within half a metre, smoothed. Three rounds, each keeps what lies within 4 cm of the last shape
import scipy.ndimage as nd
SHAPE=np.zeros((H,W),np.float32)
if 'flat' not in sys.argv:
    D=(X-a)@n; U=(X-a)@e; Z=X[:,2]; A_,B_=np.meshgrid(np.arange(x0,x1+.5,.5),np.arange(z1,z0-.5,-.5)); g=np.zeros(A_.shape); keep=(U>x0-1)&(U<x1+1)&(Z>z0-1)&(Z<z1+1)&(abs(D)<.15); D,U,Z=D[keep],U[keep],Z[keep]
    for lim in (.06,.045,.03):
        at=nd.map_coordinates(g,[(z1-Z)/.5,(U-x0)/.5],order=1,mode='nearest'); k=abs(D-at)<lim; num_=np.zeros(g.shape); val=np.zeros(g.shape)
        for i in np.ndindex(g.shape):
            m=k&(abs(U-A_[i])<.5)&(abs(Z-B_[i])<.5)
            if m.sum()>=8: val[i]=np.median(D[m]); num_[i]=min(m.sum(),60)
        g=nd.gaussian_filter(val*num_,.8)/np.maximum(nd.gaussian_filter(num_,.8),1e-3)
    SHAPE=nd.map_coordinates(g,[(z1-gz)/.5,(gx-x0)/.5],order=1,mode='nearest').astype(np.float32); print('the wall bulges from %.0f to %.0f mm'%(1000*SHAPE.min(),1000*SHAPE.max()))
G=a+SHAPE[...,None]*n+gx[...,None]*e+(gz-a[2])[...,None]*np.array([0,0,1.])
views=[]
for im in rec.images.values():
    g=im.cam_from_world() if callable(im.cam_from_world) else im.cam_from_world; R=g.rotation.matrix(); C=s*R0@(-R.T@g.translation)+t0; Rm=R@R0.T
    views.append((im,Rm,C))
stack=[]
for im,Rm,C in views:
    v=G[::40,::40]-C; r=np.linalg.norm(v,axis=-1); cosw=-(v@n)/r; q=v@Rm.T; z=q[...,2]; cam_=rec.cameras[im.camera_id]; f=cam_.params[0]
    good=(z>1)&(abs(q[...,0]/z)<cam_.width/2/f)&(abs(q[...,1]/z)<cam_.height/2/f)
    if good.mean()<.02 or np.median(cosw[good])<.35: continue
    stack.append((float((cosw[good]/r[good]).mean()*good.mean()**.5),im,Rm,C))
stack.sort(key=lambda x:-x[0]); stack=stack[:40]; print('photos used for the picture',len(stack))
col=np.zeros((len(stack),H,W,3),np.uint8); wt=np.zeros((len(stack),H,W),np.float32)
for k,(sc,im,Rm,C) in enumerate(stack):
    I=cv2.imread(str(img/im.name)); cam_=rec.cameras[im.camera_id]
    v=(G-C).astype(np.float32); r=np.linalg.norm(v,axis=-1); cosw=-(v@n.astype(np.float32))/r; q=v@Rm.T.astype(np.float32); z=np.maximum(q[...,2],.1); x,y=q[...,0]/z,q[...,1]/z; r2=x*x+y*y
    p=list(cam_.params)+[0]*(12-len(cam_.params)); fx,fy,cx,cy,k1,k2,p1,p2,k3,k4,k5,k6=p; D=(1+k1*r2+k2*r2**2+k3*r2**3)/(1+k4*r2+k5*r2**2+k6*r2**3)
    mx=(fx*(x*D+2*p1*x*y+p2*(r2+2*x*x))+cx-.5).astype(np.float32); my=(fy*(y*D+p1*(r2+2*y*y)+2*p2*x*y)+cy-.5).astype(np.float32)
    ok=(q[...,2]>1)&(r2<.9)&(mx>5)&(my>5)&(mx<cam_.width-6)&(my<cam_.height-6)
    col[k]=cv2.remap(I,mx,my,cv2.INTER_LINEAR); wt[k]=np.where(ok,(cosw/r)**2,0)
np.save(S/f'views-{WHERE}.npy',col); np.savez(S/f'viewinfo-{WHERE}.npz',seen=np.packbits(wt>0,axis=-1),cam=np.array([[(C-a)@e,(C-a)@n,C[2]] for _,_,_,C in stack]),name=[im.name for _,im,_,_ in stack])
# the picture: for each spot, the middle value of the twelve photos that see it best. And how much those photos disagree: little on the wall, much on anything in front of it or behind it
pic=np.zeros((H,W,3),np.uint8); dis=np.full((H,W),np.nan,np.float32); num=np.zeros((H,W),np.uint8); spr=dis.copy()
gain=np.ones(len(stack))
for y in range(0,H,64):
    w_=wt[:,y:y+64]; o=np.argsort(-w_,axis=0)[:12]; c=np.take_along_axis(col[:,y:y+64],o[...,None],0).astype(np.float32); c[np.take_along_axis(w_,o,0)<=0]=np.nan
    with np.errstate(all='ignore'):
        import warnings; warnings.simplefilter('ignore')
        m=np.nanmedian(c,0); g=c.mean(-1); gm=np.nanmedian(g,0); d=np.nanmedian(abs(g-gm),0); h=np.sort(g,0); cnt=np.isfinite(g).sum(0); pick_=lambda f:np.take_along_axis(h,np.clip((f*(cnt-1)).round().astype(int),0,None)[None],0)[0]; sp=pick_(.9)-pick_(.1); spr[y:y+64]=sp/np.maximum(gm,12)
    pic[y:y+64]=np.nan_to_num(m); dis[y:y+64]=d/np.maximum(gm,12); num[y:y+64]=np.isfinite(g).sum(0)
cv2.imwrite(str(S/f'wall-{WHERE}.png'),pic); np.savez(S/f'wall-{WHERE}.npz',a=a,e=e,n=n,x0=x0,x1=x1,z0=z0,z1=z1,dis=dis,num=num,spr=spr,MM=MM,shape=SHAPE); print('picture',pic.shape,'median disagreement',np.nanmedian(dis))
