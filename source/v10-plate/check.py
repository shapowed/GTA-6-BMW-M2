"""Re-reads v9 and the new files and lists what differs; draws plate.png."""
from common import *
from draw import raster
from build import joaat,tag,POS,LEAN
from PIL import Image,ImageDraw
import math
for f in FILES:
    A=read(V9/(f+'.zft'));B=read(HERE/(f+'.zft'))
    a=(V9/(f+'.zft')).read_bytes();b=(HERE/(f+'.zft')).read_bytes()
    d=B.d;u=lambda o:st.unpack_from('<I',d,o)[0];P=lambda o:st.unpack_from('<Q',d,o)[0]-0x50000000
    print('==',f,'size',len(a),len(b),'same' if len(a)==len(b) else 'DIFFERENT','changed bytes',int((np.frombuffer(a,'u1')!=np.frombuffer(b,'u1')).sum()))
    An={n:i for i,n in enumerate(A.names)};Bn={n:i for i,n in enumerate(B.names)}
    print(' joint names gone',sorted(set(An)-set(Bn)),'new',sorted(set(Bn)-set(An)),'order: moved',[n for n in Bn if n in An and An[n]!=Bn[n]])
    pc=[n for n in Bn if n in An and (A.names[A.parent[An[n]]] if An[n] else None)!=(B.names[B.parent[Bn[n]]] if Bn[n] else None)]
    print(' parents changed',pc,' rest places changed',[n for n in Bn if n in An and np.abs(A.piv[An[n]]-B.piv[Bn[n]]).max()>1e-5])
    # geometry, by section
    assert len(A.sec)==len(B.sec);col={};other=[]
    for x,y in zip(A.sec,B.sec):
        assert (x.level,x.mat,x.n)==(y.level,y.mat,y.n) and np.array_equal(x.pos,y.pos)
        diff=np.nonzero((x.T!=y.T).any(1))[0]
        if len(diff):
            assert all(len(set(y.T[t]))==1 for t in diff);col[x.k]=len(diff)
        for c in x.ch:
            if c!=20 and not np.array_equal(x.ch[c],y.ch[c]): other.append((x.k,c))
        if 20 in x.ch:
            na=np.array(A.names)[x.J];nb=np.array(B.names)[y.J]
            W=x.W if x.W is not None else np.ones(na.shape)
            used=(W[:,:na.shape[1]]>0) if W.shape[1]>=na.shape[1] else np.ones(na.shape,bool)
            bad=(na!=nb)&used
            if bad.any(): other.append((x.k,'bone',int(bad.sum()),set(na[bad]),set(nb[bad])))
    print(' triangles hidden by section',col,' other geometry differences (incl. bone of each vertex, by name)',other)
    # joint
    i=Bn['plate_r'];bones=P(B.sk+40);n=len(B.names)
    M=np.frombuffer(d,'<f4',16,P(B.sk+56)+64*i).reshape(4,4).astype(float).copy();I=np.frombuffer(d,'<f4',16,P(B.sk+48)+64*i).reshape(4,4).astype(float).copy()
    M[:,3]=I[:,3]=(0,0,0,1);pp=B.names[B.parent[i]]
    W=M.copy();j=B.parent[i]
    while True:
        Mj=np.frombuffer(d,'<f4',16,P(B.sk+56)+64*j).reshape(4,4).astype(float).copy();Mj[:,3]=(0,0,0,1);W=W@Mj
        if j==0: break
        j=B.parent[j]
    print(' plate_r index',i,'parent',pp,'world',W[3,:3].round(4).tolist(),'up axis',W[2,:3].round(4).tolist(),'lean',round(math.degrees(math.atan2(W[2,1],W[2,2])),2),
          '| |inverse x world - I| =',float(np.abs(I@W-np.eye(4)).max().round(7)))
    # names and tags must be found through the game's own index
    base=P(B.sk+32);cap=u(B.sk+24)
    def find(k):
        s=k%cap
        while u(base+8*s)!=0xffffffff:
            if u(base+8*s)==k: return u(base+8*s+4)
            s=(s+1)%cap
    miss=[m for q,m in enumerate(B.names) if find(joaat(m))!=q or find(st.unpack_from('<H',d,bones+80*q+74)[0])!=q]
    print(' index lookups failing',miss,' plate_r by name/tag',find(joaat('plate_r')),find(tag('plate_r')))
    if f=='cypher':
        a_=P(P(160)+32)+48*i;h8=st.unpack_from('<8H',d,a_);print(' damage record: flags',h8[0],'parent',B.names[h8[1]],'group',h8[2],'cell',h8[4],'point',np.frombuffer(d,'<f4',3,a_+16).round(4).tolist())
