// Replays the published 645-row public timing file. No new GPU measurement.
const fs = require("node:fs");
const csv = fs.readFileSync(process.argv[2] || __dirname + "/raw.csv", "utf8").trim().split(/\r?\n/);
const fields = csv.shift().split(",");
const rows = csv.map(line => Object.fromEntries(line.split(",").map((v,i)=>[fields[i],v])));
const ref = new Map(), arms = new Map();
function add(m,key,row){if(!m.has(key))m.set(key,[]);m.get(key).push(+row.prefill_event_ms)}
for(const row of rows){
  const key=row.batch+","+row.length;
  if(row.stage==="evaluation")add(ref,key,row);
  else if(row.within_budget==="True"){
    const id=row.seed+","+row.method;
    if(!arms.has(id))arms.set(id,new Map());
    add(arms.get(id),key,row);
  }
}
const med=a=>a.slice().sort((x,y)=>x-y)[Math.floor(a.length/2)];
if(rows.length!==645||ref.size!==24)throw Error("Unexpected timing data");
function score(tr){
  const items=[...tr].map(([key,v])=>({key,y:med(v),z:key.split(",").map(Number)}));
  let err=0;
  for(const [k,ys] of ref){
    const x=k.split(",").map(Number);
    const nearest=items.map(p=>({p,d:Math.hypot(Math.log2(x[0])/3-Math.log2(p.z[0])/3,(Math.log2(x[1])-4)/4-(Math.log2(p.z[1])-4)/4)})).sort((a,b)=>a.d-b.d).slice(0,3);
    err+=Math.abs(nearest.reduce((a,b)=>a+b.p.y/b.d,0)/nearest.reduce((a,b)=>a+1/b.d,0)-med(ys));
  }
  return err/ref.size;
}
const out=[];
for(const seed of [73,101,431]){
  const rm=arms.get(seed+",random"),cm=arms.get(seed+",coverage");
  const keys=[...rm.keys()];
  if(rm.size!==26||cm.size!==25||keys[0]!=="2,88")throw Error("Unexpected arm or anchor");
  const trials=keys.slice(1).map(k=>score(new Map([...rm].filter(([a])=>a!==k))));
  out.push({seed,random:score(rm),coverage:score(cm),last_removed:trials.at(-1),min:Math.min(...trials),max:Math.max(...trials)});
}
const means=Object.fromEntries(["random","coverage","last_removed","min","max"].map(k=>[k,out.reduce((v,x)=>v+x[k],0)/out.length]));
console.log(JSON.stringify({rows:rows.length,heldout:ref.size,out,means},null,2));
