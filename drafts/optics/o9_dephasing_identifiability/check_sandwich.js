// Double-switch dephasing note. Run: node check_sandwich.js (no dependencies).
// Deterministic arithmetic verification. Not experimental data.
'use strict';
let state=0x12345678;
function rnd(){state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296;}
function assert(x,msg){if(!x)throw Error(msg);}
const plus=(a,b)=>a.map((v,i)=>v+b[i]), sc=(c,v)=>v.map(x=>c*x);
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
const norm=a=>Math.sqrt(dot(a,a)), unit=a=>sc(1/norm(a),a);
const cross=([a,b,c],[d,e,f])=>[b*f-c*e,c*d-a*f,a*e-b*d];
const z=[0,0,1], axis=(th,ph)=>[Math.sin(th)*Math.cos(ph),Math.sin(th)*Math.sin(ph),Math.cos(th)];
function rot(k,ang,x){const c=Math.cos(ang),s=Math.sin(ang);return plus(plus(sc(c,x),sc(s,cross(k,x))),sc((1-c)*dot(x,k),k));}
function filt(k,ang,x){return sc(.5,plus(x,sc(-1,rot(k,ang,x))));}
function D(q,r){return [q*r[0],q*r[1],r[2]];}
function raw(q,e,f,r,m,K,L,H,R,b=0){return b+dot(m,f?rot(H,R,D(q,e?rot(K,L,r):r)):D(q,e?rot(K,L,r):r));}
function amp(q,r,m,K,L,H,R,b=0){let h=0;for(let e=0;e<2;e++)for(let f=0;f<2;f++)h+=(-1)**(e+f)*raw(q,e,f,r,m,K,L,H,R,b)/4;return h;}
function sample(){return sc(rnd(),axis(Math.acos(2*rnd()-1),2*Math.PI*rnd()));}
const pflip=(k,t)=>(1-dot(z,rot(k,t,z)))/2;
let factorizationError=0, flipIdentityError=0, maxExcess=0, sharedExcess=0, crossError=0;
for(let i=0;i<10000;i++){
 const r=sample(), b=.5*(2*rnd()-1),m=sc(1-Math.abs(b),sample()),q=rnd();
 const a=Math.PI/2*rnd(),g=Math.PI/2*rnd(),K=axis(a,2*Math.PI*rnd()),H=axis(g,2*Math.PI*rnd());
 const L=2*Math.PI*rnd(),R=2*Math.PI*rnd(), sl=filt(K,L,r);
 const V=dot(m,filt(H,R,sl)),C=dot(m,filt(H,R,z))*dot(z,sl), pL=pflip(K,L),pR=pflip(H,R);
 for(const qj of [1,q])factorizationError=Math.max(factorizationError,Math.abs(amp(qj,r,m,K,L,H,R,b)-(qj*V+(1-qj)*C)));
 flipIdentityError=Math.max(flipIdentityError,Math.abs(pL-Math.sin(L/2)**2*Math.sin(a)**2),Math.abs(dot(filt(H,R,z),filt(H,R,z))-pR));
 maxExcess=Math.max(maxExcess,Math.abs(C)-Math.sqrt(Math.max(0,pL*pR)));
 const xa=(raw(1,0,0,z,m,K,L,H,R,b)-raw(1,0,1,z,m,K,L,H,R,b))/2;
 const xb=(raw(1,0,0,r,z,K,L,H,R)-raw(1,1,0,r,z,K,L,H,R))/2;
 crossError=Math.max(crossError,Math.abs(xa*xb-C),Math.abs((amp(q,r,m,K,L,H,R,b)-xa*xb)-q*(amp(1,r,m,K,L,H,R,b)-xa*xb)));
 const scale=rnd(), mc=sc(scale,r), vv=amp(1,r,mc,K,L,K,-L),cc=amp(0,r,mc,K,L,K,-L);
 sharedExcess=Math.max(sharedExcess,-cc,cc-vv*Math.sin(a)**2,Math.abs(cc-scale*dot(z,sl)**2),Math.abs(vv-scale*dot(sl,sl)));
}
let rawError=0, gapError=0, sharedRawError=0;
for(const alpha of [.0001,.03,.2,.7,1])for(const frac of [.001,.1,.25]){
 const t=alpha*frac,th=Math.asin(Math.sqrt(t)),k=axis(th,0),v=[-Math.cos(th),0,Math.sin(th)],w=[0,1,0];
 const A=Math.sqrt((1+alpha)/2), B=Math.sqrt((1-alpha)/2), cp=t*(alpha+1)/2, cm=t*(alpha-1)/2;
 const rp=plus(sc(A,v),sc(B,w)),mp=plus(sc(A,v),sc(-B,w));
 const rm=plus(sc(B,v),sc(A,w)),mm=plus(sc(-B,v),sc(A,w));
 const qp=(alpha/2-cp)/(alpha-cp),qm=(alpha/2-cm)/(alpha-cm);
 assert(qp>=0&&qm<=1,'physical parameters');
 const expected=alpha*t/(2*(alpha-cp)*(alpha-cm));
 gapError=Math.max(gapError,Math.abs(expected-(qm-qp)));
 assert(expected+1e-12>=4*t/(9*alpha),'gap lower bound');
 const qs=(.5-t)/(1-t);
 for(let e=0;e<2;e++)for(let f=0;f<2;f++)for(let j=0;j<2;j++){
  const target=(-1)**(e+f)*alpha*(j?.5:1);
  rawError=Math.max(rawError,Math.abs(raw(j?qp:1,e,f,rp,mp,k,Math.PI,k,Math.PI)-target),Math.abs(raw(j?qm:1,e,f,rm,mm,k,Math.PI,k,Math.PI)-target));
  for(const [a,q] of [[v,qs],[w,.5]])sharedRawError=Math.max(sharedRawError,Math.abs(raw(j?q:1,e,f,a,sc(alpha,a),k,Math.PI,k,Math.PI)-target));
 }
}
const out={randomDraws:10000,indistinguishablePairs:15,maxFactorizationError:factorizationError,maxFlipIdentityError:flipIdentityError,maxGeneralBoundExcess:maxExcess,maxSharedIdentityOrBoundError:sharedExcess,maxRawError:rawError,maxGapIdentityError:gapError,maxSharedRawError:sharedRawError,maxCrossCalibrationError:crossError};
for(const [k,x] of Object.entries(out))if(k.startsWith('max'))assert(x<3e-12,k+': '+x);
console.log(JSON.stringify(out,null,2));