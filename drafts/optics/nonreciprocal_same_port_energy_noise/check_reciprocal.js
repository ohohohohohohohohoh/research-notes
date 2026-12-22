// Run: node check_reciprocal.js (no packages). All intensities in arbitrary units.
"use strict";
const assert=(x,s)=>{if(!x)throw new Error(s);};
function chain(n,a,b,g,type) {
  const p=n>>1,A=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?a:0));
  const h=type==="capOnly"?Math.sqrt(Math.max(0,2-Math.exp(2*g))):Math.exp(-g),c=Math.sqrt(2-h*h);
  for(let j=0;j<n-1;j++){
    const s=((type==="control" || type==="capOnly") && j===p-1)?c:((type==="control" || type==="capOnly") && j===p)?h:1;
    A[j][j+1]=type==="directional"?b*Math.exp(-g):b*s;
    A[j+1][j]=type==="directional"?b*Math.exp(g):b*s;
  }
  return A;
}
// Complex resolvent row and column via two independent real-block solves.
function response(A,w,transpose) {
  const n=A.length,N=2*n,p=n>>1,cs=Math.cos(w),sn=Math.sin(w);
  const M=Array.from({length:N},(_,i)=>Array.from({length:N+1},(_,j)=>{
    if(j===N)return +(i===p);
    const a=i%n,b=j%n,v=transpose?A[b][a]:A[a][b];
    if((i<n)===(j<n))return cs*(a===b)-v;
    return (i<n?-sn:sn)*(a===b);
  }));
  for(let k=0;k<N;k++){
    let s=k;for(let i=k+1;i<N;i++)if(Math.abs(M[i][k])>Math.abs(M[s][k]))s=i;
    assert(Math.abs(M[s][k])>1e-13,"singular");
    [M[k],M[s]]=[M[s],M[k]];const d=M[k][k];
    for(let j=k;j<=N;j++)M[k][j]/=d;
    for(let i=0;i<N;i++)if(i!==k){const f=M[i][k];for(let j=k;j<=N;j++)M[i][j]-=f*M[k][j];}
  }
  return M.slice(0,n).map((r,i)=>[r[N],M[n+i][N]]);
}
const sq=v=>v[0]**2+v[1]**2,sum=s=>s.reduce((a,b)=>a+b,0),
  rel=(a,b)=>Math.abs(a-b)/(1+Math.abs(a)+Math.abs(b));
function metrics(A,w,k,extra) {
  const p=A.length>>1,row=response(A,w,true),col=response(A,w,false);
  const E=sum(col.map(sq)),N=sum(row.map(sq))+extra*sq(row[p+k]);
  return {E,N,stat:sq(col[p])/(E*N),h:col[p],wk:sq(row[p+k])};
}
const [n,a,b,g]=[9,.30,.27,.20], As=["uniform","directional","control"].map(t=>chain(n,a,b,g,t));
const [R,G,C]=As,p=n>>1,h=Math.exp(-g);
let err=0,minGap=Infinity,tests=0;
for(const gg of [.03,.2,.45]) {
  const [R,G,C]=["uniform","directional","control"].map(t=>chain(n,a,b,gg,t));
  const s=Math.exp(-2*gg);
  for(let i=0;i<=64;i++) {
    const w=Math.PI*i/64,r=metrics(R,w,1,15),d=metrics(G,w,1,15),c=metrics(C,w,1,15);
    for(const j of [0,1])err=Math.max(err,rel(r.h[j],d.h[j]),rel(r.h[j],c.h[j]));
    err=Math.max(err,rel(c.E,r.E),rel(d.N,d.E+15*r.wk*s),rel(c.N,r.E+15*r.wk*s));
    minGap=Math.min(minGap,c.stat/d.stat-1);
    assert(d.E>=c.E-1e-12 && d.N>=c.N-1e-12&&c.stat>=d.stat-1e-12,"one-hop comparison");tests++;
  }
}
assert(err<1e-12,"resolvent formula mismatch");
console.log("grid_cases, maximum_scaled_error, minimum_control_gain =",tests,err,minGap);
for (const [k,extra] of [[1,15],[2,15],[2,31],[2,63],[2,9999]]) {
  const [r,d,c]=As.map(A=>metrics(A,0,k,extra));
  console.log("offset, variance, dir/uniform, control/uniform, dir/control, energy(dir/control) =",
    k,extra+1,d.stat/r.stat,c.stat/r.stat,d.stat/c.stat,d.E/c.E);
}
// Crossover at depth 2 against this constrained two-coupler control family.
const [r,d]=[R,G].map(A=>metrics(A,0,2,0)); const e=d.E/r.E;
const delta=(e*e-1)*r.E/(r.wk*(h*h-e*Math.exp(-4*g)));
console.log("depth_2_threshold_site_variance =",1+delta);
assert(delta>0 && delta<9999,"missing deep-hotspot crossover");
console.log("cold_link, hot_link, directional_min, directional_max =", C[p][p-1],C[p][p+1],b*h,b/h);

function gcd(x,y){if(x<0n)x=-x;if(y<0n)y=-y;return y?gcd(y,x%y):x;}
function F(x,y=1n){x=BigInt(x);y=BigInt(y);if(y===0n)throw Error("zero");if(y<0n){y=-y;x=-x;}const g=gcd(x,y);return [x/g,y/g];}
const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]), sub=(x,y)=>add(x,F(-y[0],y[1])),
  mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]), div=(x,y)=>F(x[0]*y[1],x[1]*y[0]),
  fmt=x=>x.map(String).join("/"), dec=x=>Number(x[0])/Number(x[1]);
function exact5(r,extra,capOnly) {
  const one=F(1),t=mul(r,r),v=div(one,t),t2=mul(t,t),v2=mul(v,v),h2=capOnly?sub(F(2),t):v;
  const E=F(21,16),wk=F(1,64),B=add(one,add(mul(F(9,64),add(t,v)),mul(wk,add(t2,v2))));
  const e=div(B,E),k=mul(F(extra),wk);
  const ratio=div(add(E,mul(k,h2)),mul(e,add(B,mul(k,v2))));
  const threshold=add(one,div(mul(sub(mul(e,e),one),E),mul(wk,sub(h2,mul(e,v2)))));
  const g=Math.log(dec(r)),[,dd,cc]=["uniform","directional",capOnly?"capOnly":"control"].map(u=>metrics(chain(5,.25,.25,g,u),0,2,extra));
  assert(rel(dd.stat/cc.stat,dec(ratio))<1e-14,"five-site exact-vs-direct");
  assert(ratio[0]>ratio[1],"positive gain");
  console.log("five-site: r, lower bound on link?, q, exact SNR dir / best reciprocal, decimal, threshold =",
      fmt(r),!capOnly,extra+1,fmt(ratio),dec(ratio),fmt(threshold),dec(threshold));
}
exact5(F(5,4),63,false);
exact5(F(11,10),63,true);
