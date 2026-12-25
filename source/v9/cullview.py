import sys;sys.path.insert(0,sys.argv[1])
from pathlib import Path
import numpy as np
from reader import read,chain
from raster import fill
from PIL import Image
def scene(F,lv,act):
    P=[];C=[]
    for s in F.sec:
        if s.n<2 or s.level!=lv:continue
        p=s.pos.copy()
        for b,(ax,deg) in act.items():
            if b not in F.names:continue
            k=np.isin(s.js,chain(F,b));o=F.piv[F.names.index(b)];q=p[k]-o;a=np.radians(deg);ax_=np.array(ax,float);p[k]=o+q*np.cos(a)+np.cross(ax_,q)*np.sin(a)+(q@ax_)[:,None]*ax_*(1-np.cos(a))
        if s.fam=='0xfa9cc069':continue
        nm=np.array(F.names)[s.js[s.T[:,0]]].astype(str);n=len(nm);col=np.tile([.62,.64,.7],(n,1))
        if s.fam=='0x4aa38282':col[:]=[.45,.55,.85]
        if s.fam=='0x389206d1':
            c=s.ch[24][s.T[:,0],2];col[c==5]=[.9,.1,.1];col[c==6]=[1,.6,0];col[c==255]=[.85,.95,1]
        col[np.char.startswith(nm,'wheel')]=[.3,.3,.32];col[nm=='steeringwheel']=[.2,.2,.2]
        P.append(p[s.T]);C.append(col)
    return np.concatenate(P),np.concatenate(C)
def view(T,C,cam,at,W=800,H=540,fov=36):
    cam,at=np.array(cam,float),np.array(at,float);f=at-cam;f/=np.linalg.norm(f);r=np.cross(f,[0,0,1.]);r/=np.linalg.norm(r);u=np.cross(r,f)
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-12
    q=T-cam;z=q@f;s=W/2/np.tan(np.radians(fov/2));k=(z>.05).all(1)&(((cam-T[:,0])*n).sum(1)>0);p=np.stack([W/2+q[k]@r*s/z[k],H/2-q[k]@u*s/z[k]],-1)
    lit=.3+.7*np.abs(n[k]@np.array([.35,.45,.82]));img=np.ones((H,W,3))*np.array([1,.75,.95]);zb=np.full((H,W),1e9);fill(img,zb,p,z[k],np.clip(C[k]*lit[:,None],0,1),W,H);return Image.fromarray((img*255).astype('u1'))
A={'door_dside_f':((0,0,1),-62),'door_pside_f':((0,0,1),62),'bonnet':((1,0,0),50),'boot':((1,0,0),-60)}
V=[((-4.0,-2.4,1.6),(-.6,.1,.35)),((-1.8,-4.6,1.9),(0,-1.7,.5)),((-2.2,4.8,2.2),(0,1.4,.5)),((-1.5,-.3,1.0),(.2,.0,.5))]
t,lv=(sys.argv[3].split(':')+['0'])[:2];cols=[Path(x) for x in sys.argv[4:]]
o=Image.new('RGB',(800*len(cols),540*len(V)))
for i,d in enumerate(cols):
    T,C=scene(read(d/(t+'.zft')),int(lv),A)
    for j,(c,a) in enumerate(V):o.paste(view(T,C,c,a,fov=60 if j==3 else 36),(800*i,540*j))
o.save(sys.argv[2])
