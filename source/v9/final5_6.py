import sys;sys.path.insert(0,sys.argv[1]);sys.path.insert(0,'..')
from pathlib import Path
import numpy as np
from reader import read,chain
from rig import rig
S={b[0]:b[2] for b in rig('C:/Users/YOURNAME/Desktop/Output/CarMods/M2-G87-Cypher/v7-2026-12-24/input/cypher_hi.raw')[0]}
bad=0
for t in('cypher','cypher_mid','cypher_hi'):
    B,lo,hi=rig('new6/'+t+'.zft');n=0;worst=0
    for nm,_,w,_ in B:
        if nm in S and (nm.endswith(('_lf','_rf','_lr','_rr','_drive')) and not nm.startswith(('window','door','indicator','lamp','head','tail','light')) or nm in('seat_dside_f','seat_pside_f')):
            n+=1;e=np.abs(w-S[nm]).max();worst=max(worst,e)
            if e>1e-3:print('  differs',t,nm,round(float(e),4));bad+=1
    F=read(Path('new6/'+t+'.zft'));print(t,'joints',len(B),'matching stock joints checked',n,'max diff %.6f'%worst,'bounds',np.round(lo,3),np.round(hi,3))
    for lv in sorted({s.level for s in F.sec}):
        T=[];J=[]
        for s in F.sec:
            if s.level==lv and s.n>1:T.append(s.pos[s.T]);J.append(np.array(F.names)[s.js[s.T]]);assert (s.js[s.T]==s.js[s.T][:,:1]).all()
        T=np.concatenate(T);J=np.concatenate(J)[:,0].astype(str);w=np.char.startswith(J,'wheel_')
        for k in('lf','rf','lr','rr'):
            q=T[J=='wheel_'+k].reshape(-1,3)
            if len(q):print('   level',lv,'mesh wheel',k,q.min(0).round(3),q.max(0).round(3))
        if not w.any():print('   level',lv,'no mesh wheels')
        for k,hw in(('lf',.1175),('rf',.1175),('lr',.1275),('rr',.1275)):
            o=F.piv[F.names.index('wheel_'+k)];q=T[~w]-o;q=q[(np.linalg.norm(q,axis=2)<.6).any(1)];m=(q+np.roll(q,1,1))/2;p=np.concatenate((q,m,q.mean(1,keepdims=True)),1);r=[]
            for a in((-30,-15,0,15,30) if k[1]=='f' else (0,)):
                th=np.radians(a);ax=p[...,0]*np.cos(th)+p[...,1]*np.sin(th);rr=(p*p).sum(2)-ax**2;r.append(int(((abs(ax)<hw)&(rr<.334**2)).any(1).sum()))
            print('   level',lv,k,'body triangles inside tyre by steering angle',r)
print('bad',bad)
