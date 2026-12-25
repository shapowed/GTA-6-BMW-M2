import sys,re,numpy as np;G='C:/Users/YOURNAME/Desktop/Output/CarMods/M2-G87-Cypher/';sys.path.insert(0,G+'v8-2026-12-24/checks')
from pathlib import Path
from reader import read
p=sys.argv[1];F=read(Path(p))
for s in F.sec:
    if s.level!=0 or s.n<3:continue
    N=np.array(F.names)[s.js]
    for j in sorted(set(N.tolist())):
        if not re.match('(tail|brake|head|drl|rev|ind)',j):continue
        k=N==j;r=[]
        for c in(24,25,26):
            if c in s.ch:
                q,n=np.unique(s.ch[c][k],axis=0,return_counts=True);o=np.argsort(-n)[:3];r.append(f'{c}({len(q)}):'+','.join(q[i].tobytes().hex() for i in o))
        for c in(28,29,30,31):
            if c in s.ch and s.ch[c].shape[1]==4:
                u=s.ch[c][k].copy().view('<i2').reshape(-1,2)/8192;r.append('%d:%.3f..%.3f,%.3f..%.3f #%d'%(c,u[:,0].min(),u[:,0].max(),u[:,1].min(),u[:,1].max(),len(np.unique(u,axis=0))))
        print(j.ljust(22),s.fam,int(k.sum()),*r)
