// Exact checks; Node.js, zero dependencies. No input data and no simulation.
"use strict";
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
function r(a,b=1) { a=BigInt(a); b=BigInt(b); if(!b)throw Error("zero denominator"); const g=gcd(a,b)*(b<0n?-1n:1n); return [a/g,b/g]; }
const add=([a,b],[c,d])=>r(a*d+b*c,b*d), sub=([a,b],[c,d])=>r(a*d-b*c,b*d), mul=([a,b],[c,d])=>r(a*c,b*d), div=([a,b],[c,d])=>r(a*d,b*c), str=([a,b])=>a+"/"+b;
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1], le=(a,b)=>sub(a,b)[0]<=0n, ok=x=>{if(!x)throw Error("failed check")}, one=r(1), om=x=>sub(one,x);
function row(p,e,f){const a=mul(om(p),e),b=mul(p,f);return [a,b,sub(om(a),b)];}
function rec([a,b],[c,d]){return div(mul(b,sub(a,c)),sub(mul(a,d),mul(c,b)));}
let counts={grid:0,twopoint:0}, fixture,interior;
for(let i=2;i<=5;i++) for(let j=i+1;j<=6;j++) for(let u=8;u<=12;u++) for(let v=8;v<=12;v++){
  const p=r(i,16),q=r(j,16), e=r(u,16),f=r(v,16),X=row(p,e,f), Y=row(q,e,f);
  ok(eq(rec(X,Y),p));ok(eq(rec(Y,X),q));counts.grid++;
}
for(let i=1;i<=16;i++)for(let j=1;j<=16;j++){
 const x=r(1,4),d=r(i,512),s=r(j,256),p2=add(x,d),e=r(5,8),up=add(x,s),vp=div(mul(p2,up),x);
 const E=div(mul(e,om(x)),om(up)), F=div(mul(e,x),up), E2=div(mul(e,om(p2)),om(vp));
 const A=row(x,e,e), B=row(p2,e,e), C=row(up,E,F), D=row(vp,E,F), D2=row(vp,E2,F);
 A.forEach((v,k)=>ok(eq(v,C[k])));ok(eq(B[1],D[1])); B.forEach((v,k)=>ok(eq(v,D2[k])));
 const h=sub(B[0],D[0]), drift=sub(E2,E);
 ok(eq(h,div(mul(mul(e,s),d),mul(x,om(up))))); ok(le(drift,mul(r(6),mul(s,d))));
 const chi=mul(mul(h,h),add(div(one,D[0]),div(one,D[2])));
 ok(le(chi,mul(r(100),mul(mul(s,s),mul(d,d))))); 
 [E,F,E2].forEach(z=>ok(le(r(1,2),z)&&le(z,r(3,4))));
 ok(le(r(1,8),up)&&le(vp,r(3,8))&&le(d,sub(vp,up)));
 counts.twopoint++;
 if((i===16&&j===16)||(i===8&&j===8)){ const record={p:[x,p2,up,vp].map(str),A:A.map(str),B:B.map(str),C:C.map(str),D:D.map(str),E:str(E),F:str(F),E2:str(E2),h:str(h),drift:str(drift),chi2:str(chi),q_gap:str(mul(r(2),s))}; if(i===16)fixture=record;else interior=record;}
}
console.log(JSON.stringify({counts,fixture,interior},null,2));