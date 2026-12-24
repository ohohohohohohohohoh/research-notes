'use strict';
// Exact global parity-chord certificate; no binary floating-point arithmetic in proof.
const table=[[5,100],[13,100],[17,100],[20,100],[23,100],[25,100],[27,100],[28,100],[30,100],[31,100],[32,100],[33,100],[34,100],[35,100],[36,100],[35,99],[34,97],[35,92],[35,89],[37,83],[38,79],[38,77],[39,73],[40,70],[41,67],[42,64],[43,62],[43,60],[44,58],[45,56],[46,54],[47,52],[48,50],[49,48],[49,46],[50,44],[51,41],[52,39],[52,37],[53,37],[53,35],[54,33],[55,32],[56,30],[56,28],[57,26],[58,25],[59,23],[60,22],[60,21],[61,19],[62,18],[63,17],[64,15],[65,14],[65,13],[66,12],[67,11],[68,10],[69,8],[69,7],[70,6],[71,5],[72,4],[73,3],[74,2],[74,1],[75,1],[76,0],[77,0],[78,0],[79,0],[79,0],[80,0],[81,0],[82,0],[83,0],[83,0],[84,0],[85,0],[86,0],[86,0],[87,0],[88,0],[89,0],[89,0],[90,0],[91,0],[92,0],[92,0],[93,0],[94,0],[95,0],[95,0],[96,0],[97,0],[97,0],[98,0],[99,0],[99,0]];
function R(n,d=1n){n=BigInt(n);d=BigInt(d);if(d===0n)throw Error("zero denominator");return d<0n?{n:-n,d:-d}:{n,d};}
function add(a,b){return R(a.n*b.d+b.n*a.d,a.d*b.d)}
function neg(a){return R(-a.n,a.d)}
function sub(a,b){return add(a,neg(b))}
function mul(a,b){return R(a.n*b.n,a.d*b.d)}
function div(a,b){return R(a.n*b.d,a.d*b.n)}
function sq(a){return mul(a,a)}
function le(a,b){return a.n*b.d<=b.n*a.d}
function lt(a,b){return a.n*b.d<b.n*a.d}
function floorSqrt(n){if(n<0n)throw Error("sqrt negative");if(n<2n)return n;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let b=(a+n/a)/2n;if(b>=a)return a;a=b;}}
const Q=1n<<44n;
function sqrtLo(x){if(x.n<0n)throw Error("sqrt negative rational");return R(floorSqrt(x.n*Q*Q/x.d),Q)}
function sqrtHi(x){const lo=sqrtLo(x);return add(lo,R(1n,Q))}
const one=R(1),zero=R(0), half=R(1,2), Btarget=R(81,1000), Ktarget=R(54,100), Clow=sqrtLo(R(25,192));
function loss(y,v,c,b,alphaLo){
  const w=sub(sub(one,y),v);
  if(w.n<0n)throw Error("outside simplex");
  const base=add(add(div(y,R(4)),div(v,R(16))),div(w,R(64)));
  const L=add(add(div(y,R(4)),div(v,R(6))),mul(w,R(33,320)));
  const gain1=mul(mul(mul(c,alphaLo),y),half);
  const gain2=mul(mul(mul(c,b),Clow),sqrtLo(mul(y,v)));
  return sub(sub(add(base,mul(sq(c),L)),gain1),gain2);
}
let biggest=zero,biggestK2=zero;let vertices=0;
if(table.length!==100)throw Error("table length");
for(let i=0;i<100;i++){
 const [ci,bi]=table[i];if(ci<0||ci>100||bi<0||bi>100)throw Error("parameter range");
 const c=R(ci,100),b=R(bi,100),a2=mul(sq(sub(one,b)),add(one,b)),alo=sqrtLo(a2);
 const y0=R(i,100),y1=R(i+1,100);
 for(const y of [y0,y1])for(const v of [zero,sub(one,y)]){
   const upper=loss(y,v,c,b,alo);vertices++;
   if(!le(upper,Btarget))throw Error("vertex failure strip="+i+" c="+ci+" beta="+bi);
   if(lt(biggest,upper))biggest=upper;
 }
 const K2=mul(mul(sq(c),add(mul(R(3,2),a2),mul(R(125,64),sq(b)))),sub(one,y0));
 if(!le(K2,sq(Ktarget)))throw Error("vacuum penalty failure strip="+i);
 if(lt(biggestK2,K2))biggestK2=K2;
}
// Concave interpolation on x=vacuum overlap [1/5,1] and exact small-x estimate:
const A2=sub(R(2),Btarget),AL=R(1385,1000),AU=R(1386,1000),x0=R(1,5);
if(!lt(sq(AL),A2)||!lt(A2,sq(AU)))throw Error("A radical bracket");
const Cx=sub(R(5,4),Btarget);
const bracket=sub(sub(mul(R(2),mul(AL,sub(AL,one))),Ktarget),mul(x0,add(Cx,sq(sub(AU,one)))));
if(!(bracket.n>0n))throw Error("small-x chord");
if(!lt(sq(add(mul(R(4,5),AU),R(1,5))),R(43,25)))throw Error("bridge x=.2");
// Uniform Townes coefficient certified independently >.93110941705.
const k=R("93110941705","100000000000"),b2=div(R(2),A2);
const c2up=sub(add(R(2),b2),mul(R(2),sqrtLo(mul(R(2),b2))));
if(!lt(c2up,k))throw Error("c²<k");
const upper2=div(mul(b2,k),sub(k,c2up)), claimed=R(1117981,1000000);
if(!lt(upper2,sq(claimed)))throw Error("uniform coefficient failure");
function fmt(x){const t=x.n*10n**12n/x.d;return String(t/10n**12n)+"."+String(t%10n**12n).padStart(12,"0");}
console.log("PASS",vertices,"vertices (all rational outward bounds).");
console.log("max vertex upper floor display",fmt(biggest));
console.log("max K² floor display",fmt(biggestK2));
console.log("small-x positive bracket floor display",fmt(bracket));
console.log("uniform squared upper floor display",fmt(upper2));
console.log("S < 1.117981 (exact rational comparison).");