'use strict';
// Upper integral certificate on infinite-dimensional sector c0=0.
// Nonnegative BigInt operations, always rounded upwards at fixed scale 2^100.
const S=1n<<100n,H=128n,N=32n*H,Q=100n;const up=(x,y)=>(x+y-1n)/y,pos=(x,y)=>up(x*S,y),mul=(x,y)=>up(x*y,S);
function isqrt(n){if(n<2n)return n;let v=1n<<BigInt((n.toString(2).length+1)>>1);while(1){let w=(v+n/v)>>1n;if(w>=v)return v;v=w}}
function rt(x){let r=isqrt(x*S);return r+(r*r<x*S?1n:0n)}
// exp(−1/H) is bounded by its even Taylor polynomial at order four.
const ER=pos(24n*H**4n-24n*H**3n+12n*H**2n-4n*H+1n,24n*H**4n);
let den=S,cells=[];for(let j=0n;j<N;j++){let m=0n,pm=S,l=2n*j,u=2n*(j+1n);for(let k=1n;k<=128n;k++){
// pm upper-bounds (upper t)^(k−1)/(k−1)!.
if(k>=2n){let p=l-k*H,r=u-k*H,rr=p*p>r*r?p*p:r*r;let term=up(pm*rr,k*H*H);if(term>m)m=term}
pm=up(pm*(j+1n),k*H)}
// All k>=128 are decreasing, because upper t<=32, k−2t>=64.
let wx=l-H,wy=u-H,v=pos(wx*wx>wy*wy?wx*wx:wy*wy,H*H);cells.push([den,v,m]);den=mul(den,ER)}
const invsqrt2=rt(pos(1n,2n));let worst=0n,which=-1,raw=[];
for(let k=0n;k<Q;k++){
  let q=pos(k+1n,Q),a=pos(Q-k,2n*Q),a2=mul(a,a),aq=mul(a,q),sum=0n;
  for(let [exp,v,m] of cells)sum+=mul(exp,rt(mul(a2,v)+mul(aq,m)));
  let B=mul(q,invsqrt2)+up(sum,H)+pos(1n,100000n); // all tails beyond t=32
  if(B>worst){worst=B;which=Number(k)}raw.push(B.toString());
}
if(worst*1000n>=989n*S)throw Error('0.989 upper not certified');
console.log(JSON.stringify({denominator:S.toString(),maxUpper:worst.toString(),worstQ:[which,which+1],qDenominator:100,tCells:Number(N),fockIndexMaxNeeded:128,all100BinsPassed:true,negativeControlThreshold098Rejected:worst*100n>=98n*S}));