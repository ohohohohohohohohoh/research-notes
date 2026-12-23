// Arithmetic diagnostics for TWO_MODE_SHORT_MINIMAX.md; no dependencies.
// Exact rational-grid polynomial annihilation; double precision for target and
// stable series for the tiny signed difference. Run node check_two_mode_short_minimax.js.
function reproduce() {
  const assert = (ok, msg) => { if (!ok) throw new Error(msg); };
  const abs = n => n < 0n ? -n : n;
  function weights(nodes) {
    const z = nodes.map(BigInt);
    const den = z.map((a,i)=>z.reduce((p,b,j)=>i===j?p:p*(a-b),1n));
    const common = den.reduce((p,a)=>p*abs(a),1n);
    const w = den.map(a=>common/a);
    const S = -w[1]-w[3];
    assert(S===w[0]+w[2]+w[4] && S>0n,"mass normalization");
    for(let k=0;k<=3;k++) {
      assert(z.reduce((sum,a,i)=>sum+w[i]*a**BigInt(k),0n)===0n,"moment "+k);
    }
    assert(z.reduce((sum,a,i)=>sum+w[i]*a**4n,0n)===common,"fourth divided difference");
    return {z,w,S,common};
  }
  function evaluate(nodes,unit,h,epsilon,kind) {
    const {z,w,S}=weights(nodes);
    const a=w.map(v=>Number(v)/Number(S));
    const lambda=z.map(v=>Number(v)*unit);
    const b=a[0];
    function F(which,t) {
      return a.reduce((s,v,i)=>s+(which*v>0?which*v*Math.exp(-lambda[i]*t):0),0);
    }
    function rawStable(t) {
      // Exact cancellation of low moments proved above avoids roundoff.
      let sum=0;
      let factor=1;
      for(let k=1;k<=50;k++){
        factor*=(-t/k);
        if(k>=4)sum+=factor*a.reduce((s,v,i)=>s+v*lambda[i]**k,0);
      }
      return sum;
    }
    const TA=(F(1,1)-b)/(1-b), TB=F(-1,1);
    const gap = TB-TA;
    const t=2, E=rawStable(t);
    assert(b>0 && b<=1/4+1e-12,"transverse fraction");
    assert(gap>2*epsilon,"target separation");
    assert(E>=0 && E<=t**4/(24)*(unit**4)*Number(
      z.reduce((sum,v,i)=>sum+w[i]*v**4n,0n))/Number(S)*(1+1e-10),"divided difference bound");
    return {kind,h,epsilon,lambda,b,target_gap:gap,normalized_raw_gap_at_t2:E,
      target_gap_over_epsilon:gap/epsilon};
  }
  const cases=[];
  // rho=p/192, in (0,1/4]; epsilon=rho*h/48.
  for(const h of [1e-3,1e-2,1/8]){
    for(const p of [1,3,7,19,48]){
      const D=192, rho=p/D;
      cases.push(evaluate([0,D,D+p,3*D,3*D+p],h/D,h,h*rho/48,"fine"));
    }
  }
  // r/h=m>=4, ζ=h/m, epsilon=r/768.
  for(const r of [0.05,0.2,0.5]){
    for(const m of [4,8,20,100,1920]){
      const h=r/m;
      cases.push(evaluate([0,m,2*m,m*m,m*m+1],h/m,h,r/768,"coarse"));
    }
  }
  return {cases:cases.length,exact_moment_checks:cases.length*5,
    min_target_gap_over_epsilon:Math.min(...cases.map(x=>x.target_gap_over_epsilon)),
    examples:[cases[3],cases[19],cases[29]]};
}
console.log(JSON.stringify(reproduce(),null,2));
