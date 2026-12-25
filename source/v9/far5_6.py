import sys;CK=sys.argv[1];sys.argv=['x',CK,'t.png','cypher:0','new6'];exec(open('cullview.py').read().split("t,lv=")[0])
o=Image.new('RGB',(2400,1080))
for j,d in enumerate(('new5','new6')):
    F=read(Path(d+'/cypher.zft'));T,C=scene(F,0,{});import collections;c=collections.Counter()
    for s in F.sec:
        if s.n>2:
            for n in np.array(F.names)[s.js[s.T[:,0]]]:c[str(n).split('_')[0]]+=1
    print(d,len(T),c.most_common(12))
    for i,(c_,a) in enumerate((((-5,3,1.5),(0,0,.4)),((4.5,-4.2,1.8),(0,0,.4)),((0,-5.5,1.2),(0,0,.4)))):o.paste(view(T,C,c_,a),(800*i,540*j))
o.save('far6.png')
