"use strict";
// Deterministic exact integer sum over all 24 x 24 proper signed permutations.
const ok=(c,s)=>{if(!c)throw Error(s)}, D=(a,b,c)=>[a,0,0,0,b,0,0,0,c].map(BigInt);
const tr=a=>a[0]+a[4]+a[8], Z=()=>Array(9).fill(0n), T=a=>a.map((_,i)=>a[(i%3)*3+Math.floor(i/3)]);
const mul=(a,b)=>a.map((_,k)=>[0,1,2].reduce((s,j)=>s+a[3*Math.floor(k/3)+j]*b[3*j+k%3],0n));
const det=m=>m[0]*(m[4]*m[8]-m[5]*m[7])-m[1]*(m[3]*m[8]-m[5]*m[6])+m[2]*(m[3]*m[7]-m[4]*m[6]);
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]], G=[];
for(const p of perms)for(let mask=0;mask<8;mask++){let a=Z();for(let j=0;j<3;j++)a[3*j+p[j]]=mask&(1<<j)?-1n:1n;if(det(a)===1n)G.push(a);}
ok(G.length===24,"proper cube group");
const oz=[12,-5,0,5,12,0,0,0,13].map(BigInt),ox=[13,0,0,0,12,-5,0,5,12].map(BigInt);
let claims=0, momentCells=0;
for(const [q,rot] of [[25,oz],[28,ox]])for(const [A,B,K] of [
 [D(1,1,1),mul(T(rot),D(100,100,100)),3700n],
 [D(1,1,1),mul(T(rot),D(q,q,100)),1900n],
 [D(q,q,100),D(q,q,100),10000n+2n*BigInt(q)**2n],
 [D(q,q,100),mul(T(rot),D(q,q,100)),190000n-1800n*BigInt(q)],
]) {
  ok(tr(mul(T(A),B))===K,"scalar invariant");
  const a0=Z(),a1=Z(),ab=Array(81).fill(0n);
  for(const U of G)for(const V of G){const mx=mul(mul(T(V),A),U),my=mul(mul(T(V),B),U);
    for(let i=0;i<9;i++){a0[i]+=mx[i];a1[i]+=my[i];for(let j=0;j<9;j++)ab[9*i+j]+=mx[i]*my[j];}}
  ok(a0.every(x=>x===0n)&&a1.every(x=>x===0n),"zero first moments");
  for(let i=0;i<9;i++)for(let j=0;j<9;j++){ok(9n*ab[9*i+j]===(i===j?576n*K:0n),"second moments");momentCells++;}
  claims++;
}
for(const q of [25n,28n]){const k0=370000n,k1=190000n,k2=190000n-1800n*q;
 ok(100n*(k1-k2)===q*(k0-k1),"one-sided three-pair exact recovery");}
ok((29n*325n-349n*26n)*650n===27n*26n*325n,"TT distinguishes");
console.log(JSON.stringify({framesPerEnd:G.length,blockSettings:576,channelsChecked:claims,exactCovarianceEntries:momentCells,
    cosTheta:"12/13",qA:"1/4",qB:"7/25",gap:"3/100",unscaledReferenceTrace:"37/13",unscaledCrossTrace:"19/13"}));