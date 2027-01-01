"""Finds the windows in the true-scale picture. Photos only; never reads the laser scan.

Rough: a window is a place where the wall isn't: the photos disagree there (glass, and everything behind the wall), or it has no brick pattern.
Fine: a side is placed with the photos taken from beyond that side. In those, the edge of the wall hides the jamb, so wall and window meet in one sharp line."""
import sys, json, numpy as np, cv2
from pathlib import Path
S=Path(sys.argv[1]); M=sys.argv[2]; w=np.load(S/f'wall-{M}.npz'); MM=float(w['MM']); pic=cv2.imread(str(S/f'wall-{M}.png')); H,W=pic.shape[:2]
V=np.load(S/f'views-{M}.npy',mmap_mode='r'); info=np.load(S/f'viewinfo-{M}.npz'); seen=np.unpackbits(info['seen'],axis=-1)[...,:W].astype(bool); cam=info['cam']; x0,z1=float(w['x0']),float(w['z1'])
px=lambda mm:max(1,int(round(mm/MM))); k=lambda a,b:np.ones((px(b),px(a)),np.uint8)
L=cv2.cvtColor(pic,cv2.COLOR_BGR2LAB).astype(np.float32); dis=cv2.blur(np.nan_to_num(w['dis'],nan=1),(px(60),px(60)))
def spread(c,a,b): m=cv2.blur(c,(px(a),px(b))); return np.sqrt(np.maximum(cv2.blur(c*c,(px(a),px(b)))-m*m,0))
joint=spread(L[...,0],25,120)                                   # brick rows: light and dark within 12 cm of height
smooth=cv2.morphologyEx((joint<np.median(joint)*.5).astype(np.uint8),cv2.MORPH_OPEN,k(200,200))
notwall=((dis>1.5*np.median(dis)).astype(np.uint8)|smooth)
notwall=cv2.morphologyEx(notwall,cv2.MORPH_CLOSE,k(340,340)); notwall=cv2.morphologyEx(notwall,cv2.MORPH_OPEN,k(600,800))
n,lab,st,_=cv2.connectedComponentsWithStats(notwall); rough=[]
for i in range(1,n):
    x,y,a,b,area=st[i]
    if 600<a*MM<2600 and 900<b*MM<4200 and area>.8*a*b: rough.append([x,y,x+a,y+b,'seen'])
# houses repeat themselves: where a column and a row of windows cross, look there as well
if rough:
    mid=lambda r:((r[0]+r[2])/2,(r[1]+r[3])/2); cols=[];rows=[]
    for r in rough:
        for group,v in ((cols,0),(rows,1)):
            for g in group:
                if abs(np.mean([mid(q)[v] for q in g])-mid(r)[v])<px(500): g.append(r); break
            else: group.append([r])
    have=lambda c,r:any(abs(mid(q)[0]-c)<px(600) and abs(mid(q)[1]-r)<px(700) for q in rough)
    for g in cols:
        for h in rows:
            c,r=np.mean([mid(q)[0] for q in g]),np.mean([mid(q)[1] for q in h])
            if len(h)>=2 and len(g)>=1 and not have(c,r): a=np.median([q[2]-q[0] for q in h]); b=np.median([q[3]-q[1] for q in h]); rough.append([int(c-a/2),int(r-b/2),int(c+a/2),int(r+b/2),'repeats'])
def step(P,outward_first,least):
    """First clear step in a profile, from the wall's side. P: places x colours"""
    d=np.linalg.norm(cv2.GaussianBlur(P[:,None].astype(np.float32),(1,0),1.2,sigmaY=1.2)[:,0][2:]-cv2.GaussianBlur(P[:,None].astype(np.float32),(1,0),1.2,sigmaY=1.2)[:,0][:-2],axis=1)
    if not outward_first: d=d[::-1]
    if d.max()<least: return None,0
    i=next(i for i in range(1,len(d)-1) if d[i]>=.55*d.max() and d[i]>=d[i-1] and d[i]>=d[i+1]) if (d[1:-1].max()>=.55*d.max()) else int(d.argmax())
    i=min(max(i,1),len(d)-2); a,b,c=d[i-1],d[i],d[i+1]; o=.5*(a-c)/(a-2*b+c) if a-2*b+c else 0; i=i+float(np.clip(o,-.5,.5)); i=i if outward_first else len(d)-1-i
    return i+1+.5,float(d.max())                                # +1: the difference sits one further; +.5: middle of the pixel
