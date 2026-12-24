"use strict";
// Audit-friendly outward fixed-point interval Taylor integration of Townes radial IVP.
// Printed decimals are diagnostic; PASS tests compare integer endpoints.
const SCALE=1n<<160n, z=[0n,0n], one=[SCALE,SCALE];
const lo=(a,b)=>a<b?a:b, hi=(a,b)=>a>b?a:b;
function fl(a,b){if(b<=0n)throw Error('denominator');return a>=0n?a/b:-((-a+b-1n)/b);}
const ce=(a,b)=>-fl(-a,b);
function rat(p,q=1){p=BigInt(p);q=BigInt(q);return [fl(p*SCALE,q),ce(p*SCALE,q)]}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
function mul(a,b){let v=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return [fl(v.reduce(lo),SCALE),ce(v.reduce(hi),SCALE)]}
const num=(a,n)=>[BigInt(n)*a[0],BigInt(n)*a[1]];
const div=(a,n)=>[fl(a[0],BigInt(n)),ce(a[1],BigInt(n))];
function divI(a,b){if(b[0]<=0n)throw Error('denom I');return mul(a,[fl(SCALE*SCALE,b[1]),ce(SCALE*SCALE,b[0])])}
const sum=(xs)=>xs.reduce(add,z);const conv=(a,b,n)=>sum(Array.from({length:n+1},(_,j)=>mul(a[j],b[n-j])));
const pad=(a,p)=>[a[0]-p,a[1]+p], mid=(a)=> a.map(t=>Number(t)/Number(SCALE));
const R0=rat(1,4), h=rat(1,128), t0=rat(1,64), D=16, N=72;
function ini(a){let q=[a],sq=[],qout=z,vout=z,mout=z;for(let n=0;n<=N;n++){sq.push(conv(q,q,n));qout=add(qout,q[n]);vout=add(vout,num(q[n],2*n));mout=add(mout,div(sq[n],32*(n+1)));q.push(div(sub(q[n],conv(q,sq,n)),64*(n+1)**2));}
 // |unscaled q_n|<=3*10^n by recurrence; 10/64<1/6, all three tails <2^-145.
 let e=SCALE>>145n; // also q>=a-3*(1/6)/(1-1/6)>1 throughout the initial disk
 return [pad(qout,e),pad(vout,e),pad(mout,e)]}
function coeff(q0,v0,r,nmax){let q=[q0],v=[v0],m=[z],sq=[],f=[];for(let n=0;n<nmax;n++){sq.push(conv(q,q,n));f.push(sub(q[n],conv(q,sq,n)));q.push(div(divI(mul(h,sub(v[n],num(q[n],n))),r),n+1));v.push(div(mul(h,add(mul(r,f[n]),mul(h,n?f[n-1]:z))),n+1));m.push(div(mul(h,add(mul(r,sq[n]),mul(h,n?sq[n-1]:z))),n+1));}return [q,v,m]}
const absup=a=>hi(-a[0],a[1]), fit=(a,b)=>a[0]>=b[0]&&a[1]<=b[1];
function step(s,r0){let [q,v,m]=s;let r=[r0[0],r0[1]+h[1]],Q=pad(q,SCALE/8n),V=pad(v,SCALE/4n);
 // strict bootstrap inclusion on the entire step by a first-exit time argument
 if(absup(mul(h,divI(V,r)))>=SCALE/8n||absup(mul(mul(h,r),sub(Q,mul(Q,mul(Q,Q)))))>=SCALE/4n) throw Error('slab '+mid(r));
 let c=coeff(q,v,r0,D-1), tail=coeff(Q,V,r,D);for(let j=0;j<3;j++)c[j].push(tail[j][D]);
 let pos=c[0][0][0]+c[0].slice(1).reduce((a,b)=>a+lo(0n,b[0]),0n)>0n;
 return [[sum(c[0]),sum(c[1]),add(m,sum(c[2]))],pos]}
function solve(a,end){let s=ini(a),pos=true, checkpoints={};for(let k=32;k<end*128;k++){let o=step(s,rat(k,128));s=o[0];pos=pos&&o[1];if((k+1)%128===0)checkpoints[(k+1)/128]=s.map(mid);}
 let [q,v,m]=s, vv=div(v,end), energy=add(div(sub(mul(vv,vv),mul(q,q)),2),div(mul(mul(q,q),mul(q,q)),4));return {s,pos,energy,checkpoints};}
function main(){
 const den=10000000000n, low=22062008646n, high=22062008647n;
 const a=rat(low,den),b=rat(high,den);
 const left=solve(a,15),right=solve(b,15),middle=solve([a[0],b[1]],6);
 const mass=mul(middle.s[2],rat(6283185307179586n,1000000000000000n)); // 2*pi > decimal by Machin arctan
 const cfg={leftQ:mid(left.s[0]), leftEnergy:mid(left.energy), positive:left.pos, rightQ:mid(right.s[0]),massPartialLower:mid(mass)[0],massRadial:mid(middle.s[2]), massRadialLowerRaw:middle.s[2][0].toString(), precisionBits:160};
 if(!(left.pos&&left.energy[1]<0n&&right.s[0][1]<0n&&mass[0]>rat(1169,100)[1]))throw Error('test failed '+JSON.stringify(cfg));
 return cfg}
if(typeof module!='undefined'&&module.exports){console.log(JSON.stringify(main()))} else {main()}