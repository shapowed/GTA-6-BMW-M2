import struct,sys
from mkpre import presets,SRC,RIM,RIMSLOT,SL
import zone,blk
IT=zone.IT;RZ=set(range(237,253))|{254}
def zones(h):
    k='0x%08X'%h
    if k not in IT:return set()
    return {a for x in IT[k][1] if x in zone.M for a in zone.Zs.get(zone.M[x][1],[])}
O,bl=presets(open(SRC,'rb').read());PR={n:v for n,_,v in O}
# one rim paint set for every preset: layouts of 0x1C23B104, stock bases and finishes of 0x2D3AC520, black on all three layers
lay=[h for h in PR[0x1C23B104] if zones(h) and zones(h)<=RZ|{224} and SL.get(h)!=RIMSLOT]
fin=[0x502B23B2,0x5F4312F0,0xF805CC9D,0xEFF664BE,0x5641EC2D,0xF45733D6]
black=[int(blk.by[c]['140d00/945'][0],16) for c in blk.CS]
can=[h for h in lay if h not in fin]+fin+black+[0xF7456265];cs={SL.get(h) for h in can};assert len(cs)==len(can),(len(cs),len(can))
def make():
    d=bytearray(open(SRC,'rb').read());h,sz,p=struct.unpack_from('<IIQ',d,bl+16*14);p-=0x50000000;b=bytearray(d[p:p+sz]);L=[]
    for n,s,v in O:
        i=next((k for k,x in enumerate(v) if SL.get(x)==RIMSLOT),0)
        w=[x for x in v[:i] if SL.get(x) not in cs and SL.get(x)!=RIMSLOT]+[RIM]+[x for x in v[i:] if SL.get(x) not in cs and SL.get(x)!=RIMSLOT]
        w=[x for x in w if x==RIM or not(zones(x) and zones(x)<=RZ)]+can;L.append((n,s,v,w))
    for n,s,v,w in L:
        at=struct.unpack_from('<Q',d,s+0x20)[0]>>20
        if len(w)<=len(v):b[at:at+4*len(v)]=struct.pack('<%dI'%len(w),*w)+bytes(4*(len(v)-len(w)))
        else:b[at:at+4*len(v)]=bytes(4*len(v));b+=bytes(-len(b)%16);at=len(b);b+=struct.pack('<%dI'%len(w),*w)
        struct.pack_into('<II',d,s+0x18,len(w),len(w));struct.pack_into('<Q',d,s+0x20,15|at<<20)
    end=len(d)
    while d[end-1]==0:end-=1
    end=(end+31)&~15;assert end+len(b)<=len(d),(hex(end),len(b),len(d))
    d[end:end+len(b)]=b;struct.pack_into('<IIQ',d,bl+16*14,h,len(b),0x50000000+end);return d
if __name__=='__main__':
    d=make();Q,_=presets(d);N=zone.N
    print('canonical',[N.get(h,hex(h)) for h in can])
    for (n,_,a),(m,_,b) in zip(Q,O):
        assert n==m and all(h in a for h in can+[RIM]) and len(a)==len(set(a));gone=[x for x in b if x not in a];odd=[N.get(x,hex(x)) for x in gone if not any(w in N.get(x,'') for w in('Rim','Layout','Factory Wheel','Factory Paints'))]
        print(hex(n),len(b),'->',len(a),'removed',len(gone),'not obviously rim:',odd)
    open('vehicleinfo.raw','wb').write(d);open('vehicleinfo.zmt','wb').write(struct.pack('<4I',0x38435352,0x1f03,len(d),3)+d)
