import sys,struct as st
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(ROOT/'M2-G87-Cypher/v8-2026-12-24/checks'))
from reader import read
V9=HERE.parent/'v9-2026-12-25/install/mods/stream/m2_cypher'
FILES=('cypher','cypher_hi','cypher_mid')
def components(F,s,keep):
    """connected pieces (by shared position) of the triangles 'keep' of section s"""
    key={};par=[]
    def find(a):
        while par[a]!=a: par[a]=par[par[a]];a=par[a]
        return a
    tv=[]
    for t in keep:
        ids=[]
        for v in s.T[t]:
            k=tuple(np.round(s.pos[v],4))
            if k not in key: key[k]=len(par);par.append(len(par))
            ids.append(key[k])
        tv.append(ids)
        for b in ids[1:]: par[find(b)]=find(ids[0])
    out={}
    for t,ids in zip(keep,tv): out.setdefault(find(ids[0]),[]).append(t)
    return list(out.values())
