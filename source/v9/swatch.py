# per-light glow settings copied from the stock Cypher's own light with the same name
import sys,json,numpy as np;G='C:/Users/YOURNAME/Desktop/Output/CarMods/M2-G87-Cypher/';sys.path.insert(0,G+'v8-2026-12-24/checks')
from pathlib import Path
from reader import read
out={}
for lv,p in(('hi','cypher_hi.stock.zft'),('mid','cypher_mid.stock.zft')):
    F=read(Path(p));out[lv]={}
    for s in F.sec:
        if s.level!=0 or s.n<3 or s.fam!='0x3b27476':continue
        N=np.array(F.names)[s.js]
        for j in sorted(set(N.tolist())):
            k=np.where((N==j)&(s.ch[24][:,3]==0x0b))[0]
            if not len(k):continue
            uv=np.hstack([s.ch[c][k].copy().view('<i2').reshape(-1,2)/8192 for c in(28,29)]);m=np.median(uv,0);i=k[np.argmin(((uv-m)**2).sum(1))]
            out[lv][j]={str(c-25 if c!=30 else 14):int(s.ch[c][i].copy().view('<u4')[0]) for c in(28,29,30)}
            out[lv][j]['13']=int(s.ch[26][i].copy().view('<u4')[0]);print(lv,j,len(k),uv[list(k).index(i)].round(3))
json.dump(out,open('swatch.json','w'))
