# Finite rates versus the closure: an exact rank-face audit
Wenrui Ma — AI-assisted working note, December 23, 2026. Standalone addendum to [the four-moment feasible offset note](SHARP_FEASIBLE_INTERVAL.md). Not peer reviewed.

Let μ=bδ1+Σw_iδxi be a probability measure with ≤2 mobile nodes, μ_mobile=Σw_iδxi, x_i∈(0,r] when rates are finite, 0<r<1, and 1−b≥α (α>0 excludes pure static). Write m_j=∫x^j dμ for j=0,...,4, m0=1 exact, m1,...,m4 in a given simultaneous rectangle. Put y_j=m_j−m_{j+1}, M=[[y0,y1],[y1,y2]], N=[[y1,y2],[y2,y3]], B=M−N, v=(y0,y1). D0 is the box with M⪰0, N⪰0, rM−N⪰0, [[1,vᵀ],[v,B]]⪰0. Do NOT initially impose α on D0. The previous moment lemma gives its closed-domain model ν=(1−x)μ_mobile with ≤2 nodes, b=1−vᵀB†v, where x=0 is admitted only as a limit (infinite, NOT zero, rate). A particular m is physically finite iff rank N=rank M.

**Algorithm/proof.** If D0 is empty the result is empty. Else maximize ρ subject to m∈D0, N⪰ρI, using exact feasibility or certified bounds (PSD float tolerance alone is insufficient).
1. If some N_full≻0, Dfinite is dense in D0: every m mixes with its full-rank witness at arbitrarily small weight in the convex domain. N then becomes positive definite, so its mobile nodes are strictly positive. Since Dfinite=∪_{0<κ≤r} {m∈D0:N⪰κM} is convex, b(Dfinite) is an interval. Its endpoints as infimum/supremum agree with those on D0 by continuity, but either endpoint may only be approached. For exact endpoint inclusion, on the fiber jointly impose rank N=rank M, B t=v and tᵀv=1−b. Lastly intersect that endpoint-aware interval with [0,1−α]. If this leaves only an excluded endpoint, the finite model consistent with α is empty: do not apply the density argument after clipping unless you redo its hypotheses.
2. If every N is singular, convexity forces their positive-semidefinite nonzero values to have the same one-dimensional range (otherwise the sum at a midpoint would have rank two). Obtain any nonzero N by maximizing tr N. Its N00>0, and from N=∫x[1,x]ᵀ[1,x]dν every strictly positive mobile node across the entire moment domain must be the same u=N01/N00>0. The closed measure can add an x=0 atom that N cannot see; finite rates cannot. The exact finite range is the linear intersection
   0≤b≤1−α,   L_j≤b+(1−b)u^j≤U_j  (j=1,2,3,4).
   All points in a nonempty resulting interval are attained. The constant sequence b=1 is allowed in this formula only if α=0. If the model instead requires exactly two distinct positive-weight mobile modes, no model on this singular face qualifies.
3. If every N is zero, y1=∫x dν=0, so under finite rates there are no mobile modes. Only m1=m2=m3=m4=1, b=1 can qualify; the box must contain that point and α must be zero.

**Two exact singular fixtures (r=9/10, τ=1).** (i) m=(160,72,52,42,37)/160. The closed witness .2δ1+.3δ0+.5δ1/2 has b=1/5. N rank one with u=1/2, but M has rank two. A finite model would force m1=(1+b)/2, hence b=−1/10; impossible. (ii) m=(64,40,28,22,19)/64. Both M and N have rank one, u=1/2, the exact physical b=1/4. Admitted for α≤3/4; ruled out already for α=4/5. These are concrete distinctions between supported physics and closure, not claims that every box is pathological.

Implementation below (V8 BigInt, both tests executed; not physical data):
```js
"use strict";
const ok=(p,s)=>{ if(!p) throw Error(s); };
const det=(a,b,c)=>a*c-b*b;
const tests = [
  {m:[160,72,52,42,37], closedB:[1,5], finite:false}, // .2[1]+.3[0]+.5[.5]
  {m:[64,40,28,22,19], closedB:[1,4], finite:true}    // .25[1]+.75[.5]
];
for (const z of tests) {
  const [M0,M1,M2,M3,M4]=z.m.map(BigInt), y=[M0-M1,M1-M2,M2-M3,M3-M4];
  const [a,c,e,f]=y,S=det(a,c,e);
  ok(c>0n && 2n*e===c && det(c,e,f)===0n,"rank-one N, u=1/2");
  ok((S===0n)===z.finite,"finite node iff rank M agrees");
  // A finite distribution supported at {1,u} forces b=2*m1-1.
  const bNum=2n*M1-M0;
  if(z.finite) {
    for(let j=1;j<=4;j++)ok((1n<<BigInt(j))*BigInt(z.m[j])===((1n<<BigInt(j))-1n)*bNum+M0,"finite moment");
    ok(4n*bNum===M0,"exact b 1/4");
    ok(5n*(M0-bNum)<4n*M0,"alpha=4/5 correctly excludes");
  } else ok(bNum<0n, "closed witness, no finite model");
}
console.log("2/2 exact rational singular-face fixtures passed");
```

Classical truncated Hausdorff predecessor: Curto–Fialkow (1991), [Theorem 4.1](https://hjm.math.uzh.ch/v017n4/0603CURTO.pdf#page=20). No claim of mathematical priority.