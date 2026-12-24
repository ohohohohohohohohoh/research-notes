# An exactly sign-negative annihilation witness outside the optimizer class
Date: 2026-12-23. This concerns a tempting shortcut and does not disprove F19 or Nodal≤D. The filtered-maximizer argument implies that for centered actual optimizers Qaf=∫ sign(W_f) W_af ≤0. It might be hoped that Qaf is positive for every noncoherent state, closing the problem. It is NOT.

Let f=|0>+b|10>, b=1/10000, unnormalized. Its tenfold rotational Husimi symmetry implies ν-center zero and, incidentally, exactly isotropic Fisher. Let t=r² in physical coordinates. The sign of W is that of u+v cos(10θ), with u=1+b² L10(2t) and v=2b(2t)^5/√10!. The annihilation af=√10 b|9> gives Qaf/(10 b²)=∫₀∞ e^(−t)[−L9(2t)] A(t) dt, A the uniform angular mean of sign(u+v cos θ). Certified enclosure: −0.022713 < Qaf/(10 b²) < −0.013560. Known two-level theorem already implies J/H²<1, so this is not a counterexample at an extremizer. A numerical refinement (not part of certificate) gives Qaf/(10 b²)≈−0.0181355, J/H²≈0.999995786, Nodal/D≈0.267.

Stand-alone Node.js checker below, read-only; actual validated interval [−0.022712919982347153, −0.013560948696268796]. It covers t∈[0,64] in 65536 pieces and angles in [0,π] using 4096 equal bins and monotonic cos; for completeness it bounds the tail by the sum of all absolute integrated Laguerre monomials (8.50e−15). Laguerre values use a midpoint+derivative enclosure. cos and e^-h enclosures use adjacent Taylor partial sums with bounded remainder. Basic IEEE nearest arithmetic is explicitly widened by 2^-46 relative and 1e−97 absolute, much larger than binary64 rounding errors for the finite normal values encountered. The π bracket and positive sqrt(10!) bracket are elementary. There are no calls to platform transcendental functions in the proof.

```javascript
'use strict';
var eps=1/2**46;function dn(x){return x-Math.abs(x)*eps-1e-97}function up(x){return x+Math.abs(x)*eps+1e-97}
const I=(l,h=l)=>[l,h], add=(a,b)=>I(dn(a[0]+b[0]),up(a[1]+b[1])),scale=(a,l)=>l>=0?I(dn(a[0]*l),up(a[1]*l)):I(dn(a[1]*l),up(a[0]*l)),mul=(a,b)=>{let t=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];return I(dn(Math.min(...t)),up(Math.max(...t)))},poly=(c,t)=>{let y=I(0);for(let i=c.length-1;i>=0;--i)y=add(c[i],mul(y,t));return y};
function divide(a,b){if(b[0]<=0) throw 'div';return mul(a,I(dn(1/b[1]),up(1/b[0])))}
function lag(n){let c=[I(1)];for(let j=0;j<n;j++)c.push(divide(scale(c[j],-2*(n-j)),I((j+1)**2)));return c}
const C=[lag(9),lag(10)],CD=C.map(c=>c.slice(1).map((a,i)=>scale(a,i+1)));
function val(i,t0,t1){const mid=(t0+t1)/2,h=(t1-t0)/2;return add(poly(C[i],I(mid)),mul(I(-h,h),poly(CD[i],I(t0,t1))))}
const M=4096,N=65536,T=64,H=T/N;
function cosine(x){let v=I(1),s=I(1),x2=mul(x,x);for(let k=1;k<=17;k++){v=divide(scale(mul(v,x2),-1),I(2*k*(2*k-1)));let next=add(s,v);if(k===17)return I(next[0],s[1]);s=next}}
const cs=Array.from({length:M+1},(_,i)=>cosine(scale(I(3.1415926535897927,3.141592653589794),i/M)));
for(let i=1;i<=M;i++) if(!(cs[i][0]<cs[i-1][0] && cs[i][1]<cs[i-1][1])) throw 'nonmonotone cosine grid';
function frac(k,side){let l=0,u=M+1;while(l<u){let m=(l+u)>>1;if(cs[m][side]>k)l=m+1;else u=m}return 2*Math.min(M,Math.max(0,l-(side===0?1:0)))/M-1}
const b=divide(I(1),I(10000)),b2=mul(b,b),cross=divide(scale(b,64),I(1904.93,1904.95)); // sqrt(10!) bracket checked below
if(!(1904.93**2<3628800 && 1904.95**2>3628800))throw 'sqrt';
let ex=I(1),dec=I(dn(1-H+H*H/2-H**3/6),up(1-H+H*H/2-H**3/6+H**4/24)),itot=I(0);
for(let i=0;i<N;i++){let lo=i*H,hi=lo+H,xt=I(lo,hi),p9=val(0,lo,hi),p10=val(1,lo,hi),u=add(I(1),mul(b2,p10)),q=mul(cross,poly([I(0),I(0),I(0),I(0),I(0),I(1)],xt)),av;
 if(u[0]>q[1])av=I(1);else if(u[1]<-q[1])av=I(-1);else {let k=divide(scale(u,-1),q);av=I(frac(k[1],0),frac(k[0],1))}
 let next=mul(ex,dec);itot=add(itot,scale(mul(I(next[0],ex[1]),mul(scale(p9,-1),av)),H));ex=next}
let tail=I(0),cc=1;for(let k=0;k<=9;k++){let ss=I(1),vv=I(1);for(let j=1;j<=k;j++){vv=divide(scale(vv,T),I(j));ss=add(ss,vv)}tail=add(tail,scale(ss,cc*(2**k)));cc=cc*(9-k)/(k+1)}
tail=mul(ex,tail); console.log(itot,tail,add(itot,I(-tail[1],tail[1])));
```