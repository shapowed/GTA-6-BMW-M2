import os
P7={};exec(open(os.environ.get('PATCH7','patch7.py'),encoding='utf-8').read(),P7)

def apply(s):
    s=P7['apply'](s)
    def rep(a,b,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
    # v9: the game's window animation gives the Cypher's own joint offset from the door hinge
    rep("    const center=mid(bounds(glass));\n    if(door){","    let center=mid(bounds(glass));\n    if(door){\n      if(!previewModel){const h=bones[byName.get(door)].position,o=[corner[0]==='l'?.1387999951839447:-.1387999951839447,-.8001999855041504,.39719998836517334];center=h.map((v,i)=>v+o[i])}")
    # v9: clear outer light covers, values of the Cypher's own headlight and tail light cases (its material 24)
    a="const T={132:1,136:1,144:1,148:.3,24:.1,304:.26,308:.91,336:.15,340:1};"
    rep(a,"const T={132:1,136:1,144:1,148:.3,24:.2,112:0,288:1,304:0,308:0,312:0,320:0,336:0,340:1};")
    return s
