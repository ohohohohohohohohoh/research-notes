'use strict';
// Node.js only, all proof arithmetic is directed dyadic intervals in BigInt.
// Conditional Gaussian moments up to degree eight, including both infinite tails.
const D=1n<<120n;
function fl(a,b){if(b<=0n)throw 'd';return a>=0n?a/b:-((-a+b-1n)/b)}
const ce=(a,b)=>-fl(-a,b);
const V=(l,h=l)=>[l,h],Z=V(0n),J=V(D),K=(p,q=1)=>V(fl(BigInt(p)*D,BigInt(q)),ce(BigInt(p)*D,BigInt(q)));
const add=(a,b)=>V(a[0]+b[0],a[1]+b[1]),neg=a=>V(-a[1],-a[0]),sub=(a,b)=>add(a,neg(b));
function mul(a,b){const w=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]].sort((v,u)=>v<u?-1:v>u?1:0);return V(fl(w[0],D),ce(w[3],D))}
function div(a,b){if(b[0]<=0n)throw 'div0';return mul(a,V(fl(D*D,b[1]),ce(D*D,b[0])))}
function sq(a){let b=a[0]<0n?-a[0]:a[0],c=a[1]<0n?-a[1]:a[1],m=b>c?c:b,M=b>c?b:c;return V(a[0]*a[1]<=0n?0n:fl(m*m,D),ce(M*M,D))}
function ir(n){if(n<0n)throw 'sqrt-';if(n<2n)return n;let r=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){let h=(r+n/r)>>1n;if(h>=r)return r;r=h}}
function root(a){let b=ir(a[0]*D),c=ir(a[1]*D);return V(b,c+(c*c<a[1]*D?1n:0n))}
const sum=xs=>xs.reduce(add,Z),prod=xs=>xs.reduce(mul,J),R=root(K(2)),r=div(J,R);function atan(q){let u=K(1,q),x2=sq(u),s=u,v;for(let k=1;k<=45;k++){u=mul(neg(u),x2);v=add(s,div(u,K(2*k+1)));if(k===45)return V(v[0],s[1]);s=v}}
const pi=sub(mul(K(16),atan(5)),mul(K(4),atan(239))),invD=div(J,root(mul(K(2),pi)));
// x/4 grid finite endpoints A, symmetry, Taylor alternating at orders 100/101.
function endpoint(a){if(a===null)return {phi:Z,acf:K(1,2),pow:[J,...Array(8).fill(Z)]};let x=K(Math.abs(a),4),y=div(sq(x),K(2)),u=J,ee=J,ss=J,EO,SO;
for(let k=1;k<=101;k++){u=div(mul(neg(y),u),K(k));let E=add(ee,u),S=add(ss,div(u,K(2*k+1)));if(k===101){EO=V(E[0],ee[1]);SO=V(S[0],ss[1])}ee=E;ss=S}
let p=[J],xf=K(a,4);for(let j=1;j<=8;j++)p.push(mul(p[j-1],xf));
return {phi:mul(EO,invD),acf:prod([xf,SO,invD]),pow:p}}
let edges=[{...endpoint(null),acf:K(-1,2)}];for(let i=-20;i<=20;i++)edges.push(endpoint(i));edges.push(endpoint(null));let mm=[];
for(let i=1;i<edges.length;i++){let a=edges[i-1],b=edges[i],p=sub(b.acf,a.acf);if(p[0]<=0n)throw 'prob';let w=[p,sub(a.phi,b.phi)];for(let j=2;j<=8;j++)w.push(add(sub(mul(a.pow[j-1],a.phi),mul(b.pow[j-1],b.phi)),mul(K(j-1),w[j-2])));mm.push({p,m:w.map(v=>div(v,p))})}
const B=[[[J,0,0]],[[J,2,0],[J,0,2],[K(-1),0,0]],[[K(1,2),4,0],[J,2,2],[K(1,2),0,4],[K(-2),2,0],[K(-2),0,2],[J,0,0]],[[K(2),1,0]],[[K(-2),0,1]],[[R,2,0],[neg(R),0,2]],[[mul(K(-2),R),1,1]],[[R,3,0],[R,1,2],[mul(K(-2),R),1,0]],[[neg(R),2,1],[neg(R),0,3],[mul(K(2),R),0,1]]];
let PP=[];for(let i=0;i<9;i++)for(let j=0;j<=i;j++){let row=new Map();for(let [v,x,y] of B[i])for(let [w,a,b] of B[j]){let key=(x+a)*16+y+b;row.set(key,add(row.get(key)||Z,mul(v,w)))}PP.push([...row].map(([key,v])=>[v,key>>4,key%16]))}
function fv(f){let [c,C,b,B,d,D]=f;return [add(sq(c),sq(C)),add(sq(b),sq(B)),add(sq(d),sq(D)),add(mul(c,b),mul(C,B)),sub(mul(c,B),mul(C,b)),add(mul(c,d),mul(C,D)),sub(mul(c,D),mul(C,d)),add(mul(b,d),mul(B,D)),sub(mul(b,D),mul(B,d))]}
function vv(f){let v=fv(f),a=[];for(let i=0;i<9;i++)for(let j=0;j<=i;j++)a.push(i===j?sq(v[i]):prod([K(2),v[i],v[j]]));return a}
let A=[J,Z,J,Z,J,Z],v0=vv(A);const dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i])));let T=Z,G=Array(45).fill(Z),SR=Array(6).fill(Z),SI=Array(6).fill(Z);let nc=0;
for(let x of mm)for(let y of mm){let mom=PP.map(z=>sum(z.map(([k,i,j])=>prod([k,x.m[i],y.m[j]]))));let tau=div(root(dot(v0,mom)),K(3)),p=mul(x.p,y.p),pt=div(p,tau);
let sh=[J,x.m[1],y.m[1],x.m[2],y.m[2],mul(x.m[1],y.m[1])],pr=add(add(J,sh[1]),mul(r,sub(sh[3],sh[4]))),pi=add(sh[2],mul(R,sh[5])),lf=root(add(sq(pr),sq(pi)));if(lf[0]<=0n)throw 'zero anchor phase';
let nr=mul(p,div(pr,lf)),ni=mul(p,div(pi,lf));for(let j=0;j<6;j++){SR[j]=add(SR[j],mul(nr,sh[j]));SI[j]=add(SI[j],mul(ni,sh[j]))}
for(let j=0;j<45;j++)G[j]=add(G[j],mul(pt,mom[j]));T=add(T,mul(p,tau));nc++}
function evalbox(k,scale){let F=k?V(-D/BigInt(k),D/BigInt(k)):Z,one=add(J,F),f=[J,Z,one,F,one,F],t=F,g=root(sub(J,sq(t))),u=root(add(J,t)),v=root(sub(J,t)),sqrtg=root(g),m=vec=>mul(r,sub(sub(mul(add(J,t),vec[3]),mul(sub(J,t),vec[4])),mul(t,vec[0]))),z=vec=>prod([R,g,vec[5]]);
let coeff=[SR[0],SI[0],add(mul(u,SR[1]),mul(v,SI[2])),sub(mul(u,SI[1]),mul(v,SR[2])),add(m(SR),z(SI)),sub(m(SI),z(SR))];let L=div(dot(f,coeff),sqrtg),N=sum(f.map(sq)),jUpper=div(add(mul(N,T),div(dot(vv(f),G),N)),K(2)),eps=sub(sq(L),mul(scale,jUpper));if(L[0]<=0n)throw 'nonpositive tangent';return {margin:eps[0],normalized:fl(eps[0]*D,eps[0]<0n?N[0]:N[1])}}
// Expand the homogeneous quartic in a translated local chart to preserve exact cancellations.
const zP=()=>new Map(),pc=q=>new Map([[0,q]]),padd=(a,b)=>{let c=new Map(a);for(let [e,x] of b)c.set(e,add(c.get(e)||Z,x));return c},ps=m=>m.reduce(padd,zP()),pr=(a,b)=>{let c=zP();for(let [e,x] of a)for(let [j,y] of b)c.set(e+j,add(c.get(e+j)||Z,mul(x,y)));return c},pp=(a,x)=>pr(a,pc(x)),pn=a=>pp(a,K(-1)),pd=(a,b)=>padd(a,pn(b)),psq=a=>pr(a,a),vP=j=>new Map([[1<<(3*j),J]]),pv=[pc(J),pc(Z),padd(pc(J),vP(0)),vP(1),padd(pc(J),vP(2)),vP(3)];
const [a,Ai,b,Bi,d,Di]=pv,fvj=[padd(psq(a),psq(Ai)),padd(psq(b),psq(Bi)),padd(psq(d),psq(Di)),padd(pr(a,b),pr(Ai,Bi)),pd(pr(a,Bi),pr(Ai,b)),padd(pr(a,d),pr(Ai,Di)),pd(pr(a,Di),pr(Ai,d)),padd(pr(b,d),pr(Bi,Di)),pd(pr(b,Di),pr(Bi,d))],vvp=[];for(let i=0;i<9;i++)for(let j=0;j<=i;j++)vvp.push(pp(pr(fvj[i],fvj[j]),K(i==j?1:2)));
let mr=v=>mul(r,sub(v[3],v[4])),fr=v=>mul(r,sub(add(v[3],v[4]),v[0])),zz=v=>mul(R,v[5]),cp=[SR[0],SI[0],add(SR[1],SI[2]),sub(SI[1],SR[2]),add(mr(SR),zz(SI)),sub(mr(SI),zz(SR))];
const pN=ps(pv.map(psq)),pL=ps(pv.map((v,i)=>pp(v,cp[i]))),qP=pd(pd(pp(pr(pN,psq(pL)),K(2)),pp(psq(pN),T)),ps(vvp.map((z,i)=>pp(z,G[i]))));
function ZZ(v){let a=v[0]<0n?-v[0]:v[0],b=v[1]<0n?-v[1]:v[1];return V(0n,a>b?a:b)}
function bnd(p,delta){let ans=Z;for(let [key,v] of p){let P=J;for(let j=0;j<4;j++){let n=(key>>(3*j))&7;if(n){let u=J;for(let k=0;k<n;k++)u=mul(u,delta);P=mul(P,V(n%2?-u[1]:0n,u[1]))}}ans=add(ans,mul(v,P))}return ans}
function centered(k,kt=k){let delta=k?K(1,k):Z,dt=kt?K(1,kt):Z,h=V(-delta[1],delta[1]),frange=[J,Z,add(J,h),h,add(J,h),h],n=sum(frange.map(sq)),lu=dot(frange,[Z,Z,SR[1],SI[1],Z,Z]),lv=dot(frange,[Z,Z,SI[2],neg(SR[2]),Z,Z]),lm=dot(frange,[Z,Z,Z,Z,fr(SR),fr(SI)]),lg=dot(frange,[Z,Z,Z,Z,zz(SI),neg(zz(SR))]);
let err=add(add(mul(div(dt,add(J,root(sub(J,dt)))),add(ZZ(lu),ZZ(lv))),mul(dt,ZZ(lm))),mul(div(sq(dt),add(J,root(sub(J,sq(dt))))),ZZ(lg)));
let LL=bnd(pL,delta);if(LL[0]<=err[1])return {lowerBound:0n,ok:false};
let qb=sub(bnd(qP,delta),prod([K(4),n,ZZ(LL),err]));let den=mul(K(2),sq(n));let qn=div(qb,den);return {lowerBound:qn[0].toString(),ok:qn[0]>0n}}

let out={cells:nc,denominator:D.toString(),tests:[]};for(let k of [0,16384,4096,1024,512,256,128,64,32]){let v=evalbox(k,J);out.tests.push({radius:k?'1/'+k:'0',lower:v.margin.toString(),normalizedLower:v.normalized.toString(),ok:v.margin>0n})}
let bad=evalbox(0,K(115,100));out.centered=[64,32,24,20,16,12,10,8,6,4].map(k=>({k,...centered(k)}));out.negativeControlRejected=bad.margin<=0n;if(!out.tests.find(x=>x.radius==='1/1024').ok||!out.centered.find(x=>x.k===16).ok||!out.negativeControlRejected)throw 'certificate failed';console.log(JSON.stringify(out));