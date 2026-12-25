import sys,re,numpy as np;sys.path.insert(0,'C:/Users/YOURNAME/Desktop/Output/CarMods/M2-G87-Cypher/v8-2026-12-24/checks')
from pathlib import Path
from reader import read
F=read(Path(sys.argv[1]));GL='0x3b27476';LENS='0x389206d1'
S=[s for s in F.sec if s.level==0 and s.n>2]
V=[];fam=[];nm=[]
for s in S:
    t=s.pos[s.T];V.append(t);fam+= [s.fam]*len(t);nm+=[F.names[j] for j in s.js[s.T[:,0]]]
V=np.concatenate(V);fam=np.array(fam);nm=np.array(nm);c=V.mean(1)
n=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]);ar=np.linalg.norm(n,axis=1);n=n/np.maximum(ar,1e-12)[:,None]
print(sys.argv[1],'tris',len(V),'families',{f:int((fam==f).sum()) for f in set(fam)})
op=(fam!=LENS)
def hit(o,d,m):
    a=V[m];e1=a[:,1]-a[:,0];e2=a[:,2]-a[:,0];p=np.cross(d,e2);det=(e1*p).sum(1);ok=np.abs(det)>1e-12;inv=np.where(ok,1/np.where(ok,det,1),0)
    t=o-a[:,0];u=(t*p).sum(1)*inv;q=np.cross(t,e1);v=(q@d)*inv;w=(e2*q).sum(1)*inv
    return ok&(u>=-1e-6)&(v>=-1e-6)&(u+v<=1+1e-6)&(w>.0008)&(w<3),w
for j in sorted({x for x,f in zip(nm,fam) if f==GL and re.match('(tail|brake|head|drl|rev|ind)',x)}):
    if re.search('(_r|_rf|_rr|_rr1|m2|m3)$',j):continue
    k=np.where((nm==j)&(fam==GL)&(ar>1e-9))[0];y=c[k,1].mean();x=c[k,0].mean()
    dirs=[np.array([sx*.35+np.sign(x)*.25*(abs(x)>.3),np.sign(y),.12]) for sx in(-1,0,1)]
    rng=np.random.default_rng(0);pick=rng.choice(k,min(60,len(k)),p=ar[k]/ar[k].sum());vis=face=0;by={};tot=0
    for d in dirs:
        d=d/np.linalg.norm(d)
        for i in pick:
            tot+=1;front=n[i]@d>.02;face+=front
            near=op&(np.linalg.norm(np.cross(c-c[i],d),axis=1)<1.2);h,w=hit(c[i],d,near)
            if h.any():
                ix=np.where(near)[0][h][np.argmin(w[h])];key=(fam[ix],nm[ix]);by.setdefault(key,[]).append(w[h].min())
            elif front:vis+=1
    print(j.ljust(16),'faces',len(k),'area cm2 %.1f'%(ar[k].sum()/2*1e4),'facing out %d%%'%(100*face/tot),'SEEN %d%%'%(100*vis/tot),'blocked by',[(a,b,len(v),'%.1fmm'%(1000*np.median(v))) for (a,b),v in sorted(by.items(),key=lambda z:-len(z[1]))[:3]])
