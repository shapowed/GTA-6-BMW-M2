# lay each strip's points evenly along its own centreline, and number the lamp surface by distance along it
from lib import *
def mesh(F,n):
    N=np.array(F.names);P=[]
    for s in F.sec:
        if s.level==0 and s.fam=='0x3b27476':
            k=N[s.js]==n
            if k.any():
                T=s.T[k[s.T[:,0]]];tri=s.pos[T];a=.5*np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)
                P.append((tri,a))
    return np.concatenate([p for p,_ in P]),np.concatenate([a for _,a in P])
def order(n,q,ref):
    # position along the band, before measuring lengths
    x=np.abs(q[:,0]);z=q[:,2]
    if n.startswith('drlight'):
        cx,cz=ref;a=np.arctan2(z-cz,x-cx);return np.mod(a-np.pi*.28,2*np.pi)
    if n in('taillight_l','taillight_r'):
        a=np.arctan2(z-.503,x-.452);return -a
    return -x
def centre(n,F,c):
    tri,a=mesh(F,n);keep=a>2e-6
    # sample triangles densely so that long ones count along their whole length
    rng=np.random.default_rng(1);k=rng.choice(np.nonzero(keep)[0],60000,p=a[keep]/a[keep].sum());u=rng.random((60000,2));m=u.sum(1)>1;u[m]=1-u[m]
    q=tri[k,0]+u[:,:1]*(tri[k,1]-tri[k,0])+u[:,1:]*(tri[k,2]-tri[k,0])
    ax=np.abs(q[:,0]);ref=((ax.min()+ax.max())/2,q[:,2].min()+.62*np.ptp(q[:,2]))
    t=order(n,q,ref);o=np.argsort(t);B=60;C=np.array([q[i].mean(0) for i in np.array_split(o,B)])
    # split by equal arc rather than equal area: iterate once on the measured curve
    for _ in range(2):
        K=np.array([C[max(0,i-1):i+2].mean(0) if 0<i<len(C)-1 else C[i] for i in range(len(C))])
        L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(K,axis=0),axis=1))];C=np.array([[np.interp(v,L,K[:,j]) for j in range(3)] for v in np.linspace(0,L[-1],B)])
    L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]
    pts=np.array([[np.interp(v,L,C[:,j]) for j in range(3)] for v in (np.arange(c)+.5)/c*L[-1]])
    return pts,C,L
def param(q,C,L):
    A,B=C[:-1],C[1:];d=B-A;l2=(d*d).sum(1);out=[];D=[]
    for p in q:
        t=np.clip(((p-A)*d).sum(1)/l2,0,1);e=np.linalg.norm(A+t[:,None]*d-p,axis=1);i=np.argmin(e);out.append((L[i]+t[i]*(L[i+1]-L[i]))/L[-1]);D.append(e[i])
    return np.array(out),np.array(D)
if __name__=='__main__':
    F=read(Path('new7/cypher_hi.zft'));N=np.array(F.names)
    cnt=dict(drlight=27,indicator_lf=61,indicator_rf=61,indicator_lr=71,indicator_rr=71,taillight_l=112,taillight_r=112,taillight_m=31,taillight_m1=31)
    for n in STRIPS:
        c=cnt.get(n,27);p,C,L=centre(n,F,c)
        for s in F.sec:
            if s.level==0 and s.fam=='0x3b27476' and (N[s.js]==n).any():
                k=N[s.js]==n;t,D=param(s.pos[k],C,L);full=np.zeros(s.n);full[k]=t;Tk=s.T[k[s.T[:,0]]];sp=np.ptp(full[Tk],axis=1)
        print('%-13s length %.2f m biggest step %.0f mm | surface to centreline median %.0f max %.0f mm | widest triangle spans %.2f of the strip, over .2: %d'%(n,L[-1],1000*np.linalg.norm(np.diff(p,axis=0),axis=1).max(),1000*np.median(D),1000*D.max(),sp.max(),(sp>.2).sum()))
