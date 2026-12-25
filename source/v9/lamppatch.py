import json,os
LAB=json.load(open(os.environ['LAMPJSON']))
PTS=open(os.environ['LAMPPTS']).read() if os.environ.get('LAMPPTS') else '{}'
def lamps(s):
    def rep(a,b,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
    # only light controls which the Cypher itself has
    rep("'headlight_l','headlight_r','headlight_hi_l','headlight_hi_r','brakelight_l','brakelight_r',\n  'indicator_lf','indicator_rf','indicator_lr','indicator_rr','taillight_l','taillight_r','reversinglight_l','reversinglight_r']);\nconst axes",
        "'headlight_l','headlight_r','headlight_hi_l','headlight_hi_r','drlight_lf','drlight_rf','drlight_mf','drlight_mf2',\n  'indicator_lf','indicator_rf','indicator_lr','indicator_rr','taillight_l','taillight_r','taillight_m','taillight_m1','reversinglight_l','reversinglight_r']);\nconst axes")
    rep("const front=name=>/^(?:headlight|indicator_[lr]f)/.test(name);\nconst left=name=>/_l[fr]?$/.test(name);",
        "const front=name=>/^(?:headlight|drlight|indicator_[lr]f)/.test(name);\nconst left=name=>/_l[fr]?$|^drlight_mf$|^taillight_m$/.test(name);")
    # separate LED parts, taken from the finished part list
    rep("  const lamps=lampsEngine.resolve({parts:damage.parts,",r'''  if(!previewModel){
    const LAB='''+json.dumps(LAB,separators=(',',':'))+r''';
    let cut=0;
    for(const p of damage.parts.slice()){
      const lab=LAB[p.id];if(!lab)continue;
      assert(lab.length*3===p.indices.length,'lamp labels '+p.id);cut++;
      const sets=new Map();
      lab.forEach((e,i)=>{if(!sets.has(e))sets.set(e,[]);sets.get(e).push(p.indices[3*i],p.indices[3*i+1],p.indices[3*i+2])});
      const make=(e,ix)=>{
        const at=new Map(),q={...p,indices:new Uint32Array(ix.length)},src=[];
        ix.forEach((v,i)=>{if(!at.has(v)){at.set(v,src.length);src.push(v)}q.indices[i]=at.get(v)});
        const pick=(a,w)=>{const r=new a.constructor(src.length*w);src.forEach((v,i)=>{for(let k=0;k<w;k++)r[i*w+k]=a[v*w+k]});return r};
        q.positions=pick(p.positions,3);q.normals=pick(p.normals,3);
        for(const k of ['uv','lampUV'])if(p[k]&&p[k].length)q[k]=pick(p[k],2);
        q.bounds=bounds([q]);
        if(e){q.id=p.id+'@'+e;q.name='emitter '+e;q.material='emitter '+e;q.lampEl=e;q.keep=true}
        return q;
      };
      const list=[...sets].map(([e,ix])=>make(e,ix));
      damage.parts.splice(damage.parts.indexOf(p),1,...list);
    }
    V.lampCut={cut,parts:damage.parts.filter(p=>p.lampEl).map(p=>[p.id,p.link,p.indices.length/3])};
  }
  const lamps=lampsEngine.resolve({parts:damage.parts,''')
    rep("    const side=corner(name),cornerGroup=groups[side],hit=",r'''    const PTS='''+PTS+r''';
    const el=({headlight:'low',headlight_hi:'high',drlight:front(name)&&/_[lr]f$/.test(name)?'drl_outer':'drl_inner',
      indicator:front(name)?'turn_f':'turn_r',taillight:/_m1?$/.test(name)?'tail_mid':'tail',reversinglight:'reverse'})[name.replace(/_(?:[lr][fr]?|mf2?|m1?)$/,'')];
    const own=m.parts.find(p=>p.lampEl===el&&(p.bounds[0]+p.bounds[3]<0)===left(name));
    if(own){
      const c=[0,1,2].map(k=>(own.bounds[k]+own.bounds[k+3])/2);let q,best=Infinity;
      for(let i=0;i<own.positions.length/3;i++){const v=at(own.positions,i),d=delta(v,c);if(d<best){best=d;q=v}}
      (V.lampEls??={})[name]={id:own.id,positions:own.positions.slice(),normals:own.normals.slice(),indices:own.indices.slice()};
      points[name]=PTS[name]?PTS[name].map(p=>p.slice()):[q];sources[name]='model';parents[name]=front(name)?own.link:'chassis';surfaces[name]=own.id;continue;
    }
    const side=corner(name),cornerGroup=groups[side],hit=''')
    # every triangle of an LED part belongs to its light; no automatic strips
    rep("  if(!suitable(name,p))return;","  return;")
    rep("  if(!hit&&strip.length){","  if(!hit&&strip.length){") if 0 else None
    # lamp covers: clear or red lamp lens, not car window glass
    rep("    const role=surfaceRole(m,e),part={","    const role=!previewModel&&/^n209(4p0g[1-4]|5p0(g1)?)$/.test(m.id)?'车灯':surfaceRole(m,e),part={")
    rep("  const label=p.name+' '+p.material;\n  if(other.test(label))return false;","  const label=p.name+' '+p.material;\n  if(/^n209(4p0g[1-4]|5p0(g1)?)$/.test(p.id))return true;\n  if(other.test(label))return false;")
    rep("  else if(part.lampLens||part.lampHousing&&!part.badgeUV)lamps.applySurface(vb,part);","  else if(part.lampLens||part.lampHousing&&!part.badgeUV)lamps.applySurface(vb,part);\n  if(part.sourceLens||part.lampLens){const d=new DataView(vb.bytes.buffer,vb.bytes.byteOffset),red=/^n2095/.test(part.id),rear=red||part.positions[1]<0;const set={12:red?0x5a00000e:rear?0x54000002:0x30000002,3:0x1fd70019,4:rear?0x1b351d14:0x1ad51d12,14:rear?0x1fea0039:0x1fa4001e,15:rear?0x1fe80020:0x1fc00011};if(red)set[1]=0xff05ff3f;for(const l of vb.lanes)if(Object.hasOwn(set,l.ch))for(let i=0;i<vb.count;i++)d.setUint32(l.start+4*i,set[l.ch],true)}")
    rep("    for(let i=0;i<vb.n;i++)assert.equal(gpu.getUint32(field.offset+4*i,true),value,'invalid lamp cover colour');",
        "    for(let i=0;i<vb.n;i++){const c=gpu.getUint32(field.offset+4*i,true);assert(c===value||ch===1&&c===0xff05ff3f&&/^taillightcase/.test(bone.name)||ch===12&&[0x5a00000e,0x54000002,0x30000002].includes(c),'invalid lamp cover colour')}")
    # third brake light: glow copy on the joint the game already drives
    rep("  for(const {name,bone,positions,normals,indices,u,uv} of rows){\n    const light=",r'''  for(const p of source)if(p.link==='brakelight_m'&&p.role==='车灯'&&!p.sourceLens){
    const positions=p.positions.slice();for(let i=1;i<positions.length;i+=3)positions[i]-=.0015;
    output.push({id:'@light/brakelight_m',name:'brakelight_m',link:p.link,bone:p.bone,role:'车灯',paintable:false,positions,normals:p.normals,indices:p.indices,
      lampName:'brakelight_m',lampUV:Float32Array.from({length:positions.length/3*2},(_,i)=>surfaceUV(p,i>>1)[i&1]),lampU:new Int16Array(positions.length/3).fill(4096)});
  }
  for(const {name,bone,positions,normals,indices,u,uv} of rows){
    const light=''')
    rep("      }else if(bones[index].lampControl){\n        assert(selector===11","      }else if(bones[index].lampControl||name==='brakelight_m'&&selector===11){\n        assert(selector===11")
    # every light gets OASIS's own cover on a <light>_glass joint, as on the stock car (OASIS skips rear lights and lamps with an imported cover)
    rep("    if(!front(name))continue;\n    const c=cases.find(p=>p.id===id);","    if(lamps.parents[name]&&id&&!Object.hasOwn(joints,name+'_glass')){lenses[name]=name+'_glass';continue}\n    const c=cases.find(p=>p.id===id);")
    # OASIS's own station placement, used by the scenario
    rep("defaults:Object.freeze(defaults),prepare,","defaults:Object.freeze(defaults),distribute,extent,prepare,")
    return s
