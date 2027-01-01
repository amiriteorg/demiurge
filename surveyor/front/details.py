"""Finds up to 9,000 details in each photo (SIFT)."""
import cv2,numpy as np,sys,glob,os,time
from multiprocessing import Pool
S=sys.argv[1]; fs=sorted(glob.glob(S+'/eth3d/facade_dslr_jpg/facade/images/dslr_images/*.JPG')); os.makedirs(S+'/sfm/f',exist_ok=True)
def one(f):
    cv2.setNumThreads(1); g=cv2.imread(f,0); s=cv2.SIFT_create(nfeatures=9000,contrastThreshold=.02)
    k,d=s.detectAndCompute(g,None); d=np.sqrt(d/(d.sum(1,keepdims=True)+1e-9)); d=np.clip(np.round(512*d),0,255).astype(np.uint8)
    kp=np.array([[a.pt[0]+.5,a.pt[1]+.5,a.size/2,np.radians(a.angle)] for a in k],np.float32)
    np.savez(S+'/sfm/f/'+os.path.basename(f)+'.npz',k=kp,d=d); return len(kp)
if __name__=='__main__':
    t=time.time()
    with Pool(6) as p: n=p.map(one,fs,chunksize=2)
    print(len(n),min(n),max(n),time.time()-t)
