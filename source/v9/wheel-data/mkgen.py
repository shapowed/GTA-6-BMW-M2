import struct,numpy as np
S='allz/packs/packs.rpf/323df7ea46ec4c21.rpf/'
src=open(S+'d5ad9b21ad36303a.zmt','rb').read();d=bytearray(src)
def put(b,o,old,new):
    assert struct.unpack_from('<I',b,o)[0]==old,(hex(o),hex(struct.unpack_from('<I',b,o)[0]));struct.pack_into('<I',b,o,new)
s0=0x664eb0;o0=0x80f740
print('slots',[' '.join('%08x'%v for v in struct.unpack_from('<8I',src,s0+64*i)) for i in range(5)]);print('opts',[(hex(a),b) for a,b in struct.iter_unpack('<If',src[o0:o0+48])])
import json
for o,a,b in((0,0x5FBD8E4D,0x5FBD8E4D),(1,0xE3BFB1AC,0x4FDCEC19),(2,0x9377C44B,0xDD63A61F),(4,0xF58F0E57,0x37F76518)):put(d,s0+64*o,a,b)
for i,a,b in((0,0xEDD39E64,0xCB6ADCBC),(1,0x8208EF0B,0x254143C4),(2,0xA9BD413B,0x254143C4),(3,0x0F87719E,0x3C196669),(5,0x0089A21F,0x72F28DE2)):put(d,o0+8*i,a,b)
# the colour items really belong to those slots
for it,sl in((0x254143C4,0x4FDCEC19),(0x3C196669,0xDD63A61F),(0x72F28DE2,0x37F76518),(0xCB6ADCBC,0x5FBD8E4D)):assert src.find(struct.pack('<II',it,sl))>0,hex(it)
m0=open('merged.bin','rb').read();m=bytearray(m0);BASE=0x300060
T={0xC5E523E3:{0xB31BFF27:0xEF7264E8},0xB4502BF9:{0xF6802213:0x16144520},0x93B4B224:{0xF6802213:0x16144520},0xAAEA495D:{0x99EF40B1:0x16144520,0x6A239330:0x99EF40B1}}
for t,r in T.items():
    o=m.find(struct.pack('<III',t,0x8E053943,0x68A5D1EF));n,=struct.unpack_from('<I',m,o+24);p=BASE+(struct.unpack_from('<Q',m,o+32)[0]>>20)
    L=list(struct.unpack_from('<%dI'%n,m,p));N=[r.get(x,x) for x in L];assert sum(a!=b for a,b in zip(L,N))==len(r),(hex(t),[hex(x) for x in L]);struct.pack_into('<%dI'%n,m,p,*N);print(hex(t),[hex(x) for x in N])
df=lambda a,b:np.nonzero(np.frombuffer(bytes(a),'u1')!=np.frombuffer(bytes(b),'u1'))[0]
print('catalogue bytes changed',len(df(src,d)),'merged',len(df(m0,m)))
e=[json.loads(l) for l in open('pk.json',encoding='utf8') if 'd5ad9b21ad36303a' in l or '"6c515f365f7bdf08"' in l]
for x in e:print({k:v for k,v in x.items() if k in('hash','offset','lead','chunk_sizes','size','path')})
open('cat9.bin','wb').write(d);open('merged9.bin','wb').write(m)
