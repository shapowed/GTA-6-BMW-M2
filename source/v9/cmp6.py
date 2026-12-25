import zipfile,json,collections
z=zipfile.ZipFile('out6/cypher.zip')
for n in z.namelist():
    if n.endswith(('.zft','.dgtex','.vibadge')):open('new6/'+n.split('/')[-1],'wb').write(z.read(n))
a=json.load(open('out5/model.json',encoding='utf-8'));b=json.load(open('out6/model.json',encoding='utf-8'))
f=lambda s:sorted((p.get('name'),p.get('role')) for p in s['damageParts']);print('damage same',f(a)==f(b),len(f(b)),set(f(a))^set(f(b)))
na=[x['name'] for x in a['bones']];nb=[x['name'] for x in b['bones']];su=('_lf','_rf','_lr','_rr','_drive')
print('only old',[n for n in na if n not in nb and not n.endswith(su)],'only new',[n for n in nb if n not in na and not n.endswith(su)],len(na),len(nb))
pa={x['name']:x['position'] for x in a['bones']};off={}
for x in b['bones']:
    n=x['name']
    if n in pa and not x.get('suspensionRole'):
        d=[round(q-r,3) for q,r in zip(x['position'],pa[n])]
        if max(map(abs,d))>.004:off[n]=d
print('moved differently',off)
la={(p['id'],p['link']) for p in a['assignments']};lb={(p['id'],p['link']) for p in b['assignments']};d=lb-la
print('links changed',len(d),collections.Counter(l for _,l in d))
for l in b['layers']:print(l,{k:b['layers'][l].get(k) for k in('trianglesPerLayer','draws','maxVertexErrorMm','paintTriangles','omitted')},'old',a['layers'][l]['trianglesPerLayer'],a['layers'][l].get('paintTriangles'))
