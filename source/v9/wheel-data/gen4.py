import pickle
def joaat(s):
    h=0
    for c in s.lower().encode():h=((h+c)*1025)&0xffffffff;h^=h>>6
    h=(h*9)&0xffffffff;return ((h^(h>>11))*32769)&0xffffffff
H=lambda x:int(x,16) if x.lower().startswith('0x') else joaat(x)
T0=pickle.load(open('gen3.pkl','rb')) if __import__('os').path.exists('gen3.pkl') else None
T={H(k):v for k,v in T0.items()};print(len(T0),len(T))
W={0x5FBD8E4D:'RIM',0x7589180F:'grp1',0x4FDCEC19:'col1',0x8AC08784:'fin1',0xB4E0AA5F:'base1',0xD4993132:'grp2',0xDD63A61F:'col2',0xB73A280D:'grp3',0x37F76518:'col3'}
cy=[H(t['n']) for t in T.values() if H(t['w'])==0x68A5D1EF]
def d(n):
    t=T.get(n)
    return None if not t else {W[H(k)]:len(v) for k,v in t['sl'].items() if H(k) in W}
subs={}
for c in cy:
    for x in T[c]['sub'] or []:subs.setdefault(H(x),[]).append(c)
for x,cs in subs.items():
    t=T.get(x);print('%08x'%x,(t['n'],'model',t['w'],'slots',len(t['sl']),d(x),'subs',[ (y,d(H(y))) for y in t['sub'] or []]) if t else 'MISSING','<-',['%08x'%c for c in cs])
