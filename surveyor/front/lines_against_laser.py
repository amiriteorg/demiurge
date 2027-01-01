"""The lines against the laser scan. A side in the scan: where the wall steps back by more than 5 cm."""
import sys, json, numpy as np
from pathlib import Path
S=Path(sys.argv[1]); M=sys.argv[2]; f=S/(sys.argv[3] if len(sys.argv)>3 else f'windows-{M}.json'); W=json.load(open(f)); w=np.load(S/f'wall-{M}.npz'); a,e,n=w['a'],w['e'],w['n']
q=np.load(S/'scan.npy'); d=(q-a)@n.astype(np.float32); k=(d>-.6)&(d<.12); q=q[k]; d=d[k]; u=(q-a)@e.astype(np.float32); z=q[:,2]
print('scan points near the wall',len(q)); allL=[];res=[]
def laser(x,lo,hi,left):
    """where the wall steps back: by slices of 10 cm of height"""
    s=-1 if left else 1     # wall lies on side s of the edge
    k=(abs(u-x)<.15)&(z>lo)&(z<hi); U,D,Z=(u[k]-x)*s,d[k],z[k]; out=[]
    for zz in np.arange(lo,hi-.05,.1):
        m=(Z>zz)&(Z<zz+.1); uu,dd=U[m],D[m]; far=(uu>.05)
        if far.sum()<20: continue
        face=np.median(dd[far&(dd>-.06)]) if (far&(dd>-.06)).sum()>10 else np.nan; dd=dd-face
        wall=uu[abs(dd)<.02]; back=uu[(dd<-.05)]
        if len(wall)<20 or len(back)<5: continue
        near=np.quantile(wall,.005); gap=np.diff(np.sort(wall)[:40]).max() if len(wall)>40 else 9
        jamb=uu[(dd<-.05)&(dd>-.15)]; out.append((near,np.median(jamb) if len(jamb)>=8 else np.nan,gap))
    if len(out)<4: return None
    o=np.array(out); return x+s*np.median(o[:,0]), (x+s*np.nanmedian(o[:,1]) if np.isfinite(o[:,1]).sum()>=4 else np.nan), len(o), 1000*np.median(abs(o[:,0]-np.median(o[:,0])))
for o in W:
    top=min(o['top'][0][1],o['top'][-1][1]); lo,hi=o['low']+.45,top-.15; r=[]
    for sd in ('left','right'):
        L=laser(o[sd]['x'],lo,hi,sd=='left'); r.append(L)
    c=(o['left']['x']+o['right']['x'])/2; t=f"at {c:6.2f}, {(o['low']+top)/2:5.2f}: "
    for sd,L in zip(('left','right'),r): t+=f"{sd} "+(f"{1000*(o[sd]['x']-L[0]):+6.1f} mm (jamb face {1000*(o[sd]['x']-L[1]):+6.1f}; {L[2]} slices, spread {L[3]:.1f})  " if L else 'no scan  ')
    if all(r): t+=f"width off {1000*((o['right']['x']-o['left']['x'])-(r[1][0]-r[0][0])):+6.1f}"
    print(t); res.append((r,o))
E0=np.array([1000*(o[s]['x']-L[0]) for r,o in res for s,L in zip(('left','right'),r) if L]); E1=np.array([1000*(o[s]['x']-L[1]) for r,o in res for s,L in zip(('left','right'),r) if L and np.isfinite(L[1])])
B=np.array([1000*((o['right']['x']-o['left']['x'])-(r[1][0]-r[0][0])) for r,o in res if all(r)])
for lab,E in (('sides against the last bit of wall',E0),('sides against the jamb',E1),('width',B)): print(f'{lab}: n {len(E)}  half within {np.median(abs(E)):.1f}  nine of ten within {np.quantile(abs(E),.9):.1f}  worst {abs(E).max():.1f}  mean {E.mean():+.1f}')
