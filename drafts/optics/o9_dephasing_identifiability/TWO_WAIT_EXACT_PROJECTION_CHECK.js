const gcd=(a,b)=>b?gcd(b,a%b):a<0n?-a:a;
const f=(n,d=1n)=>{n=BigInt(n);d=BigInt(d);if(d==0n)throw Error("zero denominator");const g=gcd(n,d)*(d<0n?-1n:1n);return[n/g,d/g]};
const one=f(1),add=([a,b],[c,d])=>f(a*d+b*c,b*d),sub=([a,b],[c,d])=>f(a*d-b*c,b*d),mul=([a,b],[c,d])=>f(a*c,b*d),div=([a,b],[c,d])=>f(a*d,b*c),pow=([n,d],k)=>f(n**BigInt(k),d**BigInt(k)),cmp=(a,b)=>Math.sign(Number(sub(a,b)[0])),eq=(a,b)=>cmp(a,b)===0,fmt=([a,b])=>a+"/"+b;
const models=[
{b:f(19,52),low:f(1,4),high:f(193,440),wHi:f(44,83)},
{b:f(0),low:f(1,8),high:f(1201,1480),wHi:f(1369,2032)}];
const T=(m,t)=>add(mul(sub(one,m.wHi),pow(m.low,t)),mul(m.wHi,pow(m.high,t)));
const F=(m,t)=>add(m.b,mul(sub(one,m.b),T(m,t)));
const assert=x=>{if(!x)throw Error("assertion failed")};
for(const m of models){assert(eq(F(m,1),f(47,80))&&eq(F(m,2),f(359,800)));assert(cmp(m.high,f(9,10))<0&&cmp(m.low,f(0))>0&&cmp(m.low,m.high)<0&&cmp(m.wHi,f(0))>0&&cmp(m.wHi,one)<0)}
assert(eq(T(models[0],1),f(7,20))&&eq(T(models[1],1),f(47,80)));
assert(eq(sub(T(models[1],1),T(models[0],1)),f(19,80)));
const gap=t=>sub(F(models[0],t),F(models[1],t));
assert(cmp(gap(16),f(1,3))>0);
const facts=[1,2,4,8,16].map(t=>({t,F0:Number(F(models[0],t)[0])/Number(F(models[0],t)[1]),F1:Number(F(models[1],t)[0])/Number(F(models[1],t)[1]),gap:Number(gap(t)[0])/Number(gap(t)[1])}));
const knownUniform=Math.ceil(2*Math.log(2/.05)/(.5**2*.5**2*.1**2)),fixedPair=Math.ceil(288*Math.log(20));
const result={models:models.map(m=>({u:fmt(T(m,1)),F1:fmt(F(m,1)),F2:fmt(F(m,2))})),facts,knownUniform,fixedPair};const maxR=arr=>arr.reduce((a,b)=>cmp(a,b)>=0?a:b),minR=arr=>arr.reduce((a,b)=>cmp(a,b)<=0?a:b);
const r=f(9,10),alpha=f(1,2),d1=f(33,80),d2=f(441,800);
function testInside(u, X, Y, twoStrict=false){const [xl,xu]=X,[yl,yu]=Y,lo=maxR([xl,mul(alpha,sub(one,u))]),hi=minR([xu,sub(one,u)]);if(cmp(lo,hi)>0||cmp(u,r)>0||cmp(u,f(0))<=0)return false;
const l=mul(lo,div(sub(one,mul(r,u)),sub(one,u))),k=mul(hi,add(one,u));
if(eq(u,r))return !twoStrict&&cmp(l,yu)<=0&&cmp(yl,k)<=0;
return cmp(l,yu)<0&&(twoStrict?cmp(yl,k)<0:cmp(yl,k)<=0);}
const Z=[[d1,d1],[d2,d2]],a=f(37,110),z=f(47,80);assert(testInside(a,...Z,false)&&!testInside(a,...Z,true)&&testInside(z,...Z,true));assert(!testInside(sub(a,f(1,100000)),...Z)&&!testInside(add(z,f(1,100000)),...Z));
const rad=f(1,25),box=[[sub(d1,rad),add(d1,rad)],[sub(d2,rad),add(d2,rad)]],fl=f(47,362),fu=f(251,400);assert(testInside(fl,...box)&&!testInside(fl,...box,true)&&testInside(fu,...box,true));assert(!testInside(sub(fl,f(1,100000)),...box)&&!testInside(add(fu,f(1,100000)),...box));
for(const [l,h,xy] of [[a,z,Z],[fl,fu,box]])for(let k=1;k<=999;k++){let u=f(k,1000);assert(testInside(u,...xy)===(cmp(l,u)<=0&&cmp(u,h)<=0))}
assert(eq(mul(f(25600),div(add(one,mul(f(1,2),f(47,80))),f(2))),f(16560)));
assert(eq(mul(f(25600),div(add(one,mul(f(1,2),f(359,800))),f(2))),f(15672)));
const lower=f(37,110),A0=div(d1,sub(one,lower));assert(eq(A0,f(363,584))&&eq(add(sub(one,A0),mul(A0,pow(lower,2))),f(359,800)));
const score={...result,exactInterval:[fmt(a),fmt(z)],finiteShotBox:[fmt(fl),fmt(fu)],adaptiveStopsGuaranteed:false};
function compactBounds(alpha,r,[xl,xu],[yl,yu]){
 xl=Math.max(xl,alpha*(1-r)); xu=Math.min(xu,1);
 yl=Math.max(yl,alpha*(1-r*r)); yu=Math.min(yu,1);
 if(xl>xu||yl>yu||yu<xl)return null;
 const L=Math.max(0,1-xu/alpha,(1-yu/alpha)/r,yl/xu-1);
 const U=Math.min(r,1-xl,Math.sqrt(1-yl),(yu-xl)/(yu-r*xl));
 return L>U?null:[L,U];
} // Numeric convenience only: use outward-rounded arithmetic for rigorous reported bounds.
const toNum=([n,d])=>Number(n)/Number(d);
for(const [xy,low,high] of [[Z,a,z],[box,fl,fu]]){
 const ab=compactBounds(.5,.9,xy[0].map(toNum),xy[1].map(toNum));
 assert(Math.abs(ab[0]-toNum(low))<1e-13&&Math.abs(ab[1]-toNum(high))<1e-13);
}
score.syntheticBandsCoverageLower=1-4*Math.exp(-5.12);
score.exactArithmeticMembershipTests=1998;

console.log(JSON.stringify(score,null,2));
