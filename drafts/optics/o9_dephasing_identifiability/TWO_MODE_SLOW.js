// node TWO_MODE_SLOW.js ; no dependencies; dimensions: target wait = 1
'use strict';
const k=Math.log(2), c=.5, eta=.5, S=[.125,.25];
const decay=(h,t)=>-Math.expm1(-h*t);
const b=s=>1-c-s;
const tr=(s,h,t)=>(c*Math.exp(-k*t)+s*Math.exp(-h*t))/(c+s);
const mean=(s,h,t)=>eta*(1-c*decay(k,t)-s*decay(h,t));
const kl=(p,q)=>p*Math.log(p/q)+(1-p)*Math.log((1-p)/(1-q));
const near=(a,x,t=2e-14)=>{if(Math.abs(a-x)>t)throw Error(a+' != '+x)};
const check=(ok,msg)=>{if(!ok)throw Error(msg)};
const proxy=(h,u,d,v)=>u===0?0:decay(h,u)**2/(d+v*u);
const rows=[];
for(const h of [.25,.1,.01,.001,.0001]){
  for(const s of S)for(const t of [0,1,2,1/h,3/h]){
    const pop=s/(s+c), z=Math.sqrt(b(s)), x=Math.sqrt(1-z*z);
    const blochPlus=[x*(pop*Math.exp(-h*t)+(1-pop)*Math.exp(-k*t)),0,z];
    near(eta*(x*blochPlus[0]+z*blochPlus[2]),mean(s,h,t));
    const pIdentity=(1+tr(s,h,t))/2,pZ=(1-tr(s,h,t))/2;
    near(pIdentity+pZ,1); near(pIdentity-pZ,tr(s,h,t));check(pZ>=-1e-15,'negative weight');
    if(t>0)near((1-c*decay(k,t)-mean(s,h,t)/eta)/decay(h,t),s,2e-11);
  }
  const gap=tr(S[1],h,1)-tr(S[0],h,1);
  near(gap,(2/15)*(Math.exp(-h)-.5));
  const upper=1-eta**2,ds=S[1]-S[0];
  for (const d of [0,1]) for(const v of [0,1]){if(d+v===0)continue;
   for (const H of [.25,2,1/h,10/h,100/h]){
    const U=Math.min(H,1/h), pi=proxy(h,U,d,v); let maxI=0;
    for(let j=0;j<=700;j++){
      const t=H*Math.exp(-j/25),a=mean(S[1],h,t),e=mean(S[0],h,t);
      const D=kl((1+a)/2,(1+e)/2),r=proxy(h,t,d,v); maxI=Math.max(maxI,r);
      check(D<=eta**2*ds**2*decay(h,t)**2/upper+2e-15,'conditional KL');
      check(r<=pi/(1-Math.exp(-1))**2*(1+2e-12),'all design budgets');
    }
    check(maxI>=pi*.97,'near grid peak');
   }
  }
  const dose=(H)=>1/proxy(h,Math.min(H,1/h),1,1);
  rows.push([h,gap,mean(S[0],h,1)-mean(S[1],h,1),dose(2),dose(Infinity)]);
}
console.log('h | true diamond gap | measured mean gap at 1 | fixed H=2 proxy cost | variable horizon proxy cost'); for(const r of rows)console.log(r.map(x=>Number(x.toPrecision(7))).join(' | '));
console.log('Passed: direct Bloch and Pauli maps, inverse, endpoint gap, Bernoulli KL, proxy cost in 75 feasible designs.');
