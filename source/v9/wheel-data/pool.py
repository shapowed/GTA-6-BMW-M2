import struct
D='C:/Games/Grand Theft Auto VI/game/data/ttdb/vehicles/'
P={}
for f,kn in(('ttdb_vehicles.ttpf',None),('ttdb_vehicles_loose_0_1.ttpf','301999bdb7c58c18'),('ttdb_vehicles_loose_1_1.ttpf','44efbfed5db06e81')):
    m=open(D+f,'rb').read(3000000)
    if not kn:P[f]=(m,None,None);continue
    Q=lambda o:struct.unpack_from('<Q',m,o)[0]
    o=m.find(struct.pack('<Q',int(kn,16)));a=o;b=o
    while a>=8 and Q(a-8)<Q(a):a-=8
    while Q(b+8)>Q(b):b+=8
    P[f]=(m,a,(b-a)//8+1)
if __name__=='__main__':
    for f,(m,a,n) in P.items():
        print(f,struct.unpack_from('<8I',m,0))
        if a is None:continue
        print('keys',a,n)
        for q in('301999bdb7c58c18','37ec56401884241e','340708ce501e3413','7d933f5e4f95c37d','e3886099ab0ae679','44efbfed5db06e81','52927e7e93291541'):
            i=m.find(struct.pack('<Q',int(q,16)),a,a+8*n)
            if i<0:continue
            i=(i-a)//8
            for st in(8,12,16):
                x=a-st*(n-i)
                if x>0:print(q,i,st,m[x:x+st].hex(' ',4),end=' | ')
            print()
