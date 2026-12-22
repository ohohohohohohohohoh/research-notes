// Two-wait aligned phase cycle and tilted-pulse obstruction. No dependencies.
// Run: node check_phase_cycle.js
function check() {
  "use strict";
  const dot = (x,y) => x.reduce((a,b,i)=>a+b*y[i],0);
  const cross = (a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  const rot=(r,k,phi)=>{const c=Math.cos(phi),s=Math.sin(phi),v=cross(k,r),w=dot(k,r);
    return r.map((x,i)=>c*x+s*v[i]+(1-c)*w*k[i])};
  const free=(r,q)=>[q*r[0],q*r[1],r[2]];
  const ctr=(r,m,k,phi,q)=>{const s=free(r,q);return (dot(m,s)-dot(m,rot(s,k,phi)))/2};
  let seed=717;
  const rand=()=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0; return seed/4294967296};
  const unit=()=>{const z=2*rand()-1,p=2*Math.PI*rand(),t=Math.sqrt(1-z*z);return [t*Math.cos(p),t*Math.sin(p),z]};
  let err=0;
  for(let i=0;i<2000;i++){const r=unit(),m=unit(),k=[0,0,1],phi=(2*rand()-1)*Math.PI,q=rand();
    err=Math.max(err,Math.abs(ctr(r,m,k,phi,q)-q*ctr(r,m,k,phi,1)))}
  if(err>=1e-12) throw Error("aligned identity failed");
  let fixtures=[];const c=0.6,h=0.3;
  for(const theta of [0.1,0.01,0.001]){
    const s=Math.sin(theta),co=Math.cos(theta),k=[s,0,co],m=[co,0,-s];
    const worlds=[-1,1].map(d=>{
      const r=m.map((x,i)=>c*x+d*Math.sqrt(1-c*c)*k[i]), b=r[2]*m[2], q=(h-b)/(c-b);
      if(!(q>0&&q<1&&Math.abs(dot(r,r)-1)<1e-12)) throw Error("unphysical");
      const means=[1,q].flatMap(f=>{const v=free(r,f);return [dot(m,v),dot(m,rot(v,k,Math.PI))]});
      if(means.some((x,i)=>Math.abs(x-[c,-c,h,-h][i])>=1e-12)) throw Error("means differ");
      return q;});
    const gap=Math.abs(worlds[1]-worlds[0]); fixtures.push({theta,q:worlds,gap,gapPerRadian:gap/theta});
  }
  return {alignedCases:2000,maxAbsoluteResidual:err,tiltedFixtures:fixtures};
}
console.log(JSON.stringify(check(), null, 2));
