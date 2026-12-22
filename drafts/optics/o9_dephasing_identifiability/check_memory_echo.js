// Deterministic Node.js reproduction. Run: node check_memory_echo.js
'use strict';
let seed=1379; function u(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return (seed+.5)/4294967296;}
const C=(a=0,b=0)=>[a,b],add=(x,y)=>C(x[0]+y[0],x[1]+y[1]),sub=(x,y)=>C(x[0]-y[0],x[1]-y[1]),mul=(x,y)=>C(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]),sc=(a,x)=>C(a*x[0],a*x[1]),cj=x=>C(x[0],-x[1]),ab=x=>Math.hypot(...x),ph=a=>C(Math.cos(a),Math.sin(a));
const n=4, make=(f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j))), zero=()=>make(()=>C()), eye=()=>make((i,j)=>C(+(i===j))), matv=(M,v)=>M.map(row=>row.reduce((s,z,j)=>add(s,mul(z,v[j])),C())), mulPhase=(v,t)=>v.map((z,i)=>i<2?z:mul(ph(t),z));
function rndU(){let A=eye();for(let k=0;k<25;k++){let i=Math.floor(4*u()),j=(i+1+Math.floor(3*u()))%4, a=2*Math.PI*u(),t=2*Math.PI*u(), c=Math.cos(t),s=Math.sin(t);let r=A[i],v=A[j];A[i]=r.map((z,l)=>add(sc(c,z),sc(s,mul(ph(a),v[l]))));A[j]=r.map((z,l)=>sub(sc(c,v[l]),sc(s,mul(ph(-a),z))));}return A;}
const echo=make((i,j)=>C(+((i^2)===j))), plus=[C(Math.SQRT1_2),C(),C(Math.SQRT1_2),C()];
function check(q,init,U){const t=Math.acos((q-1)/2),p=(1+q)/(3-q),angles=[0,t,-t],w=[p,(1-p)/2,(1-p)/2];
 const D=zero();for(let i=0;i<3;i++){const mid=matv(U,mulPhase(init,angles[i]));for(let j=0;j<3;j++){const b=mulPhase(mid,angles[j]),weight=(i===j?w[i]:0)-w[i]*w[j];for(let k=0;k<4;k++)for(let l=0;l<4;l++)D[k][l]=add(D[k][l],sc(weight,mul(b[k],cj(b[l]))));}}
 let diagLeak=0;for(let k=0;k<4;k++)for(let l=0;l<4;l++)if((k<2)===(l<2))diagLeak=Math.max(diagLeak,ab(D[k][l]));const a=D[0][2],b=D[0][3],c=D[1][2],d=D[1][3], blockNorm=Math.sqrt([a,b,c,d].reduce((x,y)=>x+ab(y)**2,0)+2*ab(sub(mul(a,d),mul(b,c))));
 return {tv:blockNorm,diagLeak};}
let maxOffFormula=0,maxPassive=0,maxBoundExcess=0,maxEchoError=0,highestRandomFraction=0;const qs=[0,.2,.5,.8,.95,.999];
for(const q of qs){const s=(1-q*q)/2;maxEchoError=Math.max(maxEchoError,Math.abs(check(q,plus,echo).tv-s));for(let i=0;i<100;i++){const psi=rndU().map(row=>row[0]),D=check(q,psi,rndU());maxOffFormula=Math.max(maxOffFormula,D.diagLeak);maxBoundExcess=Math.max(maxBoundExcess,D.tv-s);
 highestRandomFraction=Math.max(highestRandomFraction,D.tv/s);maxPassive=Math.max(maxPassive,check(q,psi,eye()).tv);}}
function binomialRisk(n,p,h){let a=(1-p)**n,b=(1-h)**n,z=.5*Math.min(a,b);for(let k=1;k<=n;k++){a*=((n+1-k)/k)*p/(1-p);b*=((n+1-k)/k)*h/(1-h);z+=.5*Math.min(a,b);}return z;}
const q=.8,s=(1-q**2)/2, target=.01;
const risks=[0,.01,.05].map(e=>({readout_flip:e,N20:binomialRisk(20,e,e+(1-2*e)*s),N_for_1pct:[...Array(200)].map((_,i)=>i+1).find(n=>binomialRisk(n,e,e+(1-2*e)*s)<=target)}));
const result={random_trials:600,max_diagonal_leak:maxOffFormula,max_identity_TV:maxPassive,max_random_bound_excess:maxBoundExcess,max_echo_error:maxEchoError,highest_random_fraction:highestRandomFraction,readout:risks};
if(Math.max(maxOffFormula,maxPassive,maxBoundExcess,maxEchoError)>1e-12||risks[0].N_for_1pct!==20)throw Error(JSON.stringify(result)); console.log(JSON.stringify(result,null,2));