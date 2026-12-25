# add the game's "emissive bones" list (which joints may glow, and their surface area) to a car file
from lib import *
GLOW=('0x3b27476','0x29648098','0x476ac73a')
def lamps(F):
    ar={}
    L={F.names[j] for s in F.sec if s.fam=='0x3b27476' for j in set(s.js)}
    for s in F.sec:
        if s.fam not in GLOW:continue
        n=np.asarray(s.js);p=s.pos[s.T];a=.5*np.linalg.norm(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]),axis=1);o=n[s.T[:,0]]
        for j in set(o):
            if F.names[j] in L:ar[int(j)]=ar.get(int(j),0)+float(a[o==j].sum())
    return ar
def blob(ar,at,ident):
    n=len(ar);h=lambda x:struct.pack('<I',x);z=h(0)
    b=z*6+h(1)*2+h(8)+z*7+h(1)+z+h(2)*2+h(0x28)+z+struct.pack('<Q',0x50000000+at)
    b+=h(0xffff0001)+h(ident)+h(0xdb82b1cc)+z*3+h(0xdb82b1cc)+h(0xffff0018)+z*2+h(n)*2+h(0x28)+z+h(0xfae1878f)+h(0xffff0017)+z*2+h(n)*2+h(8+4*n)+z
    assert len(b)==0xb8,hex(len(b))
    return b+b''.join(h(j) for j in ar)+struct.pack(f'<{n}f',*ar.values())
ID={'hi':0x828c5216,'mid':0x845656da}
def add(raw,F,t):
    v=F.v;e=v
    while raw[16+e-1]==0:e-=1
    at=(e+64+63)&~63;ar=lamps(F);b=blob(ar,at,ID[t]);assert at+len(b)<=v and not any(raw[16+at:16+at+len(b)])
    raw[16+at:16+at+len(b)]=b;struct.pack_into('<Q',raw,16+F.sk+80,0x50000000+at);return ar,at
if __name__=='__main__':
    # self check: rebuild the original's own list from its joints and areas
    for t in('hi','mid'):
        F=read(Path(f'cypher_{t}.stock.zft'));v=struct.unpack_from('<Q',F.d,F.sk+80)[0]-0x50000000
        J=np.frombuffer(F.d,'<u4',36,v+0xb8);W=np.frombuffer(F.d,'<f4',36,v+0x148)
        print(t,'rebuilds the original list byte for byte:',blob(dict(zip(J.tolist(),W.tolist())),v,ID[t])==F.d[v:v+0x1d8])
