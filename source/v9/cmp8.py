from emis import *
def lst(F):
    v=struct.unpack_from('<Q',F.d,F.sk+80)[0]
    if not v:return None,None
    v-=0x50000000;n=struct.unpack_from('<I',F.d,v+0x88)[0];return v,dict(zip([F.names[j] for j in np.frombuffer(F.d,'<u4',n,v+0xb8)],np.frombuffer(F.d,'<f4',n,v+0xb8+4*n).round(4).tolist()))
for t in('hi','mid'):
    N,H,O=[read(Path(f'{d}/cypher_{t}.zft')) for d in('new8','testH','new7')]
    v,a=lst(N);_,b=lst(H);print(t,'list equal to the tested one:',{k:round(x,3) for k,x in a.items()}=={k:round(x,3) for k,x in b.items()} or [(k,a.get(k),b.get(k)) for k in set(a)|set(b) if a.get(k)!=b.get(k)])
    ids=np.frombuffer(N.d,'<u4',len(a),v+0xb8);w=np.frombuffer(N.d,'<f4',len(a),v+0xb8+4*len(a));print('   list bytes well formed:',blob(dict(zip(ids.tolist(),w.tolist())),v,ID[t])==N.d[v:v+0xb8+8*len(a)])
    assert N.names==O.names and N.parent==O.parent and len(N.sec)==len(O.sec)==len(H.sec)
    dif={}
    for x,o,h in zip(N.sec,O.sec,H.sec):
        assert (x.level,x.fam,x.mat,x.n)==(o.level,o.fam,o.mat,o.n) and (x.T==o.T).all()
        for c in x.ch:
            if (x.ch[c]!=o.ch[c]).any():dif.setdefault((x.fam,c),set()).add(N.names[x.js[0]])
            if (x.ch[c]!=h.ch[c]).any():
                d=abs(x.ch[c].copy().view('<i2').astype(int)-h.ch[c].copy().view('<i2').astype(int)).max();dif.setdefault(('vs tested',c),[]).append((N.names[x.js[0]],int(d)))
    print('   changed since v7 (kind, property): lamps',{k:(sorted(v) if isinstance(v,set) else v) for k,v in dif.items()})
print('distant file same as v7:',Path('new8/cypher.zft').read_bytes()==Path('new7/cypher.zft').read_bytes())
a=Path('out8/vehicles_cars_coupe.zmt').read_bytes();b=Path('testH/vehicles_cars_coupe.zmt').read_bytes();s=Path('../v6/vehicles_cars_coupe.stock.zmt').read_bytes()
print('light table same as tested:',a==b,'checksum ok:',checksum(a)==struct.unpack_from('>I',a,len(a)-8)[0])
df=[i for i in range(len(a)) if a[i]!=b[i]];print('  differing bytes',len(df))
if df:
    m=max(abs(struct.unpack_from('<f',a,BASE+4*k)[0]-struct.unpack_from('<f',b,BASE+4*k)[0]) for k in range(0,(165392-BASE)//4));print('  largest point difference m',m,'range',hex(min(df)),hex(max(df)))
o=[i for i in range(len(a)) if a[i]!=s[i]];print('changes against the original table lie in',hex(min(o)),hex(max(o)),'(points',hex(BASE),'..)')