def side(r,left):
    X=r[0] if left else r[2]; lo,hi=X-px(190),X+px(190); 
    if lo<0 or hi>W: return None
    ex=x0+X*MM/1000; off=(ex-cam[:,0]) if left else (cam[:,0]-ex); order=[i for i in np.argsort(off/cam[:,1]) if off[i]>.4]  # photos from beyond this side, nearest to straight on first
    got=[]
    for f in np.linspace(.2,.8,7):
        y=int(r[1]+f*(r[3]-r[1])); ya,yb=max(0,y-px(160)),min(H,y+px(160)); use=[i for i in order if seen[i,ya:yb,lo:hi].mean()>.99][:5]
        if len(use)<2 or yb-ya<px(150): continue
        P=np.median(np.stack([V[i,ya:yb,lo:hi] for i in use]).astype(np.float32),0); P=np.median(P,0) if False else P.mean(0); g,q=step(P,left,6)
        if g is not None: got.append((lo+g,q))
    if len(got)<3: return None
    g=np.array([a for a,_ in got]); m=np.median(g); ok=abs(g-m)<px(25)
    return dict(x=float(x0+g[ok].mean()*MM/1000),bands=int(ok.sum()),of=len(got),wobble_mm=float(MM*np.ptp(g[ok]))) if ok.sum()>=3 else None
def top(r,a,b):
    pa,pb=int((a-x0)*1000/MM),int((b-x0)*1000/MM); out=[]
    for f in np.linspace(.04,.96,13):
        c=pa+f*(pb-pa); ca,cb=int(max(pa+1,c-px(45))),int(min(pb-1,c+px(45))); ya,yb=max(0,r[1]-px(450)),min(H,r[1]+px(450))
        P=cv2.GaussianBlur(L[ya:yb,ca:cb].mean(1)[:,None],(1,0),.01,sigmaY=px(14))[:,0]; d=P[px(40):,0]-P[:-px(40),0]; i=int(d.argmin())
        if d[i]<-12: out.append((float(x0+(c+.5)*MM/1000),float(z1-(ya+i+px(20)+.5)*MM/1000)))
    if len(out)<7: return None
    o=np.array(out); A=np.c_[((o[:,0]-(a+b)/2))**2,o[:,0]-(a+b)/2,np.ones(len(o))]; keep=np.ones(len(o),bool)
    for _ in range(6): s=np.linalg.lstsq(A[keep],o[keep,1],rcond=None)[0]; e=abs(A@s-o[:,1]); keep=e<max(.02,2.5*np.median(e))
    bow=-s[0]*((b-a)/2)**2
    if not -.02<bow<.35*(b-a) or np.median(e[keep])>.02 or keep.sum()<7 or abs(s[1])>.05: return None   # not a lintel or an arch: a person has to look
    u=np.linspace(a,b,9); return [(float(q),float(s[0]*(q-(a+b)/2)**2+s[1]*(q-(a+b)/2)+s[2])) for q in u]
out=[]; wide=[]
for r in sorted(rough,key=lambda r:(r[4]!='seen',round(r[1]/px(1200)),r[0])):
    l,rr=side(r,True),side(r,False); name=f'{r[4]:8s} at {x0+(r[0]+r[2])/2*MM/1000:6.2f}, {z1-(r[1]+r[3])/2*MM/1000:5.2f}'
    if not l or not rr: print(name,'dropped: a side is not clear'); continue
    b=rr['x']-l['x']
    if r[4]=='repeats' and min(abs(b-q) for q in wide)>.05: print(name,'dropped: another width than its neighbours'); continue
    wide.append(b); t=top(r,l['x'],rr['x']); z_low=z1-r[3]*MM/1000; zt=z1-r[1]*MM/1000; out.append(dict(left=l,right=rr,top=t or [(l['x'],zt),(rr['x'],zt)],top_clear=bool(t),low=z_low,how=r[4]))
    print(f"{name}  wide {1000*b:6.0f} mm  top {max(z for _,z in out[-1]['top']):6.2f} {'' if t else '(unclear)'}  bands {l['bands']}/{l['of']} {rr['bands']}/{rr['of']}  wobble {l['wobble_mm']:.0f} {rr['wobble_mm']:.0f} mm")
json.dump(out,open(S/f'windows-{M}.json','w'),indent=1)
show=pic.copy()
for o in out:
    P=lambda x,z:(int((x-x0)*1000/MM),int((z1-z)*1000/MM))
    for s,c in (('left',(0,0,255)),('right',(0,0,255))): cv2.line(show,P(o[s]['x'],o['top'][0 if s=='left' else -1][1]),P(o[s]['x'],o['low']),c,5)
    cv2.polylines(show,[np.array([P(*q) for q in o['top']])],False,(0,0,255) if o['top_clear'] else (0,200,255),5)
cv2.imwrite(str(S/f'found-{M}.png'),cv2.resize(show,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA)); cv2.imwrite(str(S/'mask.png'),cv2.resize(notwall*255,None,fx=.3,fy=.3))
