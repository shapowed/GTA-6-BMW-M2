// Step 2: move plate_r under the boot lid with OASIS's own routine (vertex, collision, damage and name indexes follow).
const fs=require('fs'),path=require('path');
const oasis='C:/Users/YOURNAME/Desktop/Output/OASIS-Easy/source/native3/';
require(oasis+'plates.cjs');const V=require(oasis+'workshop.cjs'),C=V.compiler;
for(const f of ['cypher','cypher_mid','cypher_hi']){
  const file=fs.readFileSync(path.join(__dirname,'stage',f+'.zft'));
  const body=new Uint8Array(file).slice().buffer;   // OASIS reads the whole file, header included
  const level=f==='cypher'?'base':f.split('_')[1];
  const plan=C.plateSockets.relink(body,level,{rear:'rearLid'});
  fs.writeFileSync(path.join(__dirname,f+'.zft'),Buffer.from(body));
  fs.writeFileSync(path.join(__dirname,'stage',f+'.plan.json'),JSON.stringify({order:plan.order,changed:[...plan.changed]}));
  console.log(f,level,'changed',[...plan.changed],'new index of plate_r',plan.map[152]);
}
