// Node >= 18 or a BigInt-enabled JS engine. No imports or solver.
"use strict";
const ok=(c,msg)=>{if(!c)throw Error(msg)};
const det=(a,b,c)=>a*c-b*b;
let count=0, singular=0;
const D=10n*20n**4n;
for(const i of [0n,1n,5n,14n])for(const j of [3n,5n,14n,18n])
for(const [c1,c2] of [[0n,0n],[0n,6n],[2n,5n],[4n,6n]]) {
  const ib=10n-c1-c2, m=[];
  for(let k=0n;k<=4n;k++)m.push(ib*20n**4n+(c1*i**k+c2*j**k)*20n**(4n-k));
  const y=m.slice(0,4).map((z,k)=>z-m[k+1]),[u,v,w,z]=y;
  const A=u-v, E=v-w, C=w-z, d=(20n-i)*(20n-j), s=(20n-i-j)*20n,t=400n;
  ok(A*s+E*t===d*u && E*s+C*t===d*v,"B times interpolant");
  ok(10n*(s*u+t*v)===(c1+c2)*D*d,"exact quadratic optimum");
  for(let l=0;l<2;l++) {
    let X=l===0?v:18n*u-20n*v,Y=l===0?w:18n*v-20n*w,Z=l===0?z:18n*w-20n*z;
    ok(X>=0n&&Z>=0n&&det(X,Y,Z)>=0n,"mobile support LMI");
  }
  const near=p=>(p>=0n?1n:-1n)*((16n*(p>=0n?p:-p)+d)/(2n*d));
  const e0=near(s)*d-8n*s,e1=near(t)*d-8n*t;
  const err=A*e0*e0+2n*E*e0*e1+C*e1*e1;
  ok(err>=0n && err<=D*d*d,"mesh 1/8 objective error <=1/64");
  if(det(A,E,C)===0n)singular++; count++;
}
const endpoints=[];
for(const [end, bn,bd,tn,td] of [[275n,1n,11n,14n,25n],[278n,1n,8n,19n,35n]]) {
  const [m0,m1,m2,m3,m4]=[1250n,750n,500n,360n,end];
  const a=m0-m1,v=m1-m2,w=m2-m3,z=m3-m4;
  const A=a-v,E=v-w,C=w-z, H=det(A,E,C);
  const num=C*a*a-2n*E*a*v+A*v*v, den=m0*H;
  ok(H>0n && det(v,w,z)>0n && det(9n*a-10n*v,9n*v-10n*w,9n*w-10n*z)>0n,"strict positive nodes");
  ok((den-num)*bd===den*bn,"sharp b endpoint");
  ok((num*m0-a*den)*td===m0*num*tn,"T endpoint");
  endpoints.push({m4:end+"/1250",b:bn+"/"+bd,T:tn+"/"+td});
}
console.log(JSON.stringify({count,singular,endpoints}));