import pickle,re,sys
sys.path.insert(0,'.')
s=open('cv/packs.rpf/323df7ea46ec4c21.rpf/6c515f365f7bdf08.zmt.xml',encoding='utf8').read()
o=pickle.load(open('gen.pkl','rb'));T={}
for (a,n,v,w,sl),nx in zip(o,o[1:]+[(o[-1][0]+100000,)]):
    t=s[a:nx[0]];m=re.search(r'<_0x03AE1CB0 n="(\d+)"(?: />|>(.*?)</_0x03AE1CB0>)',t,re.S)
    T[n.upper()]=dict(n=n,v=v,w=w,sl=sl,sub=re.findall(r'<Item>(\S+?)</Item>',m.group(2) or '') if m else None,line=a,tail=t[-420:])
pickle.dump(T,open('gen3.pkl','wb'))
pickle.dump(T,open('gen3.pkl','wb'))
RS={'0x5FBD8E4D':'RIM','0x7589180F':'grp1','0x4FDCEC19':'col1','0x8AC08784':'fin1','0xB4E0AA5F':'base1','0xD4993132':'grp2','0xDD63A61F':'col2','0xB73A280D':'grp3','0x37F76518':'col3','0x5DEA4CAC':'fin2','0x838441F1':'fin3','0x815F9AAD':'base2','0xDB0D6047':'base3'}
def walk(n,d,seen):
    t=T.get(n.upper())
    if not t:print('  '*d+n,'?? not a table');return
    w=[RS[k.replace('X','x')] +'('+str(len(v))+')' for k,v in t['sl'].items() if k in RS]
    print('  '*d+n,'model',t['w'],'slots',len(t['sl']),'wheel:',' '.join(w))
    if d<5 and n not in seen:
        for x in t['sub'] or []:walk(x,d+1,seen|{n})
for n,t in T.items():
    if t['w'].upper()=='0X68A5D1EF':walk(t['n'],0,frozenset())
