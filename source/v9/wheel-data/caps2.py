import runpy,struct,io,contextlib
G=runpy.run_path('logo.py');col,n,enc,POOL=G['col'],G['n'],G['enc'],G['POOL']
from pathlib import Path
import numpy as np
O=Path('caps9');O.mkdir(exist_ok=True)
# keep the round outline of the stock flat normal map (alpha = disc)
n=n.copy();n[...,3]=col[...,3]
for k,kind in((0xa08f5296d62378ed,'color'),(0x301999bdb7c58c18,'color'),(0x967355e5d465dca1,'color'),(0x44efbfed5db06e81,'normal'),(0xe1c29ea6ca730902,'normal')):
    f=[f for f,(m,a,c) in POOL.items() if m.find(struct.pack('<Q',k))>0];print(hex(k),kind,f)
    if f:(O/('%016x.dgtex'%k)).write_bytes(enc(col if kind=='color' else n,k,kind,'data\\ttdb\\vehicles\\'+f[0],1))
print(sorted((p.name,p.stat().st_size) for p in O.iterdir()))
