import sys;sys.path.insert(0,'C:/Users/YOURNAME/Desktop/Output/CarMods/M2-G87-Cypher/v7-2026-12-24/checks')
import zdr;zdr.DR=True
from zdr import *
from raster import fill
from PIL import Image
from rcol import view
def rd(p):
    import types
    ns=dict(zdr.__dict__);src=zdr.src.replace("v=None","v=None");exec(src,ns);ns['DR']=True;return ns['read'](p)
R=[]
for n in('_hi','_mid',''):
    F=rd(Path('rimout')/f'rim_uni_00_sports_003{n}.zdr')
    for s in F.sec:
        T=s.pos[s.T].astype(float);a=s.ch[24][:,3][s.T[:,0]];C=np.where((a==241)[:,None],[.95,.95,1],np.where((a==239)[:,None],[.3,.25,.2],[.22,.22,.24]))
        g=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-15
        u=s.ch[4].copy().view('<u4')[:,0].astype('i8');x=(u&1023)/1023*2-1;y=(u>>10&1023)/1023*2-1;z=1-abs(x)-abs(y);X=np.where(z<0,(1-abs(y))*np.where(x>=0,1,-1),x);Y=np.where(z<0,(1-abs(x))*np.where(y>=0,1,-1),y);N=np.stack([X,Y,z],1);N/=np.linalg.norm(N,axis=1,keepdims=True)
        print(n,s.level,'v',s.n,'t',len(s.T),'normal agreement 1/5/50%',np.percentile((N[s.T].mean(1)*g).sum(1),[1,5,50]).round(2),'silver share of front',round(float((a==241).mean()),3),s.pos.min(0).round(3),s.pos.max(0).round(3),sorted({F.names[j] for j in s.js}))
        R.append(np.concatenate([view(T,C,y_,W=440) for y_ in(0,35)],0))
Image.fromarray((np.concatenate(R,1)*255).astype('u1')).save('shots/m2rim.png')
