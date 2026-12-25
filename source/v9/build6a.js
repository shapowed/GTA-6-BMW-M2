const bytes=await get('p');const orig=V.native3engine.build;
V.native3engine.build=async(...a)=>{try{const r=await orig(...a);window.__r=r;return r}catch(x){await post('buildfail',String(x.stack||x).slice(0,1800));window.__r={};throw x}};
const gc=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(k,o){return gc.call(this,k,/webgl/.test(k)?{...o,preserveDrawingBuffer:true}:o)};
V.ui.oasisProjects.read(new File([bytes],'m2.oasis')).catch(x=>post('readerr',String(x&&x.stack||x)));
for(let i=0;i<100&&!q('#nv-form');i++)await sleep(300);await sleep(2000);
q('#nv-form').requestSubmit();for(let i=0;i<150&&!window.__r&&!(V.lampEls&&V.lampEls.reversinglight_r);i++)await sleep(300);
const pages=await get('pages'),extras=JSON.parse(new TextDecoder().decode(await get('extras'))),BASE=72477433856;
const file={name:'levels.rpf',size:76155065056,slice:(a,b)=>new Blob([pages.slice(a-BASE,b-BASE)])};
const L=V.compiler.lamps,cat=await V.native.lamps.load(file,'cypher'),out={};
for(const [name,el] of Object.entries(V.lampEls)){
  const g=cat.groups.get(name)??{name,count:extras[name].count,points:extras[name].points,addresses:Array.from({length:extras[name].count},(_,j)=>Math.round(Math.fround((j+.5)/extras[name].count)*8192))};
  const box=L.extent([el]);
  try{const d=L.distribute({...g,name},[{...el,lampName:name}],box);out[name]=d.points.map(p=>Array.from(p));await post('lamp',[name,g.count,out[name].length,el.indices.length/3,d.points[0],d.points.at(-1)])}
  catch(x){await post('lampfail',[name,String(x)])}
}
await bin('points.json',new TextEncoder().encode(JSON.stringify(out)));
