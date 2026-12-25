import re,runpy,io,contextlib,pickle
with contextlib.redirect_stdout(io.StringIO()):G=runpy.run_path('gen4.py')
H,W,T,cy=G['H'],G['W'],G['T'],G['cy']
s=open('cv/packs.rpf/323df7ea46ec4c21.rpf/d5ad9b21ad36303a.zmt.xml',encoding='utf8').read();print('size',len(s))
P=[m.start() for m in re.finditer(r'<Item type="_0xFC1C7000">',s)];print('tables',len(P))
C={}
for a,b in zip(P,P[1:]+[P[-1]+100000]):
    t=s[a:b];n=re.search(r'<name>(\S+?)</name>',t).group(1)
    sl={x.group(1):re.findall(r'<_0x8E6612BF>(\S+?)</_0x8E6612BF>\s*<probability>(\S+?)<',x.group(3)) for x in re.finditer(r'<slot>(\S+?)</slot>\s*<_0xA12FF3A2 n="(\d+)"(.*?)</_0xA12FF3A2>',t,re.S)}
    m=re.search(r'<_0x03AE1CB0 n="(\d+)"[^>]*>(.*?)</_0x03AE1CB0>',t,re.S) if not re.search(r'<_0x03AE1CB0 n="0"',t) else None
    C[H(n)]=dict(n=n,sl=sl,sub=re.findall(r'<Item>(\S+?)</Item>',m.group(2)) if m else [],pos=a)
pickle.dump(C,open('gen5.pkl','wb'))
seen=set()
def show(x,d):
    t=C.get(x) or T.get(x)
    if not t:print('  '*d+'%08x MISSING'%x);return
    print('  '*d+'%08x'%x,{W.get(H(k),k):len(v) for k,v in t['sl'].items()});
    if x in seen:return
    seen.add(x)
    for y in t['sub'] or []:show(H(y),d+1)
for c in cy:show(c,0)
