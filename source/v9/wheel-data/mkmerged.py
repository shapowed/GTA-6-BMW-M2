import struct
from mkpre2 import *
M='xp_m/packs.rpf/323df7ea46ec4c21.rpf/6c515f365f7bdf08.zmt';src=open(M,'rb').read();d=bytearray(src)
BASE,ST,L0=0x300060,0xde9f78,0x326694
drop=[h for h in can if zone.N.get(h) in('Factory Wheel Layout 14','Factory Wheel Layout 11')];assert len(drop)==2
at=L0;sec=[]
for i,(n,_,v) in enumerate(O):
    s=ST+0x90*i;nm,=struct.unpack_from('<I',src,s);c,c2=struct.unpack_from('<II',src,s+0x18);p,=struct.unpack_from('<Q',src,s+0x20);k,k2=struct.unpack_from('<II',src,s+0x28);p2,=struct.unpack_from('<Q',src,s+0x30)
    assert nm==n and c==c2==len(v) and k==k2 and p&0xfffff==p2&0xfffff and BASE+(p>>20)==at and BASE+(p2>>20)==at+4*c and list(struct.unpack_from('<%dI'%c,src,at))==v,(hex(n),k,hex(at))
    sec.append(struct.unpack_from('<%dI'%k,src,at+4*c));at+=4*c+4*k
end=at;print('second lists',[[hex(x) for x in y] for y in sec],'region',hex(L0),hex(end))
cc=[h for h in can if h not in drop];at=L0;new=[]
for i,(n,_,v) in enumerate(O):
    k=next((j for j,x in enumerate(v) if SL.get(x)==RIMSLOT),0);ok=lambda x:SL.get(x) not in cs and SL.get(x)!=RIMSLOT and not(zones(x) and zones(x)<=RZ)
    w=[x for x in v[:k] if ok(x)]+[RIM]+[x for x in v[k:] if ok(x)]+cc;assert len(w)==len(set(w));new.append((n,w))
tot=sum(4*len(w)+4*len(k) for (_,w),k in zip(new,sec));assert tot<=end-L0,(tot,end-L0)
d[L0:end]=bytes(end-L0)
for i,(n,w) in enumerate(new):
    s=ST+0x90*i;t=struct.unpack_from('<Q',src,s+0x20)[0]&0xfffff
    struct.pack_into('<%dI'%(len(w)+len(sec[i])),d,at,*w,*sec[i])
    struct.pack_into('<II',d,s+0x18,len(w),len(w));struct.pack_into('<Q',d,s+0x20,t|(at-BASE)<<20);struct.pack_into('<Q',d,s+0x30,t|(at+4*len(w)-BASE)<<20);at+=4*len(w)+4*len(sec[i])
for i in range(19):
    s=ST+0x90*i;k,=struct.unpack_from('<I',d,s+0x28);p,=struct.unpack_from('<Q',d,s+0x30);assert struct.unpack_from('<%dI'%k,d,BASE+(p>>20))==sec[i]
# read back and make sure nothing else moved
for i,(n,w) in enumerate(new):
    s=ST+0x90*i;c,=struct.unpack_from('<I',d,s+0x18);p,=struct.unpack_from('<Q',d,s+0x20);o=BASE+(p>>20);assert list(struct.unpack_from('<%dI'%c,d,o))==w
import numpy as np
a,b=np.frombuffer(src,'u1'),np.frombuffer(bytes(d),'u1');x=np.nonzero(a!=b)[0];out=x[(x<L0)|(x>=end)];assert ((out>=ST)&(out<ST+0x90*19)).all()
print('used',tot,'of',end-L0,'changed bytes',len(x),'all inside the 19 Cypher presets; sizes',[len(w) for _,w in new]);open('merged.bin','wb').write(d)
