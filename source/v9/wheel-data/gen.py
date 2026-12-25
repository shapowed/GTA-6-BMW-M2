import re,collections,sys,pickle
sys.path.insert(0,'f87')
def joaat(s):
    h=0
    for c in s.encode():h=((h+c)*1025)&0xffffffff;h^=h>>6
    h=(h*9)&0xffffffff;return ((h^(h>>11))*32769)&0xffffffff
s=open('cv/packs.rpf/323df7ea46ec4c21.rpf/6c515f365f7bdf08.zmt.xml',encoding='utf8').read()
print('cypher',hex(joaat('cypher')))
P=[m.start() for m in re.finditer(r'<Item type="_0xFC1C7000">',s)];print('tables',len(P))
out=[]
for a,b in zip(P,P[1:]+[P[-1]+200000]):
    t=s[a:b];n=re.search(r'<name>(\S+?)</name>',t).group(1);v=re.search(r'<_0x954DEE30>(\S+?)<',t).group(1);w=re.search(r'<_0xFB1F80FF>(\S+?)<',t).group(1)
    sl={}
    for x in re.finditer(r'<slot>(\S+?)</slot>\s*<_0xA12FF3A2 n="(\d+)"(.*?)</_0xA12FF3A2>',t,re.S):
        sl[x.group(1)]=re.findall(r'<_0x8E6612BF>(\S+?)</_0x8E6612BF>\s*<probability>(\S+?)<',x.group(3))
    out.append((a,n,v,w,sl))
pickle.dump(out,open('gen.pkl','wb'))
print(collections.Counter(o[2] for o in out).most_common(8));print(collections.Counter(o[3] for o in out).most_common(8))
# which kinds of item sit around, and where does a cypher marker show up
for q in('0x%08X'%joaat('cypher'),'cypher','0x8E053943'):
    L=[m.start() for m in re.finditer(q,s)];print(q,len(L),[s.count('\n',0,x)+1 for x in L[:12]])
