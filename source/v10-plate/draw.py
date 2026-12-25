from common import *
from PIL import Image,ImageDraw
def raster(F,view,W,H,colour,level=0,keepT=None):
    """z-buffered view; view=(cam,at,fov). colour(s)->(n,3) per triangle. Back faces hidden."""
    cam,at,fov=view;cam=np.array(cam,float);d=np.array(at,float)-cam;d/=np.linalg.norm(d);r=np.cross(d,[0,0,1]);r/=np.linalg.norm(r);u=np.cross(r,d)
    f=W/2/np.tan(np.radians(fov/2));img=np.full((H,W,3),(120,130,145),float);zb=np.zeros((H,W))
    for s in F.sec:
        if s.level!=level or s.n<3: continue
        P=s.pos[s.T];N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
        q=P-cam;z=q@d;ok=(z>.05).all(1)&(((P[:,0]-cam)*N).sum(1)<0)
        if not ok.any(): continue
        C=colour(s)*(.45+.55*np.abs(N@np.array([.2,-.75,.63])))[:,None]
        X=W/2+f*(q@r)/np.where(z>.05,z,1);Y=H/2-f*(q@u)/np.where(z>.05,z,1)
        for t in np.nonzero(ok)[0]:
            x,y,w=X[t],Y[t],1/z[t]
            x0,x1=max(int(x.min()),0),min(int(x.max())+2,W);y0,y1=max(int(y.min()),0),min(int(y.max())+2,H)
            if x0>=x1 or y0>=y1: continue
            gx,gy=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5)
            ar=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
            if abs(ar)<1e-9: continue
            a=((x[1]-gx)*(y[2]-gy)-(x[2]-gx)*(y[1]-gy))/ar;b=((x[2]-gx)*(y[0]-gy)-(x[0]-gx)*(y[2]-gy))/ar;c=1-a-b
            iz=a*w[0]+b*w[1]+c*w[2];m=(a>=-1e-4)&(b>=-1e-4)&(c>=-1e-4)&(iz>zb[y0:y1,x0:x1])
            zb[y0:y1,x0:x1][m]=iz[m];img[y0:y1,x0:x1][m]=C[t]
    return Image.fromarray(img.clip(0,255).astype('u1'))
