// node TWO_MODE_SLOPE.js ; no dependencies.
'use strict';
const c=.5,k=Math.log(2),eta=.5,a=.125,b=.25;
const near=(x,y,t=8e-14)=>{if(Math.abs(x-y)>t)throw Error(x+' != '+y)};
const ck=(ok,msg)=>{if(!ok)throw Error(msg)};
const f=x=>-Math.expm1(-x),rate=(h,s)=>h/(4*s);
const mu=(s,h,t)=>eta*(1-c*f(k*t)-s*f(rate(h,s)*t));
const T=(s,h)=>(c/2+s*Math.exp(-rate(h,s)))/(c+s);
const g=x=>x<1e-4?x*x*(.5+x*(-1/3+x*(1/8-x/30))):f(x)-x*Math.exp(-x);
const rows=[];
for(const h of [.1,.01,.001,.0001]){
 const gap=T(b,h)-T(a,h);
 near(gap,Math.exp(-h)/3-Math.exp(-2*h)/5-1/15);
 for(const t of [0,.5,1,2,5,1/h,20/h]){
  near(mu(a,h,t)-mu(b,h,t),eta/8*f(h*t)**2);
  for(const s of [a,.16,.19,.21,b]){
   const l=rate(h,s),x=t*l,sl=g(x);
   ck(sl+1e-18>=Math.min(1,h*t)**2/(2*Math.E),'lower slope bound');
   ck(sl<=2*Math.min(1,h*t)**2+1e-16,'upper slope bound');
   const der=c*(Math.exp(-l)-.5)/(c+s)**2+l*Math.exp(-l)/(c+s);
   ck(der>=2/9 && der<6/5,'target derivative');
   const eps=1e-6;near((T(s+eps,h)-T(s-eps,h))/(2*eps),der,2e-10);
   if(t===1/h){
    let L=a,R=b; const y=mu(s,h,t);
    for(let j=0;j<60;j++){const m=(L+R)/2;if(mu(m,h,t)>y)L=m;else R=m;}
    near((L+R)/2,s,2e-14);
   }
  }
 }
 rows.push([h,gap,eta/8*f(h)**2]);
}
console.log('h, unhalved diamond gap, signed mean gap at wait 1');
for(const r of rows)console.log(r.map(x=>Number(x.toPrecision(7))).join(' | '));
console.log('Passed: exact endpoint gaps; raw/channel derivative bounds; independent derivative checks and bisection.');