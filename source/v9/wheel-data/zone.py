import re
B='cv/packs.rpf/323df7ea46ec4c21.rpf/';s=open(B+'d5ad9b21ad36303a.zmt.xml',encoding='utf8').read()
from rimtab import N
Zs={}
for m in re.finditer(r'<Item type="_0x6225734F">\s*<name>\w+</name>\s*<_0x662D9B79>(\w+)<.{0,120}?<_0xE9BF9F2D[^>]*>(.*?)</_0xE9BF9F2D>',s,re.S):Zs.setdefault(m.group(1),set()).update(int(x) for x in re.findall(r'<Item>(\d+)<',m.group(2)))
M={m.group(1):(m.group(2),m.group(3)) for m in re.finditer(r'<Item type="_0x501FF112">\s*<name>(\w+)</name>\s*<_0x178CC382>(\w+)</_0x178CC382>\s*<_0x662D9B79>(\w+)<',s)}
P={m.group(1):(m.group(2),m.group(3)) for m in re.finditer(r'<Item type="_0xB94308F5">\s*<name>(\w+)</name>\s*<Group>(\w+)</Group>\s*<_0x7A84E7BF>(\w+)<',s)}
IT={}
for m in re.finditer(r'<Item type="_0x0CAEF606">\s*<name>(\w+)</name>\s*<slot>(\w+)</slot>(.*?)</_0x61E1E572>',s,re.S):
    e=re.findall(r'<Item>(\w+)</Item>',m.group(3).split('<_0x61E1E572')[-1]);IT[m.group(1)]=(m.group(2),e)
if __name__=='__main__':
    print(len(Zs),len(M),len(P),len(IT))
    for k,(sl,e) in IT.items():
        z=[(M[x][0][:6],sorted(Zs.get(M[x][1],[]))) for x in e if x in M]
        nm=N.get(int(k,16),k)
        if z and any(set(range(237,245))&set(q) for _,q in z):print(k,nm,'slot',sl[-4:],[(P[x][0][:6],P[x][1]) for x in e if x in P],z)
