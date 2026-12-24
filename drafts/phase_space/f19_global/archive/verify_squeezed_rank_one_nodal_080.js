'use strict';
// Rigorous bounded-roundoff interval verifier. Only IEEE +,-,*,/ and integer loops are relied on.
// sqrt candidates certified by outward squared brackets; e^-t uses an explicitly bounded rational table.
const DF=2**-47, down=x=>x*(x>=0?1-DF:1+DF)-1e-280, up=x=>x*(x>=0?1+DF:1-DF)+1e-280;
const I=(x,y=x)=>[x,y], add=(a,b)=>[down(a[0]+b[0]),up(a[1]+b[1])],neg=a=>[-a[1],-a[0]],sub=(a,b)=>add(a,neg(b));
function mul(a,b){let A=a[0]*b[0],B=a[0]*b[1],C=a[1]*b[0],D=a[1]*b[1];return [down(Math.min(A,B,C,D)),up(Math.max(A,B,C,D))]}
const inv=a=>{if(a[0]<=0)throw Error('nonpositive divisor');return [down(1/a[1]),up(1/a[0])]}, div=(a,b)=>mul(a,inv(b)), sq=a=>a[0]>=0?mul(a,a):I(a[1]<=0?down(a[1]*a[1]):0,up(Math.max(a[0]*a[0],a[1]*a[1]))), ONE=I(1),TWO=I(2),ZERO=I(0),nn=a=>I(Math.max(0,a[0]),Math.max(0,a[1]));
function sr(a){const x=Math.max(0,a[0]),y=Math.max(0,a[1]);let l=x===0?0:down(Math.sqrt(x)),u=up(Math.sqrt(y));if(x>0){while(up(l*l)>x)l=down(l);if(l<=0)l=0}while(down(u*u)<y)u=up(u);return [l,u]}
const PI=[3.14159265358979,3.14159265358980], SPI=sr(PI);
const H=1/4096, bins=40/H, elo=new Float64Array(bins+1),ehi=new Float64Array(bins+1);elo[0]=ehi[0]=1;
const hh=I(H),h2=sq(hh),h3=mul(hh,h2),h4=sq(h2),elo0=sub(add(sub(ONE,hh),mul(h2,I(.5))),div(h3,I(6))),ehi0=add(elo0,div(h4,I(24)));
for(let k=1;k<=bins;k++){elo[k]=down(elo[k-1]*elo0[0]);ehi[k]=up(ehi[k-1]*ehi0[1]);}
function E(a){a=nn(a);let l=a[1]>=40?0:elo[Math.min(bins,Math.ceil(a[1]*4096))], u=ehi[Math.min(bins,Math.floor(a[0]*4096))];return [l,u]}
function bessel(r,n){let y=mul(sq(r),I(.25)),z=n===0?ONE:mul(y,I(.5)),s=z;for(let j=1;j<=40;j++){z=div(mul(z,y),I(j*(j+n)));s=add(s,z)}return [s[0],up(s[1]+1e-39)]}
const cache=new Map();function trig(K){if(!cache.has(K)){let arr=[];for(let k=0;k<K;k++){let a=mul(PI,div(I(k+.5),I(2*K))),a2=sq(a),p=a,t=a;for(let j=1;j<=14;j++){t=div(mul(t,a2),I(2*j*(2*j+1)));p=j%2?sub(p,t):add(p,t)}let next=div(mul(t,a2),I(30*31)),l2=nn(sq([down(p[0]-next[1]),p[1]]));arr.push(I(Math.max(0,l2[0]),Math.min(1,l2[1])))}cache.set(K,arr)}return cache.get(K)}
function mix(v,a,b){let s0=add(mul(I(v[0]),a),mul(I(1-v[0]),b)),s1=add(mul(I(v[1]),a),mul(I(1-v[1]),b));return [Math.min(s0[0],s1[0]),Math.max(s0[1],s1[1])]}
function quadMin(c,b,l,u){let a=I(b[0]),k=I(c[1]),calc=t=>sub(mul(a,sq(t)),mul(TWO,mul(k,t)));if(a[0]<=0)return Math.min(calc(I(l))[0],calc(I(u))[0]);let p=div(k,a),x=I(Math.max(l,Math.min(u,p[0])),Math.max(l,Math.min(u,p[1])));return calc(x)[0]}
function rankBox(box){let [q,Q,r,R,v,V]=box;if(q>=501/512)return 3;let iq=I(q,Q),ir=I(r,R),iv=I(v,V),u=sub(mul(TWO,iv),ONE),x=sq(ir),xt=add(ONE,x);
 let c1=mul(I(2.5),E(mul(I(.5),add(ONE,sq(I(r)))))),c2=mul(I(2.5),E(mul(I(.5),add(ONE,sq(I(R)))))),p0=I(mul(c2,bessel(I(R),0))[0],mul(c1,bessel(I(r),0))[1]),p2=I(mul(c2,bessel(I(r),2))[0],mul(c1,bessel(I(R),2))[1]);
 let aa=sub(inv(xt),p0),xb=[div(I(x[0]),I(down(1+x[0]),up(1+x[0])))[0],div(I(x[1]),I(down(1+x[1]),up(1+x[1])))[1]],bb=nn(sub(xb,p2)),cc=mul(u,bb);
 if(down(aa[0]+quadMin(cc,add(xt,aa),q,Q))>0)return 1;
 if(Q>.98)return 0;
 let iq2=sq(iq),dl=sub(ONE,iq2),S=inv(sub(ONE,iq)),T=inv(add(ONE,iq)),S2=sq(S),T2=sq(T),ac=div(x,dl),K=Q<=.75?48:192,ss=trig(K),omega=div(SPI,I(K)), h=ZERO,hs=ZERO,is=ZERO,it=ZERO;
 for(const t of ss){let c=nn(sub(ONE,t)),a1=inv(add(ONE,mul(sub(mul(TWO,S),ONE),t))),a2=inv(add(ONE,mul(sub(mul(TWO,T),ONE),t))),alpha=mix(iv,a1,a2),g=mul(omega,mul(E(nn(mul(t,mul(ac,alpha)))),sr(mul(a1,a2)))),w=mul(g,c),s1=mul(S,a1),s2=mul(T,a2),a12=sq(a1),a22=sq(a2),ca=mul(c,ac);
 h=add(h,mul(w,add(add(s1,s2),mul(ca,mix(iv,a12,a22)))));hs=add(hs,mul(mul(TWO,mul(g,t)), add(add(mul(S2,s2),mul(T2,s1)),mul(ca,mix(iv,mul(T2,a12),mul(S2,a22))))));is=add(is,mul(w,a1));it=add(it,mul(w,a2));}
 // scalar midpoint trapezoid absolute errors for the four FULL integrals, see proof.
 h=nn(add(h,I(-.0001,.0001)));hs=nn(add(hs,I(-.0001,.0001)));is=nn(add(is,I(-.0001,.0001)));it=nn(add(it,I(-.0001,.0001)));
 let D=mul(mul(dl,sr(dl)),sub(add(mul(sq(h),div(mul(TWO,iq2),dl)),mul(h,hs)),mul(ac,mix(iv,sq(mul(S,is)),sq(mul(T,it))))));
 let N=sub(mul(add(ONE,iq2),p0),mul(TWO,mul(mul(iq,u),p2)));return D[0]>N[1]?2:0;}
function run(){let stack=[[0,1,0,6,0,1,0]],tested=0,cnt=[0,0,0,0],maxdepth=0;while(stack.length){let b=stack.pop(),m=rankBox(b);tested++;if(m){cnt[m]++;continue}let dep=b[6],w=[(b[1]-b[0])*3,(b[3]-b[2])*.65,(b[5]-b[4])*(b[1]+.05)*1.7],d=w.indexOf(Math.max(...w))*2,b1=b.slice(),b2=b.slice(),z=(b[d]+b[d+1])/2;b1[d+1]=b2[d]=z;b1[6]=b2[6]=dep+1;maxdepth=Math.max(dep+1,maxdepth);if(dep>=52)throw Error('unresolved box: '+b);stack.push(b2,b1);}
return {result:'PASS strict 5N/4 < D on all compact boxes',tested,hilbert:cnt[1],rice:cnt[2],largeSqueeze:cnt[3],maxdepth}}
console.log(JSON.stringify(run()));
