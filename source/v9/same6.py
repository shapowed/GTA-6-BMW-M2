# everything except the lights must be identical to v5
import sys,numpy as np,collections;G='C:/Users/YOURNAME/Desktop/Output/CarMods/M2-G87-Cypher/';sys.path.insert(0,G+'v8-2026-12-24/checks')
from pathlib import Path
from reader import read
import re
f=sys.argv[1];T=[]
for d in('new5','new6'):
    F=read(Path(d+'/'+f));c=collections.Counter();n=collections.Counter()
    for s in F.sec:
        N=np.array(F.names)[s.js]
        for j in np.unique(N):
            k=N==j;c[(s.level,s.fam,str(j))]+=int(k.sum())
    T.append(c)
a,b=T;D={k:(a[k],b[k]) for k in set(a)|set(b) if a[k]!=b[k]}
L=re.compile('(tail|brake|head|drl|rev|ind)')
print(f,'groups',len(b),'non-light differences:',{k:v for k,v in D.items() if not L.match(k[2])},'light differences',len([k for k in D if L.match(k[2])]))
