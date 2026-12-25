"""Step 1: from the v9 files make stage/*.zft: fake rear plate collapsed, the unused joint
seat_back_rf turned into plate_r (still on the chassis; relink.cjs then moves it to the boot lid)."""
from common import *
import math,sys
DONOR='seat_back_rf';NAME='plate_r'
POS=(0.0,-2.1807,0.457);LEAN=14.7   # seen in the game 2026-12-25: the middle of the plate stands exactly on this joint
PLATE_TRIS={'cypher':28,'cypher_hi':172,'cypher_mid':36}
EMPTY=0xffffffff
def joaat(s):
    h=0
    for c in s.encode():h=((h+c)*1025)&EMPTY;h^=h>>6
    h=(h*9)&EMPTY;return ((h^(h>>11))*32769)&EMPTY
def tag(s):
    n=0
    for c in s.upper():
        n=(n<<4)+ord(c);hi=n&0xf0000000
        if hi:n^=hi>>24
        n&=~hi
    return 0x170+n%0xfe8f
def build(f):
    F=read(V9/(f+'.zft'));raw=(V9/(f+'.zft')).read_bytes();assert raw[:4]==b'RSC8' and bytes(F.d)==raw[16:]
    d=bytearray(F.d)
    u=lambda o:st.unpack_from('<I',d,o)[0];h=lambda o:st.unpack_from('<H',d,o)[0];P=lambda o:st.unpack_from('<Q',d,o)[0]-0x50000000
    def w(o,v):st.pack_into('<H',d,o,v)
    def i32(o,v):st.pack_into('<I',d,o,v)
    def fl(o,*v):st.pack_into('<%df'%len(v),d,o,*v)
    # fake plate
    hidden={}
    boot=F.names.index('boot');done=set()
    for s in F.sec:
        c=s.pos[s.T].mean(1)
        keep=np.nonzero((s.js[s.T[:,0]]==boot)&(abs(c[:,0])<.2)&(c[:,1]<-2.0)&(c[:,2]>.3)&(c[:,2]<.56))[0]
        for comp in components(F,s,keep):
            q=s.pos[s.T[comp]].reshape(-1,3);lo,hi=q.min(0),q.max(0)
            if abs(hi[0]-.15)<.005 and abs(lo[0]+.15)<.005 and abs(lo[2]-.385)<.005 and abs(hi[2]-.529)<.005:
                assert len(comp)==PLATE_TRIS[f],(f,s.k,len(comp))
                for t in comp:
                    at=s.base+12+16*s.ng+4*int(t);v=u(at);a=v&127
                    i32(at,(v&~(127<<7|127<<14))|a<<7|a<<14)
                hidden[s.k]=len(comp)
    assert sorted(hidden.values())==[PLATE_TRIS[f]]*(2 if f=='cypher_mid' else 1),hidden
    # joint
    sk=F.sk;count=len(F.names);bones=P(sk+40);inv=P(sk+48);loc=P(sk+56);par=P(sk+64)
    k=F.names.index(DONOR);mover=F.parent[k];top=F.parent[mover];at=bones+80*k
    assert NAME not in F.names and F.parent[top]==0 and h(at+78)==k+1 and h(bones+80*mover+78)==k+1 and h(bones+80*top+78)==k+1 and h(bones+80*top+68)==k+1
    old,oid=joaat(DONOR),tag(DONOR);new,nid=joaat(NAME),tag(NAME)
    assert nid==0xd43f and h(at+74)==oid and u(at+28)==old and u(loc+64*k+60)==old
    # depth-first order: the joint leaves the end of the seat's subtree and follows it
    w(bones+80*top+78,k);w(bones+80*mover+78,k);i32(bones+80*mover+64,u(bones+80*mover+64)&~0x1000)
    w(bones+80*top+68,k);w(at+68,k+1);w(at+70,0);w(par+2*k,0)
    name=P(at+48);assert d[name:name+len(DONOR)+1]==DONOR.encode()+b'\0'
    d[name:name+len(DONOR)+1]=NAME.encode().ljust(len(DONOR)+1,b'\0')
    w(at+74,nid);i32(at+28,new);i32(loc+64*k+60,new)
    # pose: chassis is the root at the origin
    assert np.allclose(F.piv[0],0) and np.allclose(np.frombuffer(F.d,'<f4',16,inv)[[0,5,10]],1)
    t=math.radians(LEAN);c,n=math.cos(t),math.sin(t);p=POS
    q=(0,-math.sin(t/2),-math.cos(t/2),0)
    fl(at,*q);fl(at+16,*p)
    R=((-1,0,0),(0,-c,n),(0,n,c))
    for r in range(3):
        fl(loc+64*k+16*r,*R[r]);fl(inv+64*k+16*r,*R[r])   # R is its own inverse
    fl(loc+64*k+48,*p);fl(inv+64*k+48,*[-sum(p[a]*R[a][b] for a in range(3)) for b in range(3)])
    fl(loc+64*k+28,0.0);fl(loc+64*k+44,1.0)               # 4*q.w^2 and 1-4*q.w^2
    # hash table: name key and 16-bit tag, linear probing rebuilt
    n_=u(sk+24);base=P(sk+32);E=[]
    for o in range(base,base+8*n_,8):
        if u(o)!=EMPTY:E.append([u(o),u(o+4)])
    assert sum(1 for e in E if e[0] in (old,oid))==2 and not any(e[0] in (new,nid) for e in E)
    for e in E:
        if e[0]==old:e[0]=new
        elif e[0]==oid:e[0]=nid
    d[base:base+8*n_]=st.pack('<II',EMPTY,0)*n_
    for key,idx in E:
        s_=key%n_
        while u(base+8*s_)!=EMPTY:s_=(s_+1)%n_
        i32(base+8*s_,key);i32(base+8*s_+4,idx)
    # name tree (radix tree): moved to free room at the end of the system part, one node added
    tb=P(sk+72);cnt,size=h(tb),h(tb+2);assert cnt==count
    T=bytes(d[tb:tb+size+2*cnt]);names={}
    stack=[(4,'',None)]
    while stack:
        nd,pre,prev=stack.pop();sib,ch,sl=st.unpack_from('<3H',T,nd);s_=T[nd+6:T.index(b'\0',nd+6)].decode();full=pre+s_
        slot=nd+sl;names[full]=(nd,prev,slot if size<=slot<size+2*cnt else None)
        if sib:stack.append((nd+sib,pre,nd))
        if ch:stack.append((nd+ch,full,None))
    assert len([v for v in names.values() if v[2] is not None])==count
    nd,prev,slot=names[DONOR];assert st.unpack_from('<HH',T,nd)==(0,0) and prev is not None
    last=4
    while st.unpack_from('<H',T,last)[0]:last+=st.unpack_from('<H',T,last)[0]
    node=NAME.encode()+b'\0';newsize=size+6+len(node)
    N=bytearray(T[:size])+st.pack('<3H',0,0,(newsize+(slot-size))-size)+node+T[size:]
    st.pack_into('<H',N,2,newsize)
    for full,(m,_,s_) in names.items():
        if s_ is not None:st.pack_into('<H',N,m+4,(st.unpack_from('<H',N,m+4)[0]+newsize-size)&0xffff)
    st.pack_into('<H',N,prev,0)          # unhook the old name
    st.pack_into('<H',N,last,size-last)  # hook the new one
    v=F.v;free=(v-0x2000)&~15
    assert not any(d[free-0x800:v]) and len(N)<0x1000
    d[free:free+len(N)]=N;st.pack_into('<Q',d,sk+72,0x50000000+free)
    # crash damage records (detailed-collision file only): parent and rest point
    if f=='cypher':
        root=P(160);a=P(root+32)+48*k;b=P(P(232)+32)+8*k
        assert h(a+2)==mover and h(b+6)==mover,(h(a+2),h(b+6))
        w(a,512|(h(a)&2)|(h(P(root+32))&2));w(a+2,0)
        for o in (4,6,8):w(a+o,65535)
        for o in (10,12,14):w(a+o,0)
        fl(a+16,*p,0.0);fl(a+32,*[-x for x in q])            # world position and turn
        assert h(a+6)==65535
        for o in (0,2,4):w(b+o,65535)
        w(b+6,0)
    assert len(d)==len(F.d);d=raw[:16]+bytes(d)
    (HERE/'stage').mkdir(exist_ok=True);(HERE/'stage'/(f+'.zft')).write_bytes(d)
    print(f,'hidden',hidden,'joint index',k)
if __name__=="__main__":
    for f in FILES:build(f)
