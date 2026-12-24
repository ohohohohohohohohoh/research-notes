"use strict";
// Exact rational verification of the final upper bound; uses no floating-point proof steps.
const U=1n<<160n;
function floor(x,y){if(y<=0n)throw Error("bad denominator");return x>=0n?x/y:-((-x+y-1n)/y)}
const ceil=(x,y)=>-floor(-x,y);
const R=(n,d=1n)=>[floor(n*U,d),ceil(n*U,d)];
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]],sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const mul=(a,b)=>{if(a[0]<0n||b[0]<0n)throw Error("negative factor");return [floor(a[0]*b[0],U),ceil(a[1]*b[1],U)]};
const div=(a,b)=>{if(a[0]<0n||b[0]<=0n)throw Error("division");return [floor(a[0]*U,b[1]),ceil(a[1]*U,b[0])]};
function isqrt(n){if(n<0n)throw Error("sqrt");if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y}}
const sqrt=a=>[isqrt(U*a[0]),isqrt(U*a[1])+1n];
const w=sub(R(3n),mul(R(3n,2n),sqrt(R(3n))));
const A=sqrt(sub(R(2n),add(R(1n,16n),div(mul(w,w),R(6n)))));
const b=div(sqrt(R(2n)),A), c=sub(sqrt(R(2n)),b);
const D=R(93110941705n,100000000000n);
const S=mul(b,sqrt(div(D,sub(D,mul(c,c)))));
const xstar=div(mul(b,c),sub(D,mul(c,c)));
if(S[1]>=R(1119172014n,1000000000n)[0]||S[0]<=R(1119172013n,1000000000n)[1]||xstar[0]<=0n||xstar[1]>=U)throw Error("bound not certified");
console.log(JSON.stringify({scale:U.toString(),upperNumerator:S[1].toString(),lowerNumerator:S[0].toString(),statement:"global C < 1.119172014"}));