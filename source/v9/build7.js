const bytes=await get('p');const orig=V.native3engine.build;
V.native3engine.build=async(...a)=>{try{const r=await orig(...a);window.__r=r;return r}catch(x){await post('buildfail',String(x.stack||x).slice(0,1800));window.__r={};throw x}};
const gc=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(k,o){return gc.call(this,k,/webgl/.test(k)?{...o,preserveDrawingBuffer:true}:o)};
V.ui.oasisProjects.read(new File([bytes],'m2.oasis')).catch(x=>post('readerr',String(x&&x.stack||x)));
for(let i=0;i<100&&!q('#nv-form');i++)await sleep(300);await sleep(2000);
await post('open',{scale:q('#nv-scale').value,appearance:q('#nv-appearance').value});
q('#nv-form').requestSubmit();for(let i=0;i<150&&!window.__r;i++)await sleep(400);
const r=window.__r;if(!r||!r.files){await post('nobuild',q('#nv-report').textContent.slice(0,1500));}else{
await bin('model.json',new TextEncoder().encode(JSON.stringify(r.summary)));await post('warn',r.summary.warnings.map(x=>V.i18n.text(x)));await post("panelcut",[V.panelCut.length,V.shifted]);
const k=await V.native3engine.oasisReplace({files:r.files,summary:r.summary,target:'cypher',occupied:[]});
await bin('cypher.zip',k.bytes);
const pages=await get('pages'),BASE=72477433856,pts=JSON.parse(new TextDecoder().decode(await get('points')));
const lv={name:'levels.rpf',size:76155065056,slice:(a,b)=>new Blob([pages.slice(a-BASE,b-BASE)])};
const cat=await V.native.lamps.load(lv,'cypher'),changes=new Map(Object.entries(pts).filter(([n])=>cat.groups.has(n)));
const smooth=JSON.parse(new TextDecoder().decode(await get('smooth')));
for(const n of changes.keys())if(smooth[n])changes.set(n,smooth[n].points);
const zmt0=await cat.write(changes,false),raw=new Uint8Array(await zmt0.arrayBuffer()),dv=new DataView(raw.buffer);
// OASIS does not know four of the Cypher's lamps (drlight_mf, drlight_mf2, taillight_m, taillight_m1): place those here
const mix=(h,b)=>{h=Math.imul(h+b|0,1025)>>>0;return (h^(h>>>6))>>>0},end=h=>{h=Math.imul(h,9)>>>0;return Math.imul((h^(h>>>11))>>>0,32769)>>>0};
const joaat=s=>end([...s].reduce((h,c)=>mix(h,c.charCodeAt(0)),0)),placed=[];
for(const [n,{points}] of Object.entries(smooth))if(!changes.has(n)){
  const k=joaat(n),hits=[];for(let o=165392;o<166480;o+=4)if(dv.getUint32(o,true)===k)hits.push(o);
  if(hits.length<1)throw Error('no table row for '+n);
  for(const o of hits){const first=dv.getUint16(o+8,true),count=dv.getUint16(o+10,true);if(count!==points.length)throw Error('point count '+n);
    points.forEach((p,j)=>p.forEach((v,c)=>dv.setFloat32(134320+16*(first+j)+4*c,v,true)))}
  placed.push([n,hits.length]);
}
let h=0x3fac7125;raw.forEach((b,i)=>{h=mix(h,i>=raw.length-12&&i<raw.length-4?0:b<<24>>24)});dv.setUint32(raw.length-8,end(h),false);
const zmt=new File([raw],zmt0.name);await bin(zmt.name,raw);await post('placed',{oasis:[...changes.keys()].length,extra:placed,emissive:V.emissive});
const ent=new Map(k.files.filter(f=>/_(mid|hi)\.zft$/.test(f.name)).map(f=>[f.name,f]));
try{await post('tablecheck',{groups:await V.compiler.lamps.inspect(zmt,'cypher',ent),size:zmt.size})}catch(x){await post('tablefail',String(x))}
await post('pack',{files:k.files.map(f=>[f.name,f.size]),fit:{...k.report.fit,review:0}});}
