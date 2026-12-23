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
const a=new F(9,10);const worlds=[{name:"A",mu:[[one,new F(1,5)],[a,new F(1,5)],[new F(7,10),new F(3,5)]]},{name:"B",mu:[[one,new F(1,8)],[a,new F(4,11)],[new F(17,25),new F(45,88)]]}];

const out=worlds.map(w=>{const m=Array.from({length:5},(_,j)=>w.mu.reduce((s,[x,v])=>s.plus(v.mul(pow(x,j))),zero));const c=(j)=>a.mul(m[j]).minus(one.plus(a).mul(m[j+1])).plus(m[j+2]);const [c0,c1,c2]=[0,1,2].map(c);const u=c1.div(c0);const d=j=>a.mul(m[j]).minus(m[j+1]);const from3=d(1).minus(d(2)).div(d(0).minus(d(1)));const mass=m[2].minus(a.plus(u).mul(m[1])).plus(a.mul(u)).div(one.minus(a)).div(one.minus(u));const T=m[1].minus(mass).div(one.minus(mass));const cp=w.mu.reduce((s,[x,v])=>s.plus(v.mul(x.minus(a).mul(pow(x.minus(u),2)).div(one.minus(a)).div(pow(one.minus(u),2)))),zero);
if(c0.cmp(0)<=0||c0.mul(c2).minus(c1.mul(c1)).cmp(0)!==0||u.cmp(w.mu[2][0])!==0||from3.cmp(u)!==0||mass.cmp(w.mu[0][1])!==0||cp.cmp(mass)!==0)throw Error("certificate failure");return {w:w.name,m,det:c0.mul(c2).minus(c1.mul(c1)),u,mass,T,cp}});
if(![0,1,2].every(i=>out[0].m[i].cmp(out[1].m[i])===0)||out[1].T.minus(out[0].T).cmp(new F(3,140))!==0)throw Error("counterexample not matched");
console.log(JSON.stringify(out.map(z=>({world:z.w,moments:z.m.map(x=>x.str()),det:z.det.str(),u:z.u.str(),b:z.mass.str(),T:z.T.str(),certificate:z.cp.str()})),null,2));