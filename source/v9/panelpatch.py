SW=open(os.environ['SWATCH']).read()
PAN=json.load(open(os.environ['PANELJSON']))
def panels(s):
    def rep(a,b,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
    # pieces baked into the big material meshes go to the panel they belong to
    rep("    model=V.model.restoreGroups(model,splits,g);\n  }else if(cuts.length||splits.length)model=V.members",r'''    model=V.model.restoreGroups(model,splits,g);
    const PAN='''+json.dumps(PAN,separators=(',',':'))+r''',groups=g.groups.map(x=>({...x,ids:x.ids.slice()})),bindings={...(spec.bindings||{})};
    const grp=k=>{let x=groups.find(x=>x.key===k);if(!x)groups.push(x={key:k,ids:[]});return x.ids};
    const LINK={door_lf:'door_dside_f',door_rf:'door_pside_f',steering:'steeringwheel'},made=[];
    const list=[];
    for(const p of model.parts){
      const lab=PAN[p.id];if(!lab){list.push(p);continue}
      assert(lab.length*3===p.indices.length,'panel labels '+p.id);
      const names=['',...new Set(lab.filter(Boolean))];
      V.model.partitionFaces(p,Uint8Array.from(lab,x=>names.indexOf(x)),names.length).forEach((q,i)=>{
        if(i){q.id=p.id+'x'+names[i].replace('_','');grp(names[i]).push(q.id);bindings[q.id]=LINK[names[i]]||'chassis';made.push([q.id,q.indices.length/3]);
          if(spec.edits?.[p.id])q.edit=spec.edits[p.id]}
        else q.id=p.id;
        list.push(q);
      });
    }
    model.parts=list;assert(model.parts===list,'model parts');
    for(const x of groups)if(x.key==='body')x.ids=x.ids.filter(i=>i!=='n2121p0');grp('trunk').push('n2121p0');
    const wing=groups.findIndex(x=>x.key==='wing');grp('trunk').push(...groups[wing].ids);groups.splice(wing,1);
    spec={...spec,grouping:{...g,groups},bindings};V.panelCut=made;
  }else if(cuts.length||splits.length)model=V.members''')
    rep("assert(moved===7,'cabin parts '+moved);","assert(moved===10,'cabin parts '+moved);")
    # seat rails follow their seat; belt strap and buckle go back 8 cm together, clear of seat and pillar
    rep("    let moved=0;\n","    let moved=0;const SH="+json.dumps(json.load(open(os.environ['SHIFTJSON'])),separators=(',',':'))+""";V.shifted=[];
    for(const p of parts)for(const {d,p:q} of SH[p.id]||[]){let n=0;const hit=new Set();
      for(let i=0;i<p.positions.length;i+=3)for(let j=0;j<q.length;j+=3)
        if(Math.abs(p.positions[i]-q[j])<1e-4&&Math.abs(p.positions[i+1]-q[j+1])<1e-4&&Math.abs(p.positions[i+2]-q[j+2])<1e-4){hit.add(j);n++;for(let k=0;k<3;k++)p.positions[i+k]+=d[k];break}
      assert(hit.size===q.length/3,'shifted vertices '+p.id+' '+hit.size+' of '+q.length/3);p.bounds=bounds([p]);V.shifted.push([p.id,n])}
""")
    # hood and trunk turn about the Cypher's own hinges
    rep("    if(role==='bonnet'||role==='boot')position[1]=role==='bonnet'?box[1]:box[4];","    if(role==='bonnet')position.splice(0,3,0,.73,.625);\n    if(role==='boot')position.splice(0,3,0,-1.662,.709);")
    # lens settings of the Cypher's own lamp glass, which switch the colour tint on
    rep("rule.uniforms.forEach((x,j)=>a.dword(d+8+4*j,x));","rule.uniforms.forEach((x,j)=>{const T={132:1,136:1,144:1,148:.3,24:.1,304:.26,308:.91,336:.15,340:1};if(name==='trim'&&T[4*j]!==undefined)x=new Uint32Array(Float32Array.of(T[4*j]).buffer)[0];a.dword(d+8+4*j,x)});")
    # glow surfaces sample the same plain patches as the Cypher's lamps
    rep("  applySurface(vb,part);\n}\nfunction verify({gpu,levels,buffer},bones,lamps){",r'''  const SW='''+SW+r''';
  if(/^(?:taillight|reversinglight|indicator_[lr]r)/.test(part.lampName)){const l=vb.lanes.find(x=>x.ch===13),c=level==='hi'?0x02ffffff:0x020000ff;for(let i=0;i<vb.count;i++)bytes.setUint32(l.start+4*i,c,true)}
  const own=SW[level==='hi'?'hi':'mid'][part.lampName]??SW.hi[part.lampName]??SW.hi.taillight_l;
  for(const ch of [3,4,14]){const l=vb.lanes.find(x=>x.ch===ch);if(!l)continue;for(let i=0;i<vb.count;i++)bytes.setUint32(l.start+4*i,own[ch],true)}
}
function verify({gpu,levels,buffer},bones,lamps){''')
    return s
