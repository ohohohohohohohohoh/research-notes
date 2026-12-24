"use strict";
// Integer-only outward certificate. Fixed-point real x is (integer)/S; S is even for all divisions used in grid splitting.
const S=1n<<96n,S2=S*S,cd=(a,b)=>(a+b-1n)/b,ml=(a,b)=>a*b/S,mh=(a,b)=>cd(a*b,S),sqh=a=>cd(a*a,S);
const piLo=(3141592653589793n*S)/1000000000000000n;
// Check piLo < pi by Machin's formula: arctan positive alternating term lower/upper.
function atan(q,M,lo){let b=0n,v=BigInt(q);for(let n=0;n<=M;n++){let d=BigInt(2*n+1)*v,x=(n%2===0)===lo?S/d:cd(S,d);b+=(n%2===0?x:-x);v*=BigInt(q*q)}return b}
if(!(16n*atan(5,19,true)-4n*atan(239,18,false)>piLo))throw Error('Machin lower');
function isqrt(n){if(n<2n)return n;let u=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let v=(u+n/u)>>1n;if(v>=u)return u;u=v}}
const cc=new Map(),cw=new Map();
function expNeg(x,lo){if(x>22n*S)throw Error('exp domain');let term=S,sum=S;for(let k=1n;k<=80n;k++){let den=S*k;term=lo?cd(term*x,den):term*x/den;sum+=term}return lo?S2/(sum+term):cd(S2,sum)}
function wUp(l){let ret=cw.get(l);if(ret!==undefined)return ret;let z=cd(l*l,4n*S),sum=0n,term=S;for(let k=0n;k<36n;k++){sum+=cd(term,(k+1n)*(k+2n));term=cd(term*z,S*(k+1n)*(k+1n))}sum+=cd(2n*term,37n*38n);ret=mh(expNeg((l*l)/(2n*S),false),sum);cw.set(l,ret);return ret}
function cLo(s){let z=cc.get(s);if(z!==undefined)return z;let dd=S2-s*s,n=isqrt(dd);if(n*n<dd)n++;if(n===0n)throw Error('unbounded threshold; exclude s=1');z=S2/n;cc.set(s,z);return z}
function mLower(l,s,t){const X=S+s,Y=S-t,mu=l*l/(2n*X),muHi=cd(l*l,2n*X),ph=cd((X-Y)*S,4n*X),qh=cd(3n*S*(X-Y)*(X-Y),8n*(X+Y)*(X+Y));let term=S,sum=0n;
for(let k=0n;k<45n;k++){let beta=S-cd(ph,k+1n)-cd(qh,(k+1n)*(k+2n));if(beta<0)throw Error('sign');sum+=ml(term,beta);term=term*mu*(2n*k+3n)/(2n*S*(k+1n)*(k+1n))}
return ml(ml(ml(ml(piLo/2n,X),expNeg(2n*muHi,true)),ml(sum,sum)),cLo(s))}
function circle(l,u,s,t,sentinel=false){return mLower(l,s,t)-(sentinel?mh(1001n*S/1000n+1n,S+sqh(u)+wUp(l)):S+sqh(u)+wUp(l))}
function certify(){let end=9n*S/2n,st=[[0n,end,0n,S,0]],n=0,leaves=0,dep=0,minMargin=S;
 if(circle(0n,0n,0n,0n)<70n*S/1000n)throw Error('Fock-one control');
 const tt=45n*S/1000n;if(!(circle(end,end,tt,tt,true)<0n))throw Error('inflated target negative control');
 const tailLo=(end*end+S2/4n)*(S**5n)/(16n*(S2+end*end)**3n);
 if(!(tailLo>wUp(end)))throw Error('boundary for analytic tail');
 while(st.length){let [l,u,s,t,d]=st.pop();n++;let margin=circle(l,u,s,t);if(margin>0n){leaves++;dep=Math.max(dep,d);if(margin<minMargin)minMargin=margin;continue}if(d>36)throw Error('unproved box '+[l,u,s,t].map(x=>Number(x)/Number(S)));let a=(l+u)/2n,b=(s+t)/2n;if((u-l)*(2n*u+S)>=(t-s)*2n*S)st.push([l,a,s,t,d+1],[a,u,s,t,d+1]);else st.push([l,u,s,b,d+1],[l,u,b,t,d+1])}return {nodes:n,leaves,depth:dep,minPhysicalMarginLower:minMargin.toString()+'/'+S.toString(),tailBoundaryMarginLower:(tailLo-wUp(end)).toString()+'/'+S.toString(),negativeControl:'inflated RHS factor 1.001 is rejected at lambda=4.5,t=.045'}}
console.log(JSON.stringify(certify(),null,2));
