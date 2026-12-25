from smooth import *
import json
H=read(Path('new7/cypher_hi.zft'));tab=(Path('testD')/'vehicles_cars_coupe.zmt').read_bytes();R={}
for o,r in bankrows(tab).items():
    if 165392<=o<=166208:R.update(r)
out={}
for n in STRIPS:
    c=R[n][1];p,C,L=centre(n,H,c);out[n]={'n':c,'points':p.tolist(),'curve':C.tolist()}
json.dump(out,open('smooth.json','w'));print({k:v['n'] for k,v in out.items()})
