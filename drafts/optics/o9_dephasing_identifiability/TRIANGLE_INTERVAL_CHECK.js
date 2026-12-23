const g=(a,b)=>b?g(b,a%b):a<0n?-a:a;
class F{
 constructor(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("zero denominator");if(d<0n){n=-n;d=-d}let a=g(n,d);this.n=n/a;this.d=d/a}
 plus(x){x=fr(x);return new F(this.n*x.d+x.n*this.d,this.d*x.d)} neg(){return new F(-this.n,this.d)} minus(x){return this.plus(fr(x).neg())} mul(x){x=fr(x);return new F(this.n*x.n,this.d*x.d)} div(x){x=fr(x);return new F(this.n*x.d,this.d*x.n)} cmp(x){let a=this.minus(x).n;return a<0n?-1:a>0n?1:0} str(){return String(this.n)+"/"+String(this.d)} num(){return Number(this.n)/Number(this.d)}
}
const fr=x=>x instanceof F?x:new F(x),zero=fr(0),one=fr(1);
const mul=(a,b)=>a.map(x=>x.mul(b));const add=(a,b)=>a.map((x,i)=>x.plus(b[i]));const diff=(a,b)=>add(a,mul(b,-1));const prod=(a,b,m)=>a.reduce((u,v,i)=>u.plus(b.reduce((s,w,j)=>s.plus(v.mul(w).mul(m[i+j])),zero)),zero);
function tri(m,r,f){const poly=(z,w)=>[z.mul(w),z.plus(w).neg(),one].map(v=>v.div(one.minus(z)).div(one.minus(w)));
const V=[poly(zero,zero),poly(zero,r),poly(f,r)],cand=[];
function addp(a,name){cand.push([prod(a,a,m),name])}
V.forEach((v,i)=>addp(v,'v'+i));for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let a=V[i],s=diff(V[j],a),z=prod(s,s,m);if(z.cmp(0)!==0){let t=prod(a,s,m).neg().div(z);if(t.cmp(0)>0&&t.cmp(1)<0)addp(add(a,mul(s,t)),i+':'+j)}}
const a=V[0],u=diff(V[1],a),v=diff(V[2],a),A=prod(u,u,m),B=prod(u,v,m),C=prod(v,v,m),E=prod(u,a,m).neg(),D=prod(v,a,m).neg(),det=A.mul(C).minus(B.mul(B));if(det.cmp(0)!==0){const x=E.mul(C).minus(D.mul(B)).div(det),y=A.mul(D).minus(B.mul(E)).div(det);if(x.cmp(0)>=0&&y.cmp(0)>=0&&x.plus(y).cmp(1)<=0)addp(add(add(a,mul(u,x)),mul(v,y)),'int')}
return cand.sort((a,b)=>a[0].cmp(b[0]))[0]}
const pow=(x,k)=>{let t=one;while(k--)t=t.mul(x);return t};
const r=new F(9,10),a=new F(1,5),b=new F(1,2),ms=Array.from({length:5},(_,j)=>new F(1,4).plus(pow(a,j).div(4)).plus(pow(b,j).div(2)));

const mn=(a,b)=>a.cmp(b)<=0?a:b,mx=(a,b)=>a.cmp(b)>=0?a:b;
const alpha=new F(1,4);
function bounds(m,e){const ymin=mx(alpha.mul(one.minus(r)),mx(zero,one.minus(m[1]).minus(e))),ymax=mn(one,one.minus(m[1]).plus(e));if(ymin.cmp(ymax)>0)throw Error('empty data');
const f=mn(r,one.div(one.plus(ymin)));
const raw=[-1,1].map(s=>tri(m.map((x,j)=>j?x.plus(e.mul(s*(j%2?-1:1))):x),r,f)[0]);
const lo=mx(zero,raw[0]),hi=mn(one.minus(alpha),raw[1]);if(lo.cmp(hi)>0)throw Error('empty endpoint interval');
return {b:[lo,hi],T:[mx(zero,one.minus(ymax.div(one.minus(hi)))),mn(one,one.minus(ymin.div(one.minus(lo))))]}}
const asText=z=>Object.fromEntries(Object.entries(z).map(([k,a])=>[k,a.map(x=>x.str())]));
function assert(z,tag){if(!z)throw Error(tag)}
const e=new F(1,10000),allCases=[
 {name:'two-interior',mass:[[one,new F(1,4)],[new F(1,5),new F(1,4)],[new F(1,2),new F(1,2)]],target:new F(2,5)},
 {name:'single-boundary-x=r',mass:[[one,new F(1,4)],[r,new F(3,4)]],target:r},
 {name:'single-b=0',mass:[[one,zero],[new F(2,5),one]],target:new F(2,5)}];
let checks=0;
for (const c of allCases){const b=c.mass[0][1],m=Array.from({length:5},(_,j)=>c.mass.reduce((v,[z,w])=>v.plus(w.mul(pow(z,j))),zero));
 const ex=bounds(m,zero);assert(ex.b.every(x=>x.cmp(b)===0)&&ex.T.every(x=>x.cmp(c.target)===0),c.name+' exact');
 for(let k=0;k<16;k++){const obs=m.map((x,j)=>j?x.plus(e.mul(k&(1<<(j-1))?1:-1)):x);const w=bounds(obs,e);assert(w.b[0].cmp(b)<=0&&w.b[1].cmp(b)>=0&&w.T[0].cmp(c.target)<=0&&w.T[1].cmp(c.target)>=0,c.name+' corner '+k);checks++}}
const result={exact_fixtures:allCases.length,moment_box_corners:checks,rad_0001:asText(bounds(ms,e)),rad_001:asText(bounds(ms,new F(1,1000)))};
console.log(JSON.stringify(result,null,2));
