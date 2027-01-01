"""Puts the laser scans of the public data set into one file."""
import numpy as np, re, sys
S=sys.argv[1]; d=S+'/eth3d/facade_dslr_scan_eval/facade/dslr_scan_eval/'
t=open(d+'scan_alignment.mlp').read(); out=[]
for name,mat in re.findall(r'filename="(scan\d\.ply)">\s*<MLMatrix44>(.*?)</MLMatrix44>',t,re.S):
    M=np.array(mat.split(),float).reshape(4,4)
    raw=open(d+name,'rb').read(); h=raw.index(b'end_header\n')+11; head=raw[:h].decode(); n=int(re.search(r'element vertex (\d+)',head).group(1))
    props=re.findall(r'property (\w+) (\w+)',head.split('element camera')[0]); print(name,n,props)
    ty={'float':'<f4','uchar':'u1','uint':'<u4','int':'<i4'}; dt=np.dtype([(b,ty[a]) for a,b in props]); v=np.frombuffer(raw,dt,n,h)
    P=np.c_[v['x'],v['y'],v['z']].astype(np.float64); out.append((P@M[:3,:3].T+M[:3,3]).astype(np.float32))
P=np.vstack(out); print(len(P),P.min(0),P.max(0)); np.save(S+'/scan.npy',P)
