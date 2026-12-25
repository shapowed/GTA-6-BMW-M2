# lamps that light up: smooth numbering along each lamp, and the game's "emissive bones" list, which OASIS never writes
import json,os
SM=json.load(open(os.environ['LAMPSMOOTH']))
def glow(s):
    def rep(a,b,n=1):
        nonlocal s
        c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
    rep("async function tier(m,level,motionCache={}){","const GLOWCURVE="+json.dumps({k:{'n':v['n'],'curve':v['curve']} for k,v in SM.items()},separators=(',',':'))+r''';
V.lampSmooth=new Set(Object.keys(GLOWCURVE));
// distance along the lamp, as on the stock strips, instead of the nearest loose point
V.lampAddress=(name,pos)=>{
  const {n,curve:C}=GLOWCURVE[name],L=[0];
  for(let i=1;i<C.length;i++)L.push(L[i-1]+Math.hypot(C[i][0]-C[i-1][0],C[i][1]-C[i-1][1],C[i][2]-C[i-1][2]));
  const u=new Int16Array(pos.length/3);
  for(let v=0;v<u.length;v++){
    const p=[pos[3*v],pos[3*v+1],pos[3*v+2]];let best=Infinity,at=0;
    for(let i=0;i+1<C.length;i++){
      const d=C[i+1].map((x,k)=>x-C[i][k]),l=d[0]**2+d[1]**2+d[2]**2,t=Math.min(1,Math.max(0,((p[0]-C[i][0])*d[0]+(p[1]-C[i][1])*d[1]+(p[2]-C[i][2])*d[2])/l));
      const e=Math.hypot(...C[i].map((x,k)=>x+t*d[k]-p[k]));if(e<best){best=e;at=L[i]+t*(L[i+1]-L[i])}
    }
    u[v]=Math.round(Math.min(1-.5/n,Math.max(.5/n,at/L.at(-1)))*8192);
  }
  return u;
};
// joints that may glow, with their surface area over all levels. Without it the game leaves every lamp surface dark.
function emissiveBones(a,sk,sections,level){
  const area=new Map();
  for(const p of sections)if(p.lampName){
    let s=0;const q=p.positions;
    for(let i=0;i<p.indices.length;i+=3){
      const [x,y,z]=[0,1,2].map(k=>3*p.indices[i+k]),u=[0,1,2].map(k=>q[y+k]-q[x+k]),w=[0,1,2].map(k=>q[z+k]-q[x+k]);
      s+=.5*Math.hypot(u[1]*w[2]-u[2]*w[1],u[2]*w[0]-u[0]*w[2],u[0]*w[1]-u[1]*w[0]);
    }
    area.set(p.bone,(area.get(p.bone)??0)+s*(level==='mid'?2:1));
  }
  const n=area.size;if(!n)return 0;
  const at=a.alloc(0xb8+8*n,16),d=(o,...v)=>v.forEach((x,i)=>a.dword(at+o+4*i,x));
  assert.equal(a.view.getUint32(sk+80,true),0,'emissive list slot in use');
  d(0x18,1,1,8);d(0x40,1,0,2,2,0x28);a.link(at+0x58,at);
  d(0x60,0xffff0001,level==='mid'?0x845656da:0x828c5216,0xdb82b1cc);
  d(0x78,0xdb82b1cc,0xffff0018,0,0,n,n,0x28);d(0x98,0xfae1878f,0xffff0017,0,0,n,n,8+4*n);
  [...area].forEach(([bone,s],i)=>{assert(Number.isInteger(bone)&&bone>0&&s>0);d(0xb8+4*i,bone);a.floats(at+0xb8+4*n+4*i,[s])});
  a.link(sk+80,at);return n;
}
async function tier(m,level,motionCache={}){''')
    rep("  const buf=a.pack(),file=cfg.label+'.zft',","  if(level!=='base')(V.emissive??={})[level]=emissiveBones(a,rig.sk,sections,level);\n  const buf=a.pack(),file=cfg.label+'.zft',")
    rep("lampName:name,lampUV:new Float32Array(uv),lampU:new Int16Array(u)};","lampName:name,lampUV:new Float32Array(uv),lampU:V.lampSmooth.has(name)?V.lampAddress(name,positions):new Int16Array(u)};")
    # the address check: smooth lamps are numbered along a curve, so only the binding and the range are fixed
    rep("const q=f[15].offset+v*4,u=gpu.getInt16(q,true),p=target.get(u);","const q=f[15].offset+v*4,u=gpu.getInt16(q,true),smooth=V.lampSmooth.has(name),p=smooth?u>0&&u<8192&&[0,0,0]:target.get(u);if(smooth)for(const k of target.keys())matches.get(joint).add(k);")
    return s
