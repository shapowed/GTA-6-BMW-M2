import json,os
SUS=json.load(open(os.environ['SUSJSON']))
def apply(s):
    def rep(a,b,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
    # 1. Cypher suspension skeleton
    a=s.index("function appendSuspension(bone,k,{center,radius,width}){");e=s.index("module.exports={appendSuspension,anchorFlags,verifySuspension};")
    s=s[:a]+"const STOCKSUS="+json.dumps(SUS,separators=(',',':'))+r''';
function appendSuspension(bone,k){
  const names=new Map(STOCKSUS[k].map(r=>[r[0],r[4]]));
  for(const [role,parent,position,rotation,name] of STOCKSUS[k])
    bone(name,position,parent?names.get(parent):'chassis',{rotation,corner:k,suspensionRole:role});
}
function anchorFlags(role){
  if(!role)return;
  if(['sus_mp_car','drive_shaft_end_cap'].includes(role))return 1;
  if(['anti_roll_bar_orient','deform_skinbone_003','deform_skinbone_004','shock_01_female_lookat','shock_01_male_target','spacer_sus'].includes(role))return 513;
  return 512;
}
function verifySuspension(buffer,bones,expected){
  if(!bones.some(b=>b.name==='sus_mp_car_lf'))return;
  const H=globalThis.VW.compiler.hinges,{near,row,transform}=H.math;
  const r=H.reader(buffer,bones.length),{ref,w,u,vec}=r,none=65535,joints=new Map(bones.map(b=>[b.name,b]));
  const grid=u(160)?H.damageHierarchy(r):null,full=grid?ref(ref(160,336)+32,48*bones.length):0,compact=grid?ref(ref(232,208)+32,8*bones.length):0;
  let anchors=0,count=0;
  for(const k of ['lf','rf','lr','rr']){
    const names=new Map(STOCKSUS[k].map(x=>[x[0],x[4]]));
    for(const [role,parent,position,,name] of STOCKSUS[k]){
      const b=joints.get(name);
      assert(b&&bones[b.parent]?.name===(parent?names.get(parent):'chassis'),'suspension parent '+name);
      assert(near(row(b.world,3),position,.00005),'suspension position '+name);
      if(expected)assert(expected[b.index]?.suspensionRole===role&&expected[b.index]?.corner===k,'suspension role '+name);
      const motion=role.endsWith('_lookat')||role.endsWith('_target')||['wheel','wheel_turn','wheel_drive','spacer_wheel'].includes(role)||/^wheel_[lr][fr]_drive$/.test(name);
      const translate=role.startsWith('spacer_')||role==='wheel'||/^wheel_[lr][fr]_drive$/.test(name);
      assert.equal(u(r.bones+80*b.index+64)&0x40070,(motion?0x40000:0)|(translate?0x70:0),'suspension flags '+name);count++;
      if(!grid)continue;
      const a=full+48*b.index,c=compact+8*b.index,kind=anchorFlags(role);
      assert(w(a)===kind&&w(a+2)===b.parent&&w(a+6)===none&&w(c+4)===none&&w(c+6)===b.parent,'suspension damage '+name);
      assert(w(c)===(kind===1?0:none)&&w(c+2)===w(c),'suspension compact '+name);
      assert(near(transform(vec(a+32,4),vec(a+16)),b.world,.00004),'suspension damage pose '+name);
      if(kind&1){assert(w(a+4)===0&&near(grid.resolve(grid.list[0],a+8),row(b.world,3),.00012),'suspension anchor '+name);anchors++}
      else assert(w(a+4)===none&&w(a+8)===none,'suspension sample '+name);
    }
  }
  return {corners:4,joints:count,anchors};
}
'''+s[e:]
    # 2. Cypher coordinates, wheels and cabin
    rep("  const {convert:point}=coordinates(model.bounds,front,scale);\n  const origin=point([0,0,0]).map(x=>-x);",
        "  const {convert:rawPoint}=coordinates(model.bounds,front,scale);\n  const FIT=[0,-.0867,.37077],point=p=>add(rawPoint(p),FIT);\n  const origin=point([0,0,0]).map(x=>-x);")
    rep("  const box=bounds(parts),dim=diff(box.slice(3),box.slice(0,3));\n  assert(box.every",r'''  if(!previewModel){
    const by={};for(const g of spec.grouping.groups)for(const id of g.ids)by[id]=g.key;
    const MOVE={seat_l:[-.043,-.04,0],seat_r:[.034,-.04,0],steering:[-.043,-.02,.045]};
    let moved=0;
    for(const p of parts){const d=MOVE[by[p.id]];if(!d)continue;moved++;
      for(let i=0;i<p.positions.length;i++)p.positions[i]+=d[i%3];p.bounds=bounds([p]);}
    assert(moved===7,'cabin parts '+moved);
    const HUB={lf:[-.7678626,1.3439,-.0038566],rf:[.7678626,1.3439,-.0038566],lr:[-.7879623,-1.3463146,-.0157345],rr:[.7879623,-1.3463146,-.0157345]},HALF={f:.1175,r:.1275};
    const sets={lf:[],rf:[],lr:[],rr:[]};
    for(const p of parts)if(/Wheel1A|Calliper/.test(p.material)||/^wheel_/.test(by[p.id]||'')){const c=mid(p.bounds);sets[(c[0]<0?'l':'r')+(c[1]>0?'f':'r')].push(p)}
    V.swapWheels={};
    for(const k in sets){
      const b=bounds(sets[k]),c=mid(b),t=HUB[k],w=b[3]-b[0],r=Math.max(b[4]-b[1],b[5]-b[2])/2;
      assert(w>.2&&w<.35&&r>.3&&r<.34,'wheel '+k+' '+w+' '+r);
      const s=[2*HALF[k[1]]/w,.334/r,.334/r];V.swapWheels[k]={from:c,to:t,w,r,parts:sets[k].length};
      for(const p of sets[k]){for(let i=0;i<p.positions.length;i++){const j=i%3;p.positions[i]=t[j]+(p.positions[i]-c[j])*s[j]}
        p.bounds=bounds([p]);p.swapWheel=k;}
    }
    V.swapHub=k=>({center:HUB[k].slice(),radius:.334,width:2*HALF[k[1]]});
  }
  const box=bounds(parts),dim=diff(box.slice(3),box.slice(0,3));
  assert(box.every''')
    rep("  const targets=spec.bindings||{};\n  for(const p of parts){\n    const manual=Object.hasOwn(targets,p.id);",
        "  const targets={...(spec.bindings||{})};\n  for(const p of parts)if(p.swapWheel)targets[p.id]='wheel_'+p.swapWheel;\n  for(const p of parts){\n    const manual=Object.hasOwn(targets,p.id);")
    rep("    const wheel=wheels[k];\n    assert(wheel&&wheel.radius>.08,","    if(V.swapHub&&!previewModel)wheels[k]=V.swapHub(k);\n    const wheel=wheels[k];\n    assert(wheel&&wheel.radius>.08,")
    # 3. right wheels as modelled, never half-turned
    rep("const rightMount=spec.rightMount===undefined?'game':spec.rightMount;","const rightMount='source';")
    # 4. seats where the game's animations put the occupants
    rep("rim:rim||savedPivot,seats:spec.seats,grouping:spec.grouping});","rim:rim||savedPivot,seats:previewModel?spec.seats:{...spec.seats,dside:[-.402,-.15,.243],pside:[.438,-.15,.279]},grouping:spec.grouping});")
    rep("  function bone(name,position,parent='chassis',props={}){\n    assert(valid(position)","  const SEATS={seat_base_lf_mover:[-.406,-.214,-.056],seat_base_lf:[-.406,-.214,-.056],seat_recline_lf_mover:[-.402,-.472,.098],seat_back_lf:[-.402,-.472,.098],seat_base_rf_mover:[.407,-.214,-.056],seat_base_rf:[.407,-.214,-.056],seat_recline_rf_mover:[.403,-.472,.098],seat_back_rf:[.403,-.472,.098]};\n  function bone(name,position,parent='chassis',props={}){\n    if(!previewModel&&SEATS[name])position=SEATS[name];\n    assert(valid(position)")
    # 5. one plain collision cylinder per wheel, game wheels drawn by the game (mesh wheels only in the far model)
    rep("  if(requested==='source')return {requested,mode:'source'};",r'''  {
    const left=new Set(corners);m.physicalParts=[];
    for(const p of m.parts){
      const k=/^wheel_(lf|rf|lr|rr)$/.exec(p.link)?.[1];
      if(!k){m.physicalParts.push(p);continue}
      if(!left.delete(k))continue;
      const {center:[x,y,z],radius:r,width}=m.wheels[k],positions=[];
      for(const u of [x-width/2,x+width/2])for(let j=0;j<16;j++)positions.push(u,y+r*Math.cos(j*Math.PI/8),z+r*Math.sin(j*Math.PI/8));
      const ix=[];for(const o of [0,16])for(let j=1;j<15;j++)ix.push(o,o+j,o+j+1);
      m.physicalParts.push({id:p.id,name:p.name,link:p.link,bone:p.bone,positions:Float32Array.from(positions),indices:Uint32Array.from(ix)});
    }
    assert(!left.size,'missing wheel');
    return {requested:'source',mode:'source'};
  }''')
    rep("visible=lamps.visible(m.lamps,m.parts);","visible=lamps.visible(m.lamps,level==='base'?m.parts:m.parts.filter(p=>!/^wheel_/.test(p.link)));")
    rep("complete(visible).concat(m.covers||[])","complete(visible).concat(level==='base'?m.covers||[]:[])")
    rep("assert.equal(wheelNames.size,4,'模型缺少完整的四轮绘制分组');","assert.equal(wheelNames.size,level==='base'?4:0,'wrong number of drawn wheels');")
    exec(open(os.environ['LAMPPATCH'],encoding='utf-8').read(),globals());s=lamps(s);exec(open(os.environ['PANELPATCH'],encoding='utf-8').read(),globals());s=panels(s);exec(open(os.environ['GLOWPATCH'],encoding='utf-8').read(),globals());return glow(s)
