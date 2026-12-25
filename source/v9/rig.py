import struct,sys
import numpy as np
def rig(p):
    b=open(p,'rb').read()
    if b[:4]==b'RSC8': d=b[16:]
    else: d=b
    u=lambda a:struct.unpack_from('<I',d,a)[0]; r=lambda a:u(a)-0x50000000; h=lambda a:struct.unpack_from('<H',d,a)[0]
    dr=r(24);sk=r(dr+24);n=h(sk+108);t=r(sk+40);pose=r(sk+56);par=r(sk+64);B=[]
    for i in range(n):
        a=r(t+80*i+48);nm=d[a:d.index(b'\0',a)].decode();pp=struct.unpack_from('<h',d,par+2*i)[0]
        m=np.array(struct.unpack_from('<16f',d,pose+64*i)).reshape(4,4);m[:,3]=[0,0,0,1]
        w=m@B[pp][2] if i else m
        B.append((nm,pp,w,m))
    return B,struct.unpack_from('<3f',d,dr+48),struct.unpack_from('<3f',d,dr+64)
if __name__=='__main__':
    R=[rig(p) for p in sys.argv[1:]]
    for (B,lo,hi),p in zip(R,sys.argv[1:]): print(p[-60:],len(B),np.round(lo,3),np.round(hi,3))
    D=[{b[0]:b for b in r[0]} for r in R]
    import re
    for nm in sorted(set().union(*D)):
        if re.search(r'^(wheel|sus_|spacer|hub|cali|brakedisc|camber|link|shock|CMN|driv|steer|deform_skin|seat|door|chassis|handle|bonnet|boot|window_)',nm) and not nm.endswith(('_rf','_rr','r_r','_lr')) or nm in('wheel_rf','wheel_rr','wheel_lr','sus_dw_modern_car_rf','camber_rf','hub_rf'):
            print(nm.ljust(30),' || '.join('-' if nm not in q else (str(np.round(q[nm][2][3,:3],3))+' <'+R[j][0][q[nm][1]][0]+' X'+str(np.round(q[nm][2][0,:3],2)) if q[nm][1]>=0 else 'root') for j,q in enumerate(D)))
