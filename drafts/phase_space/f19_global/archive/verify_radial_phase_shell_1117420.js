'use strict';
// Full simplex + radius-stratified Fourier-symbol certificate. Node.js; no packages.
// Floating point is used only to propose a witness, never to accept a cell.
const Q=1000000000000n,N=100,J=20,T=1923n,den=1000n;
const assert=(x,s)=>{if(!x)throw Error(s)};
const floor=(n,d)=>n/d;
const ceil=(n,d)=>(n+d-1n)/d;
const lo=(n,d)=>floor(Q*BigInt(n),BigInt(d));
const hi=(n,d)=>ceil(Q*BigInt(n),BigInt(d));
const mulLo=(a,b)=>a*b/Q, mulHi=(a,b)=>ceil(a*b,Q);
function isqrt(n){if(n<2n)return n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let b=(a+n/a)>>1n;if(b>=a)return a;a=b;}}
const sqrtLo=(n,d)=>isqrt(BigInt(n)*Q*Q/BigInt(d));
const sqrtHi=(n,d)=>sqrtLo(n,d)+1n;
const rho=BigInt(N),Z=0n;
let fact=1n;for(let i=1n;i<=20n;i++)fact*=i;
let p=1n,f=1n,alt=0n,s19,s20;
for(let k=0;k<=20;k++){if(k){p*=-3n;f*=BigInt(k);}alt+=p*(fact/f);if(k===19)s19=alt;if(k===20)s20=alt;}
assert(s19*1000000n>49786n*fact&&s20*1000000n<49788n*fact,'exp(-3) interval');
const aaLo=lo(1000000n+14n*49786n,3000000n),aaHi=hi(1000000n+14n*49788n,3000000n),
bbLo=lo(2000000n-9n*49788n,1000000n);
assert(2n*aaLo**2n>=lo(7999,10000)**2n,'radial c2 coefficient');
assert(2n*bbLo**2n>=3n*lo(12670,10000)**2n,'radial c4 coefficient');
assert(aaHi<=3n*lo(189,1000),'radial vacuum penalty');
const H0lo=sqrtLo(T,den),H0hi=sqrtHi(T,den);
const cl=sqrtLo(25,192),gam=[];
for(let j=0;j<=J;j++)for(let k=0;k<=J;k++){
 const jj=BigInt(j),kk=BigInt(k),aNum=(20n-kk)**2n*(20n+kk),aDen=8000n,
 aFloor=sqrtLo(aNum,aDen);
 const Ksquare=hi(jj*jj*(96n*aNum*400n +125n*kk*kk*aDen),400n*64n*aDen*400n);
 const Dnum=jj*jj, twoFloor=jj*aFloor/40n, fourFloor=jj*kk*cl/400n;
 gam.push({j,k,Ksquare,Dnum,twoFloor,fourFloor});
}
const vertices=[];
for(let i=0;i<=N;i++){vertices[i]=[];for(let j=0;j<=N-i;j++){const v=BigInt(j),y=BigInt(i),w=rho-y-v;
 vertices[i][j]={y,base:hi(16n*y+4n*v+w,64n*rho),loss:hi(240n*y+160n*v+99n*w,960n*rho),root:sqrtLo(y*v,rho*rho)};}}
let radial=0,hardy=0,checkedVertices=0,largestB=0n,largestK=0n;
for(let i=0;i<N;i++)for(let j=0;j<N-i;j++){
 // min over a cell of this increasing radial bound is at its lower left.
 const hd=mulLo(lo(7999,10000),sqrtLo(i,N))+mulLo(lo(12670,10000),sqrtLo(j,N));
 if(hd*hd*den>=T*Q*Q){radial++;continue;}
 const vs=[vertices[i][j],vertices[i+1][j],vertices[i][j+1]];
 if(i+j+2<=N)vs.push(vertices[i+1][j+1]);
 // Fast approximate search suggests candidates; exact certification below guards every accepted cell.
 const pv=vs.map(v=>[Number(v.base)/1e12,Number(v.loss)/1e12,Number(v.y)/N,Number(v.root)/1e12]);
 let hit=false;
 for(let g of gam){
  const Ku=ceil(g.Ksquare*BigInt(N-i),rho); if(Ku>lo(49,100))continue;
  const c=g.j/20,b=g.k/20,alpha=(1-b)*Math.sqrt(1+b);
  if(pv.some(([base,L,y,root])=>base+c*c*L-c*alpha*y/2-c*b*5/Math.sqrt(192)*root>.07700001))continue;
  const bounds=vs.map(v=>v.base+ceil(g.Dnum*v.loss,400n)-
     g.twoFloor*v.y/rho-mulLo(g.fourFloor,v.root));
  if(bounds.every(B=>B<=lo(77,1000))){
    for(let B of bounds)if(B>largestB)largestB=B;
    if(Ku>largestK)largestK=Ku;checkedVertices+=vs.length;hit=true;break;
  }
 }
 assert(hit,'uncovered cell '+i+','+j);hardy++;
}
assert(radial+hardy===N*(N+1)/2&&radial>0,'mesh');
assert(1386n**2n*den<T*1000n**2n&&1387n**2n*den>T*1000n**2n,'chord intercept');
const AL=lo(1386,1000),AU=hi(1387,1000);
// sqrt(1-x?) >= 1-x/9 on [0,1/5] (equivalently x<=9/41).
assert(5n*9n>=41n,'radical chord');
assert(AL-Q>ceil(AU,9n)+hi(189,1000),'direct shell bridge');
const br=2n*mulLo(AL,AL-Q)-hi(7,10)-ceil(hi(5,4)-lo(77,1000)+mulHi(AU-Q,AU-Q),5n);
assert(br>0n,'Hardy bridge at low vacuum');
const endpoint=ceil(4n*AU+Q,5n); assert(25n*endpoint*endpoint <43n*Q*Q,'bridge at x=1/5');
const k=lo(93110941705n,100000000000n),b2=hi(2000,1923),d2up=2n*Q+b2-2n*sqrtLo(4000,1923);
assert(d2up<k,'positive heat gap');
const upper=ceil(b2*k,k-d2up),claimed=lo(1117420,1000000);
assert(upper*Q<claimed**2n,'final constant');
console.log('PASS: mesh='+N+', Hardy='+hardy+', radial='+radial+', rational vertices='+checkedVertices);
console.log('Largest accepted B upper='+largestB+' / '+Q+'; K? upper='+largestK+' / '+Q);
console.log('Small-x bracket lower='+br+' / '+Q+'; S? upper='+upper+' / '+Q);
console.log('Uniform upper S < 1.117420; not a proof of S=1.');

