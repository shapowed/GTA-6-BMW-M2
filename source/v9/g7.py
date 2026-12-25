import sys,re,numpy as np,collections;sys.path.insert(0,'C:/Users/YOURNAME/Desktop/Output/CarMods/M2-G87-Cypher/v8-2026-12-24/checks')
from pathlib import Path
from reader import read
t=sys.argv[1];S=read(Path('cypher_hi.stock.zft'));A=read(Path('new6/'+t+'.zft'));B=read(Path('new7/'+t+'.zft'))
new=[n for n in B.names if n not in A.names];print(t,'joints',len(A.names),'->',len(B.names),'gone',[n for n in A.names if n not in B.names])
bad=0
for n in new:
    p=B.names[B.parent[B.names.index(n)]];sp=S.names[S.parent[S.names.index(n)]] if n in S.names else None
    off=np.abs(B.piv[B.names.index(n)]-B.piv[B.names.index(p)]).max()*1000;ok=p==sp and off<.1;bad+=not ok
    c=collections.Counter()
    for s in B.sec:
        k=np.array(B.names)[s.js]==n
        if s.level==0 and k.any():c[s.fam]+=int(k.sum())
    print('  ',n,'on',p,'stock on',sp,'ok' if ok else 'DIFFERS',dict(c))
print('new joints wrong',bad)
def geo(F):
    o=collections.Counter()
    for s in F.sec:
        if s.n<3:continue
        N=np.array(F.names)[s.js[s.T[:,0]]];k=~np.char.endswith(N.astype(str),'_glass')
        for tri,j in zip(np.round(s.pos[s.T[k]]*1e4).astype(int),N[k]):o[(s.level,s.fam,j,tri.tobytes())]+=1
    return o
a,b=geo(A),geo(B);print('triangles apart from new covers: only v6',sum((a-b).values()),'only v7',sum((b-a).values()),'same',sum((a&b).values()))
