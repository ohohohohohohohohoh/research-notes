// One-slot-lag witness for DEADLINE_ERASURE_GATE.md.
// Verify the recorded branch table, not a hardware measurement or a fresh optimizer.
const plan = [
 [0,"0122100",null],[1,"0102011",3],[2,"0121200",4],
 [3,"0122010",5],[4,"0122120",6],[5,"0122101",7],
 [6,"0122100",null],[7,"0122100",null]
];
const t=[-3,-2,-1,0,1,2,3];
const assert=(ok,msg)=>{if(!ok)throw new Error(msg)};
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){const r=a%b;a=b;b=r;}return a;}
class F {
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);assert(d!==0n,"zero denom");const g=gcd(n,d);this.n=n/g;this.d=d/g;if(this.d<0n){this.n=-this.n;this.d=-this.d;}}
 add(o){return new F(this.n*o.d+o.n*this.d,this.d*o.d)}
 sub(o){return this.add(new F(-o.n,o.d))}
 mul(o){return new F(this.n*o.n,this.d*o.d)}
 toString(){return this.n+"/"+this.d}
}
function isqrt(n){assert(n>=0n,"sqrt");let lo=0n,hi=1n;while(hi*hi<=n)hi*=2n;while(hi-lo>1n){const m=(hi+lo)/2n;if(m*m<=n)lo=m;else hi=m}return lo}
const Q=10n**15n;
const floorQ=f=>f.n*Q/f.d;
function check([loss,emitted,first]){
 const noLoss=plan[0][1],d=Array.from(emitted).findIndex((v,i)=>v!==noLoss[i]);
 assert((d<0?null:d+1)===first,"branch change");
 if(first!==null)assert(first>=loss+2,"violates one-lag causality");
 const v=[0,1,2].map(k=>{
  const x=t.filter((s,i)=>Number(emitted[i])===k&&i!==loss-1);
  if(x.length===1&&x[0]===0)return new F(1);
  const a=x.reduce((s,z)=>s+z*z,0),b=x.reduce((s,z)=>s+z,0);
  assert(x.length>=2&&x.length*a-b*b>0,"not estimable");return new F(a,x.length*a-b*b)
 });
 const A=v[0].add(v[1]).add(v[2]);
 const D=[v[0].sub(v[1]),v[1].sub(v[2]),v[2].sub(v[0])];
 const B=D.map(x=>x.mul(x)).reduce((u,x)=>u.add(x)).mul(new F(1,2));
 const z=isqrt(B.n*Q*Q/B.d);
 const lo=floorQ(A.add(new F(z,Q)).mul(new F(2,9)));
 const hi=floorQ(A.add(new F(z+1n,Q)).mul(new F(2,9)))+1n;
 assert(hi<=564178285202000n,"exceeds previously certified max upper");
 return {loss,emitted,first_changed:first,exact_intercept_vars:v.map(x=>x.toString()),lo_1e15:lo.toString(),hi_1e15:hi.toString()}
}
const results=plan.map(check);
console.log(JSON.stringify({scale:"1e-15",results},null,2));
