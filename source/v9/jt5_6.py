# which joints/limits/tables mention the light joints: hash table + pose + inverse bind + damage flags
import sys,struct,numpy as np;sys.path.insert(0,'..')
from rig import rig
G='C:/Users/YOURNAME/Desktop/Output/CarMods/M2-G87-Cypher/'
for t,s in(('cypher_hi',G+'v7-2026-12-24/input/cypher_hi.raw'),('cypher_hi','new6/cypher_hi.zft')):
    B=rig(s)[0];N=[b[0] for b in B];print('==',s[-30:])
    for b in B:
        if b[0].startswith(('tail','brakel','indicator','head','drl','reversing')) and not b[0].endswith('glass'):print('  ',b[0],'<-',N[b[1]],np.round(b[2][3,:3],3),'rot ok' if np.allclose(b[2][:3,:3],np.eye(3),atol=1e-3) else np.round(b[2][:3,:3],2).tolist())
