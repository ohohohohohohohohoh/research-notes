"use strict";
// Exact arithmetic only. Run with: node ROOT_GRID_RELAXATION_CHECK.js
// This checks the small exact examples, not any floating-point SDP solver.
function gcd(x,y) { x=x<0n?-x:x; y=y<0n?-y:y; while(y) [x,y]=[y,x%y]; return x; }
function F(n,d=1n) { n=BigInt(n);d=BigInt(d);if(!d)throw Error("division by zero");if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g]; }
const add=(a,b)=>F(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
const sub=(a,b)=>F(a[0]*b[1]-a[1]*b[0],a[1]*b[1]);
const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const show=a=>a[1]===1n?String(a[0]):String(a[0])+"/"+String(a[1]);
const le=(a,b)=>sub(a,b)[0]<=0n;
const power=(a,n)=>F(a[0]**BigInt(n),a[1]**BigInt(n));
const sum=a=>a.reduce(add,F(0));
const assert=(b,s)=>{if(!b)throw Error(s)};
const O=F(1),Z=F(0),b=F(1,3),r=F(3,4),phys=[F(1,4),F(1,2),O];
const m=Array.from({length:5},(_,j)=>mul(b,sum(phys.map(x=>power(x,j)))));
function fixture(a,t,expectedD) {
  let omega=phys.slice(0,2).map(x=>mul(b,mul(sub(x,a),sub(r,x))));
  // Cardinal interpolation coefficients at 1 are (-2,3).
  let denom=add(div(F(4),omega[0]),div(F(9),omega[1]));
  let d=div(O,mul(mul(sub(O,a),sub(O,r)),denom));
  assert(eq(d,expectedD),"rank-one endpoint");
  let c=sub(b,d),ns=[a,t,r],s=m.map(z=>sub(z,c));
  // Integrate the three quadratic Lagrange cardinal polynomials.
  let weights=ns.map((x,i)=>{let [y,z]=ns.filter((_,k)=>k!==i);
    return div(add(sub(s[2],mul(add(y,z),s[1])),mul(mul(y,z),s[0])),
               mul(sub(x,y),sub(x,z)));
  });
  assert(weights.every(w=>w[0]>0n),"positive weights");
  for(let j=0;j<=4;j++)assert(eq(add(c,sum(ns.map((x,i)=>mul(weights[i],power(x,j))))),m[j]),"moment reproduction "+j);
  let T=div(sub(m[1],c),sub(O,c)),truth=div(sub(m[1],b),sub(O,b));
  return {a:show(a),nodes:ns.map(show),mobileWeights:weights.map(show),c:show(c),delta:show(d),T:show(T),truth:show(truth),excess:show(sub(T,truth))};
}
let cases=[fixture(Z,F(7,20),F(1,78)),fixture(F(1,8),F(3,8),F(1,105))];
assert(eq(m[1],F(7,12))&&cases[0].T==="41/106"&&cases[0].excess==="5/424","T exact");
function grid(N) {
  let D=div(r,F(2*N)),C=div(power(r,2),power(sub(O,r),4)),best=null;
  for(let i=0;i<=N;i++)for(let j=i;j<=N;j++){
    let u=mul(r,F(i,N)),v=mul(r,F(j,N));
    let L=x=>div(mul(sub(x,u),sub(x,v)),mul(sub(O,u),sub(O,v)));
    let f=mul(b,sum(phys.map(x=>power(L(x),2))));
    if(!best||le(f,best))best=f;
  }
  assert(le(b,best)&&le(sub(best,b),mul(C,power(D,2))),"grid sandwich");
  return {N,nearestRadius:show(D),Lgrid:show(best),gap:show(sub(best,b)),gapBound:show(mul(C,power(D,2)))};
}
console.log(JSON.stringify({moments:m.map(show),exactEndpointCases:cases,grid:[4,7,9,16,25].map(grid)},null,2));