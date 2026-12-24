"use strict";
// Deterministic exact arithmetic. Node.js 18+, no dependencies.
const N=1n<<100n;
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b){let t=a%b;a=b;b=t;}return a};
const q=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d<0n){d=-d;n=-n}if(!d)throw Error("zero");let g=gcd(n,d);return [n/g,d/g]};
const add=(a,b)=>q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]);
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const sub=(a,b)=>add(a,[-b[0],b[1]]);
const div=(a,b)=>mul(a,[b[1],b[0]]);
const far=(a)=>a[0]*N/a[1]; // only for nonnegative bounds
const le=(a,b)=>a[0]*b[1]<=b[0]*a[1];
const qua=(a)=>mul(a,a), at=(x,k)=>{let r=q(1);for(let i=0;i<k;i++)r=mul(r,x);return r;};
const root=n=>{if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1),y;while((y=(x+n/x)>>1n)<x)x=y;return x;};
const a=q(13,20),l=q(21,100),u=q(11,5),one=q(1),half=q(1,2);
const b=add(half,add(div(mul(q(2),a),add(one,l)),div(qua(a),mul(q(2),l))));
const e=add(q(1,4),add(div(mul(q(2),mul(a,l)),qua(add(one,l))),div(qua(a),q(4))));
const hs=[],bk=[],weights=[],vs=[];
let d=q(0);
for(let k=0;k<5;k++){hs[k]=add(q(4),mul(q(k),sub(l,one)));bk[k]=mul(q([1,4,6,4,1][k]),at(a,k));d=add(d,div(bk[k],hs[k]));}
const L2=div(mul(q(2),mul(qua(u),d)),qua(b));
const D=div(mul(q(2),mul(b,e)),d);
for(let k=0;k<5;k++){weights[k]=div(bk[k],mul(hs[k],d));let v=div(L2,hs[k]);if(!le(one,v))throw Error("not a thermal Husimi density");vs[k]=sub(v,half);}
if(!le(D,q(93441,100000)))throw Error("terminal D");
const floorExpNegative=z=>{const m=1n<<30n;const X=(z[0]*N+z[1]*m-1n)/(z[1]*m);let v=N-X;if(v<0n)return 0n;for(let k=0;k<30;k++)v=v*v/N;return v;};
let total=0n;
for(let i=0;i<2000;i++){let x=q(2*i+1,32), t=0n;for(let k=0;k<5;k++){const w=far(div(weights[k],vs[k]));t+=w*floorExpNegative(div(x,vs[k]))/N;}total+=root(t*N);}
const j2=q(total*total,2n*16n*16n*N*N);const gain=sub(qua(u),j2);
if(!le(gain,q(94,100)))throw Error("gain failed");
const str=a=>a[0]+"/"+a[1];
console.log(JSON.stringify({D_exact:str(D),U:"11/5",L2_exact:str(L2),final_component_min_variance:str(div(L2,q(4))),J0_squared_lower_million:Number(j2[0]*1000000n/j2[1]),gain_upper_million:Number((gain[0]*1000000n+gain[1]-1n)/gain[1]),status:"PASS"},null,2));
