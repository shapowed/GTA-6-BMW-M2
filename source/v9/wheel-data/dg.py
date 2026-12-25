import numpy as np,struct
W=[0,0];pos=np.arange(16384)
X=np.zeros(16384,int);Y=np.zeros(16384,int)
for bit in range(13,-1,-1):
    if 'xxyyxyyxyxyxyx'[bit]=='x':X=X*2+((pos>>bit)&1)
    else:Y=Y*2+((pos>>bit)&1)
def dec(p,S=2048):
    b=np.frombuffer(open(p,'rb').read()[512:],'<u4').reshape(-1,16384);o=np.zeros((S,S),'<u4');n=S//128
    for t in range(n*n):ty,tx=divmod(t,n);o[ty*128+Y,tx*128+X]=b[t]
    return o.view('u1').reshape(S,S,4)
def enc(img,key,kind,pool,action):
    S=img.shape[0];n=S//128;p=img.copy().view('<u4').reshape(S,S);d=np.concatenate([p[ty*128+Y,tx*128+X] for ty in range(n) for tx in range(n)]).tobytes()
    h=bytearray(512);struct.pack_into('<4IQIIQII',h,0,0x58544744,2,action,65536,key,(S-1)|(S-1)<<14,0x200001|((29 if kind=='color' else 28)<<3),0,len(d),1);struct.pack_into('<I',h,48,len(d))
    b=pool.encode();struct.pack_into('<H',h,176,len(b));h[178:178+len(b)]=b;return bytes(h)+d
