import sys,re,zlib,hashlib,struct,json
J=sys.argv[1];s=open(J+'/127.js',encoding='utf-8').read()
names=json.loads(re.search(r'names:(\[.*?\])',s).group(1))
off,size,pages,sha=json.loads(re.search(r'"cars_coupe":(\[\d+.*?"[0-9a-f]{64}"\])',s).group(1))
car=json.loads(re.search(r'"cypher":(\["cars_coupe".*?\]\]),?\n',s).group(1))
f=open('C:/Games/Grand Theft Auto VI/game/levels.rpf','rb');raw=b''
for n in pages:
    f.seek(off);b=f.read(abs(n));raw+=b if n<0 else zlib.decompressobj().decompress(b);off+=(abs(n)+15)&~15
print(len(raw),size,'stock hash ok',hashlib.sha256(raw).hexdigest()==sha);open('v6/vehicles_cars_coupe.stock.zmt','wb').write(raw)
vis=car[1];_,end,pi,ps,ss,po,so,cnt,banks=car[4]
u=lambda p:struct.unpack_from('<I',raw,p)[0];w=lambda p:struct.unpack_from('<H',raw,p)[0]
split=end-ss;pts=split-ps+po;slots=split+so;print('points',u(vis+112),'banks',u(vis+160),'entries',u(vis+164))
def meta(n):
    h=0
    for c in n.lower().encode():h=(h+c)&0xffffffff;h=(h+(h<<10))&0xffffffff;h^=h>>6
    h=(h+(h<<3))&0xffffffff;h^=h>>11;return (h+(h<<15))&0xffffffff
extra=re.search(r"exterior='([^']+)'",open(J+'/037.js',encoding='utf-8').read()).group(1).split()
src=''.join(open(J+'/%03d.js'%i,encoding='utf-8').read() for i in range(30,60));m=re.search(r'metaKey',src);print(src[m.start()-500:m.start()+200])
by={}
for n in names+extra+['taillight_m','taillight_m1','drlight_mf','drlight_mf3']:by[meta(n)]=n
for i in range(banks*17):
    if i%17==0:continue
    p=slots+16*i;h=u(p)
    if not h:continue
    a,n=w(p+8),w(p+10);P=[struct.unpack_from('<4f',raw,pts+16*(a+j)) for j in range(n)]
    print(hex(h),by.get(h),'n',n,'f',w(p+12),w(p+14),[round(min(x[k] for x in P),3) for k in range(3)],[round(max(x[k] for x in P),3) for k in range(3)])