# pictures
fake={x.k:(x.T!=y.T).any(1) for x,y in zip(read(V9/'cypher_hi.zft').sec,read(HERE/'cypher_hi.zft').sec)}
def colour(F):
    def c(s):
        b=F.names.index('boot');out=np.full((len(s.T),3),(150,152,158),float)
        out[s.js[s.T[:,0]]==b]=(195,198,205)
        out[fake[s.k]]=(255,255,255)          # exactly the triangles of the fake plate
        return out
    return c
t=math.radians(LEAN);up=np.array([0,math.sin(t),math.cos(t)]);p=np.array(POS)
corners=[p+np.array([x,0,0])+up*z for x,z in((-.143,.065),(.143,.065),(.143,-.065),(-.143,-.065))]
def project(q,view,W,H):
    cam,at,fov=view;cam=np.array(cam,float);dv=np.array(at,float)-cam;dv/=np.linalg.norm(dv);r=np.cross(dv,[0,0,1]);r/=np.linalg.norm(r);u_=np.cross(r,dv)
    f=W/2/math.tan(math.radians(fov/2));v=q-cam;return (W/2+f*(v@r)/(v@dv),H/2-f*(v@u_)/(v@dv))
views=[('back',((0,-4.2,.75),(0,-2.2,.48),18)),('quarter',((1.9,-3.9,1.15),(0,-2.2,.47),17)),('side',((2.5,-2.25,.47),(0,-2.17,.47),12))]
W,H=800,520;items=[]
for lab,path in (('v9 (before)',V9),('v10 (new) + 0.286 x 0.13 m at plate_r',HERE)):
    F=read(path/'cypher_hi.zft')
    for name,view in views[:2]:
        im=raster(F,view,W,H,colour(F));D=ImageDraw.Draw(im)
        if path==HERE: D.polygon([project(c,view,W,H) for c in corners],outline=(220,0,0),width=3)
        D.text((8,6),lab+' - '+name,fill=(0,0,0));items.append(im)
# side section on the centre line: the surface and the plate
F=read(HERE/'cypher_hi.zft');O=read(V9/'cypher_hi.zft')
im=Image.new('RGB',(2*W,H),(235,235,235));D=ImageDraw.Draw(im)
S=2600;X=lambda y:int(W+(y+2.17)*S);Z=lambda z:int(H/2-(z-.457)*S)
def section(F,colr,width):
    for s in F.sec:
        if s.level: continue
        for tri in s.pos[s.T]:
            if tri[:,0].min()>0 or tri[:,0].max()<0 or tri[:,1].min()>-2.0: continue
            pts=[]
            for a,b in((0,1),(1,2),(2,0)):
                x0,x1=tri[a,0],tri[b,0]
                if (x0<=0)!=(x1<=0): k=x0/(x0-x1);q=tri[a]+k*(tri[b]-tri[a]);pts.append((X(q[1]),Z(q[2])))
            if len(pts)==2 and .37<(tri[:,2].mean())<.545: D.line(pts,fill=colr,width=width)
section(O,(160,160,160),5);section(F,(0,0,0),2)
D.line([(X((p+up*z)[1]),Z((p+up*z)[2])) for z in(.065,-.065)],fill=(220,0,0),width=3)
D.text((8,6),'cut on the centre line, rear of car to the left: grey = v9 (fake plate proud of the lid), black = v10, red = game plate surface',fill=(0,0,0))
o=Image.new('RGB',(2*W,3*H))
for n,i_ in enumerate(items): o.paste(i_,((n%2)*W,(n//2)*H))
o.paste(im,(0,2*H));o.save(HERE/'plate.png')
