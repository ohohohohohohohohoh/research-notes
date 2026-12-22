// Run: node check_transfer_tolerance.js (no packages). All intensities in arbitrary units.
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

function gcd(x,y){if(x<0n)x=-x;if(y<0n)y=-y;return y?gcd(y,x%y):x;}
function F(x,y=1n){x=BigInt(x);y=BigInt(y);if(y===0n)throw Error("zero");if(y<0n){y=-y;x=-x;}const g=gcd(x,y);return [x/g,y/g];}
const add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]), sub=(x,y)=>add(x,F(-y[0],y[1])),
  mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]), div=(x,y)=>F(x[0]*y[1],x[1]*y[0]),
  fmt=x=>x.map(String).join("/"), dec=x=>Number(x[0])/Number(x[1]);

const F1=F(1), num=F, S=(a,b)=>add(a,b);
function ratioCost(x,y,t,w) {
  const D2=sub(F(9),x),D3=sub(F(9),w);
  const l=div(y,D2),rr=div(t,D3);
  const f=sub(F(3),mul(F(3),add(l,rr)));
  const H2=div(F(16),mul(f,f));
  const D=add(F1,add(div(mul(l,add(F(9),x)),D2),div(mul(rr,add(F(9),w)),D3)));
  const Z=div(mul(rr,w),D3);
  return mul(H2,mul(D,add(D,mul(F(63),Z))));
}
const y=F(121,100),t=F(79,100),Cd=div(ratioCost(F1,y,t,F1),F(11146661812000000n,10684711987927729n));
function trial(d){
  const l=div(mul(t,d),y),x=add(F1,l),w=sub(F1,d);
  const rec_dir=div(Cd,ratioCost(x,y,t,w));
  const T=div(mul(F(2),mul(l,d)),mul(F(8),mul(sub(F(8),l),add(F(8),d))));
  const maxerr=div(T,sub(F(3,4),T)), I=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=> i===j?.25:0));
  [x,y,t,w].forEach((q,i)=>I[i][i+1]=I[i+1][i]=.25*Math.sqrt(dec(q)));
  const A=chain(5,.25,.25,Math.log(1.1),"uniform"),G=chain(5,.25,.25,Math.log(1.1),"directional");
  const direct=metrics(I,0,2,63).stat/metrics(G,0,2,63).stat;
  assert(rel(dec(rec_dir),direct)<1e-14,"DC SNR cross-check");
  let observed=0;
  for(let i=0;i<=512;i++){
    const om=Math.PI*i/512,hr=response(I,om,false)[2],hu=response(A,om,false)[2];
    const dev=Math.hypot(hr[0]-hu[0],hr[1]-hu[1])/Math.hypot(...hu);
    assert(dev<=dec(maxerr)+2e-15,"frequency bound");observed=Math.max(observed,dev);
  }
  assert(Math.abs(observed-dec(maxerr))<2e-15&&rec_dir[0]>rec_dir[1],"attainment or improvement");
  console.log("d =",fmt(d),"max |H/H0-1| =",fmt(maxerr),"ppm =",1e6*dec(maxerr),"reciprocal/directional SNR =",fmt(rec_dir),dec(rec_dir));
}
trial(F(1,10));trial(F(1,5));
