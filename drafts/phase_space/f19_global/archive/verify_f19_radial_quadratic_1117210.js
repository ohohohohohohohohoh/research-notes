'use strict';
// Pure BigInt acceptance; binary floats select candidates only.
const Q=10n**12n,S=1000n,A2n=19245n,A2d=10000n,Bmaxn=755n,Bmaxd=10000n;
const assert=(x,s)=>{if(!x)throw Error(s)};
const ceil=(n,d)=>(n+d-1n)/d, lo=(n,d)=>Q*BigInt(n)/BigInt(d),hi=(n,d)=>ceil(Q*BigInt(n),BigInt(d));
const mulL=(a,b)=>a*b/Q,mulU=(a,b)=>ceil(a*b,Q);
function isqrt(n){if(n<2n)return n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let b=(a+n/a)>>1n;if(b>=a)return a;a=b;}}
const sqrtL=(n,d)=>isqrt(BigInt(n)*Q*Q/BigInt(d));const sqrtU=(n,d)=>sqrtL(n,d)+1n;
// 2 atanh(1/3) log(2), with exact positive term/tail enclosures.
let llo=0n,lhi=0n;let power=3n;
for(let k=0;k<20;k++,power*=9n){llo+=lo(2,BigInt(2*k+1)*power);lhi+=hi(2,BigInt(2*k+1)*power);}
lhi+=hi(18n,8n*41n*power); // tail bounded by next term times 9/8
assert(llo>lo(6931471805n,10000000000n)&&lhi<hi(6931471806n,10000000000n),'log2 enclosure');
const L=[[hi(1,4),hi(1,6),hi(33,320)],[6n*lhi-4n*Q,hi(3,32),hi(1,20)],[hi(67,4)-24n*llo,hi(1,16),hi(29,960)]];
const C1=[lo(1,2),12n*llo-8n*Q],D1=[hi(1,2),12n*lhi-8n*Q];
const C2=[sqrtL(25,192),sqrtL(3,1)/8n],D2=[sqrtU(25,192),ceil(sqrtU(3,1),8n)];
// Existing q(t)=min(t/3,1) circular witness from prior 1.117420 theorem, checked again.
let fac=1n;for(let i=1n;i<=20n;i++)fac*=i;
let p=1n,f=1n,alt=0n,s19,s20;
for(let k=0;k<=20;k++){if(k){p*=-3n;f*=BigInt(k);}alt+=p*(fac/f);if(k===19)s19=alt;if(k===20)s20=alt;}
assert(s19*1000000n>49786n*fac&&s20*1000000n<49788n*fac,'exp(-3) enclosure');
const aaLo=lo(1000000n+14n*49786n,3000000n),aaHi=hi(1000000n+14n*49788n,3000000n),bbLo=lo(2000000n-9n*49788n,1000000n);
assert(2n*aaLo**2n>=lo(7999,10000)**2n,'radial c2');assert(2n*bbLo**2n>=3n*lo(12670,10000)**2n,'radial c4');assert(aaHi<=3n*lo(189,1000),'radial vacuum penalty');
const F=v=>Number(v)/1e12;
let tested=0,radial=0,hardy=0,split=0,vertices=0,Brecord=0n,Krecord=0n,maxN=0;
function getV(i,j,N){let n=BigInt(N),y=BigInt(i),v=BigInt(j),w=n-y-v;return{y,base:hi(16n*y+4n*v+w,64n*n),ls:L.map(row=>ceil(y*row[0]+v*row[1]+w*row[2],n)),root:sqrtL(y*v,n*n)};}
const betas=Array.from({length:101},(_,j)=>{let bb=BigInt(j);return {j,al:Math.sqrt((1-j/100)**2*(1+j/100)),lo:sqrtL((100n-bb)**2n*(100n+bb),1000000n),up:sqrtU((100n-bb)**2n*(100n+bb),1000000n)}});
function verify(c,d,g,vs,i,N){ const cc=BigInt(c),dd=BigInt(d),bb=BigInt(g.j);if(cc<0n||dd<0n||cc+dd>S)return false;const n=BigInt(N),s2=S*S;
 const g1lo=(cc*C1[0]+dd*C1[1])/S,g1up=ceil(cc*D1[0]+dd*D1[1],S),g2lo=(cc*C2[0]+dd*C2[1])/S,g2up=ceil(cc*D2[0]+dd*D2[1],S);
 const Z1L=mulL(g.lo,g1lo),Z1U=mulU(g.up,g1up),Z2L=bb*g2lo/100n,Z2U=ceil(bb*g2up,100n);
 const K2u=ceil((6n*mulU(Z1U,Z1U)+15n*mulU(Z2U,Z2U))*(n-BigInt(i)),n);if(K2u>lo(49,100))return false;
 const Bs=vs.map(v=>v.base+ceil(cc*cc*v.ls[0]+2n*cc*dd*v.ls[1]+dd*dd*v.ls[2],s2)-Z1L*v.y/n-mulL(Z2L,v.root));
 if(Bs.some(B=>B>lo(Bmaxn,Bmaxd)))return false; if(K2u>Krecord)Krecord=K2u;for(let B of Bs)if(B>Brecord)Brecord=B;vertices+=Bs.length;return true;
}
function cell(i,j,N){tested++;maxN=Math.max(maxN,N);const low=mulL(lo(7999,10000),sqrtL(i,N))+mulL(lo(12670,10000),sqrtL(j,N));
 if(low*low*A2d>=A2n*Q*Q){radial++;return;}
 let vs=[getV(i,j,N),getV(i+1,j,N),getV(i,j+1,N)];if(i+j+2<=N)vs.push(getV(i+1,j+1,N));
 let yp=vs.map(v=>Number(v.y)/N),rp=vs.map(v=>F(v.root)),bp=vs.map(v=>F(v.base)),lp=vs.map(v=>v.ls.map(F)),ym=yp.reduce((a,b)=>a+b)/yp.length,rm=rp.reduce((a,b)=>a+b)/rp.length,ls=lp[0].map((_,k)=>lp.reduce((a,b)=>a+b[k],0)/lp.length);
 let choices=[];for(let d of [0,300])for(let g of betas){const beta=g.j/100,alpha=g.al,D=d/1000, G1=alpha*.5*ym+beta*.3608439182435*rm;let c=Math.round(1000*Math.min(1-D,Math.max(0,(G1-2*D*ls[1])/(2*ls[0]))));
 // Small nearby alternatives help cells at the rounding boundary.
 for(let dc of [0,-1,1]){let C=(c+dc)/1000;if(C<0||C+D>1)continue;const Z1=alpha*(C*.5+D*.3177661667193),Z2=beta*(C*.3608439182435+D*.2165063509461), K2=(1-i/N)*(6*Z1*Z1+15*Z2*Z2);if(K2>.49000001)continue;
 let B=Math.max(...lp.map((r,k)=>bp[k]+C*C*r[0]+2*C*D*r[1]+D*D*r[2]-Z1*yp[k]-Z2*rp[k]));if(B<.07550001)choices.push([B,c+dc,d,g]);}}
 choices.sort((a,b)=>a[0]-b[0]);for(let [_,c,d,g] of choices){if(verify(c,d,g,vs,i,N)){hardy++;return;}}
 assert(N<6400,`uncertified cell ${i},${j},${N}`);split++;for(let a=0;a<2;a++)for(let b=0;b<2;b++){let I=2*i+a,J=2*j+b;if(I+J<2*N)cell(I,J,2*N);}
}
for(let i=0;i<100;i++)for(let j=0;j<100-i;j++)cell(i,j,100);
// Original bridges with amended A2/Bmax. A lies in (1.387,1.388).
const AL=lo(1387,1000),AU=hi(1388,1000);assert(AL*AL*A2d<A2n*Q*Q&&AU*AU*A2d>A2n*Q*Q,'A interval');
assert(AL-Q>ceil(AU,9n)+hi(189,1000),'radial bridge');
const br=2n*mulL(AL,AL-Q)-hi(7,10)-ceil(hi(5,4)-lo(Bmaxn,Bmaxd)+mulU(AU-Q,AU-Q),5n);assert(br>0n,'Hardy bridge');
const endpoint=ceil(4n*AU+Q,5n);assert(25n*endpoint*endpoint<43n*Q*Q,'x=1/5 bridge');
const k=lo(93110941705n,100000000000n),b2=hi(2n*A2d,A2n),d2up=2n*Q+b2-2n*sqrtL(4n*A2d,A2n);assert(d2up<k,'positive heat gap');const upper=ceil(b2*k,k-d2up),claimed=lo(1117210,1000000);assert(upper*Q<claimed**2n,'final bound');
console.log(`PASS cells=${tested}; leaves radial=${radial}, Hardy=${hardy}; subdivided=${split}, max denominator=${maxN}; exact vertices=${vertices}`);console.log(`Max B upper=${Brecord}/${Q}; max K^2 upper=${Krecord}/${Q}; bridge=${br}/${Q}; S squared upper=${upper}/${Q}; universal S < 1.117210`);
