"""Test 2, step 2: size from five made-up laser shots, then errors against the scan. Writes place.npz, which puts our model into the scan's coordinates."""
import sys, numpy as np, pycolmap
from pathlib import Path
S=Path(sys.argv[1]); z=np.load(S/f'pairs{sys.argv[2]}.npz'); P,Q,W=z['P'],z['Q'],z['W']; rng=np.random.default_rng(int(sys.argv[3]) if len(sys.argv)>3 else 0)
def fit(P,Q,scale=False):
    a,b=P.mean(0),Q.mean(0); u,d,vt=np.linalg.svd((P-a).T@(Q-b)); D=np.diag([1,1,np.sign(np.linalg.det(vt.T@u.T))]); R=vt.T@D@u.T; s=(d*np.diag(D)).sum()/((P-a)**2).sum() if scale else 1; return s,R,b-s*R@a
# a first free fit, only to throw out wrong pairs (the scan hit a tree, glass...)
k=np.ones(len(P),bool)
for _ in range(15):
    s,R,t=fit(P[k],Q[k],True); e=np.linalg.norm(s*P@R.T+t-Q,axis=1); k=e<max(5*np.median(e[k]),.04)
best=s; print(f'kept {k.sum()} of {len(P)} ({100*k.mean():.0f} %); best size from everything: {s:.6f}')
# five made-up shots: distance from a photo to a spot on the wall, in our model and in the scan
rec=pycolmap.Reconstruction(S/'sfm'/sys.argv[2]); C=np.array([(im.projection_center() if callable(im.projection_center) else im.projection_center) for im in rec.images.values()])
idx=np.flatnonzero(k); res=[]
for trial in range(200):
    zero=rng.normal(0,.001); r=[]
    for _ in range(5):
        i=rng.choice(idx); c=C[rng.integers(len(C))]; true=np.linalg.norm(best*R@c+t-Q[i]); r.append((true+zero+rng.normal(0,.0015))/np.linalg.norm(c-P[i]))
    res.append(np.median(r))
res=np.array(res); print('error in size from five shots, %%: median %.3f, 95 %% below %.3f'%(100*np.median(abs(res/best-1)),100*np.quantile(abs(res/best-1),.95)))
s=res[0]; print('the one used here: %.3f %%'%(100*(s/best-1)))
_,R,t=fit(s*P[k],Q[k]); X=s*P@R.T+t; e3=X-Q
# nearest surface: along the local normal of the scan
from scipy.spatial import cKDTree
scan=np.load(S/'scan.npy'); lo,hi=Q.min(0)-.3,Q.max(0)+.3; scan=scan[((scan>lo)&(scan<hi)).all(1)]; T=cKDTree(scan); n=6000; pick=rng.choice(len(X),min(n,len(X)),replace=False)
d=[]
for i in pick:
    j=T.query_ball_point(X[i],.06)
    if len(j)<12: d.append(np.nan); continue
    q=scan[j].astype(float); c=q.mean(0); u,sv,vt=np.linalg.svd(q-c,full_matrices=False); d.append(abs((X[i]-c)@vt[2]))
d=np.array(d); print('spots with scan within 6 cm: %.0f %%'%(100*np.isfinite(d).mean())); d=d[np.isfinite(d)]; print('to the scanned surface, mm: half %.1f, nine of ten %.1f, 95 %% %.1f'%tuple(1000*np.quantile(d,[.5,.9,.95])))
print('to the same spot, mm: half %.1f, nine of ten %.1f'%tuple(1000*np.quantile(np.linalg.norm(e3[k],axis=1),[.5,.9])))
def dist(lo,hi,use,n=400000):
    i,j=rng.choice(use,n),rng.choice(use,n); a=np.linalg.norm(Q[i]-Q[j],axis=1); m=(a>lo)&(a<hi); i,j=i[m],j[m]; b=np.linalg.norm(X[i]-X[j],axis=1); return 1000*abs(b-a[m])
for lab,use in (('kept',idx),('kept, photo within 20 m',idx[W[idx]<20])):
    for lo,hi in ((.2,3),(3,10),(10,30)):
        x=dist(lo,hi,use); print(f'{lab:26s} {lo}-{hi} m: half {np.median(x):5.1f}  95 % {np.quantile(x,.95):5.1f} mm  ({len(x)})')
np.savez(S/'place.npz',s=s,R=R,t=t)
