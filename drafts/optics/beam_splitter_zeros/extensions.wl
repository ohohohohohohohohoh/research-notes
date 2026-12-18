(* Exact checks for the companion research note. m >= 1, a,b >= 0,
   N=a+b>=m integer, d=a-b, x=2T-1 in (-1,1). In the rational case
   p,q are positive coprime integers and r=p/q=T/(1-T).
   eta is a squared internal-state overlap in [0,1]. *)
ClearAll["Global`*"];
check[label_, expr_] := If[TrueQ[expr], Print["PASS  ",label],
  Print["FAIL  ",label,"   ",ToString[expr,InputForm]]; Exit[1]];
zero[expr_] := Together[expr] === 0;
show[label_, expr_] := Print[label,"   ",ToString[expr,InputForm]];
Print["Kernel  ",$Version];
fall[y_, k_Integer] := Product[y-i,{i,0,k-1}];
amp[m_Integer, a_, b_, p_, q_] := Sum[Binomial[m,j] fall[a,j] fall[b,m-j] p^j (-q)^(m-j),{j,0,m}];
center[m_Integer] := Expand[amp[m,(n+d)/2,(n-d)/2,1+x,1-x]];
f3=center[3]; f4=center[4];

(* Rational cases and the change of variables. *)
check["rational second order",zero[amp[2,a,(p a-dd)/q,p,q]-(dd (dd+q)-p(p+q)a)]];
red=dd(dd+q)(dd+2q)-p(p+q)(3dd-2(p-q))a;
check["rational third order",zero[amp[3,a,(p a-dd)/q,p,q]-red]];
cst=4(p-q)(2p+q)(p+2q);
check["divisor is exhaustive",zero[PolynomialRemainder[27dd(dd+q)(dd+2q),3dd-2(p-q),dd]-cst]];
ratPairs[pp_,qq_] := Module[{div=Divisors[Abs[cst/.{p->pp,q->qq}]],v,aa,bb},
 Sort@Table[v=(h+2(pp-qq))/3; aa=v(v+qq)(v+2qq)/(pp(pp+qq)h); bb=(pp aa-v)/qq;
   If[IntegerQ[aa]&&IntegerQ[bb]&&Min[aa,bb]>=0&&aa+bb>=3,{aa,bb},Nothing],{h,Join[div,-div]}]];
check["2/3 complete",ratPairs[2,1]==={{1,8},{14,14}}];
check["20/21 gives at least seven for the uniformity problem", Length[ratPairs[20,1]]===7];
show["20/21 outputs",ratPairs[20,1]];
check["log coefficients",zero[Normal[Series[Log[1+r z]+r Log[1-z],{z,0,4}]]
   -(-r(r+1)z^2/2+r(r^2-1)z^3/3-r(r^3+1)z^4/4)]];

(* Leading forms and Hermite interpolation. The arbitrary-m rank proof
   is in the note. Here all linear algebra is exact and representative. *)
topChecks=Table[zero[Coefficient[Expand[amp[m,t a,t b,r,1]],t,m]-(r a-b)^m],{m,1,8}];
check["leading forms, m=1 through 8",And@@topChecks];
bound[m_,k_] := Sum[Max[0,m-(k-1)j],{j,1,m}];
rankChecks=Flatten@Table[With[{deg=m+j,sites=Range[k]},
  MatrixRank[Flatten[Table[Table[If[h<=i,fall[i,h]s^(i-h),0],{i,0,deg}],
    {s,sites},{h,0,j}],1]]===Min[deg+1,k(j+1)]],{m,2,7},{k,2,m},{j,0,m-1}];
check["confluent Vandermonde rank",And@@rankChecks];
show["m=4 bounds for degrees 2,3,4,5",Table[bound[4,k],{k,2,5}]];
momentChecks=Table[With[{ff=center[m],lead=fall[n,m]},
  zero[Coefficient[ff,x,m]-lead] &&
  zero[Coefficient[ff,x,m-1]/lead-m d/n] &&
  zero[Coefficient[ff,x,m-2]/lead-Binomial[m,2](d^2-n)/(n(n-1))]],{m,2,8}];
check["monic first and second root moments",And@@momentChecks];
derivativeChecks=Flatten[Table[With[{ff=(center[m]/fall[n,m])/.{n->nn,d->2aa-nn}},
  zero[ff-m!/nn! D[(x+1)^aa (x-1)^(nn-aa),{x,nn-m}]]],{nn,2,8},{m,1,nn},{aa,0,nn}]];
check["derivative representation",And@@derivativeChecks];
eisensteinChecks=Table[With[{p0=NextPrime[m]},Module[{g=Expand[amp[m,m,p0,r,1]/m!]},
  IrreduciblePolynomialQ[g] && CountRoots[g,{r,0,Infinity}]==m &&
  PolynomialMod[g,p0]===r^m && Mod[Coefficient[g,r,0],p0^2]!=0]],{m,2,8}];
check["sharp degree-m examples from Eisenstein primes",And@@eisensteinChecks];

(* Third order, any quadratic x with minimal polynomial X^2-uX+v. *)
delta=u^2-4v;
{rem0,rem1}=CoefficientList[PolynomialRemainder[f3,x^2-u x+v,x],x];
lin=d((2n-3)delta-6(1-v))+n u((n-1)delta-3(1-v));
check["linear recovery of output difference",
  zero[PolynomialRemainder[rem0,rem1,d]-(n-1)lin/3]];
check["third-order reciprocal odd/even",
  zero[(rem0/.{u->0,v->-w})-d(d^2+2-3n+3(n-2)(n-1)w)] &&
  zero[(rem1/.{u->0,v->-w})-(n-2)(3d^2-3n+n(n-1)w)]];
check["off-diagonal divisor 45",PolynomialRemainder[16n(3n-8),4n-9,n]===-45];
check["possible totals",Select[(Divisors[45]+9)/4,IntegerQ[#]&&#>=3&]==={3,6}];

(* Fourth order, conjugates x and -x, 0<w=x^2<1 rational nonsquare. *)
{even,odd}=CoefficientList[PolynomialRemainder[f4,x^2-w,x],x];
di=3+18w-6n w+3w^2-4n w^2+n^2 w^2;
off=3+20w-6n w+17w^2-12n w^2+2n^2 w^2;
dsq=3n-2-(n-1)(n-2)w;
check["quartic reciprocal reduction",zero[(even/.d->0)-n(n-2)di] &&
 zero[odd-4(n-3)d(d^2-dsq)] &&
 zero[PolynomialRemainder[even,d^2-dsq,d]+2(n-1)(n-2)off]];
check["off-diagonal denominator divides seven",Resultant[(n-1)(n-2),2n^2-12n+17,n]===7];
totals[pol_,val_] := Cases[Solve[(pol/.w->val)==0 && n>=4,n,Integers],Rule[n,i_Integer]:>i,Infinity];
offPairs[val_] := Sort@Flatten[Table[With[{v0=Sqrt[dsq/.{n->nn,w->val}]},
 If[IntegerQ[v0]&&0<v0<=nn&&EvenQ[nn-v0],
    {{(nn-v0)/2,(nn+v0)/2},{(nn+v0)/2,(nn-v0)/2}},{}]],{nn,totals[off,val]}],1];
quarticTable=Table[{i/7,offPairs[i/7],Select[totals[di,i/7],EvenQ]},{i,1,6}];
show["complete off-diagonal quartic cases and diagonal totals",quarticTable];
check["all six candidates classified",quarticTable==={{1/7,{{2,6},{6,2}},{}},{2/7,{},{}},
 {3/7,{{3,5},{5,3}},{}},{4/7,{},{}},{5/7,{},{}},{6/7,{},{}}}];

(* Quartic elliptic curve for rational r. Exclude every possible positive
   rational root of its remaining discriminant factor, exactly. *)
bb=3dd^2+(7-4r)dd+3(r^2-r+1);
hh=bb^2-3dd(dd+1)(dd+2)(dd+3);
check["quartic square completion",zero[(3r(r+1)a-bb)^2-hh-3amp[4,a,r a-dd,r,1]]];
discpoly=Expand[-Discriminant[hh,dd]/5184];
check["quartic discriminant polynomial",CoefficientList[discpoly,r]===
  {72,432,652,-700,-2513,-1100,914,-1100,-2513,-700,652,432,72}];
rc=Union[Flatten[Outer[Divide,Divisors[72],Divisors[72]]]];
check["quartic nonsingular for all positive rational ratios",Select[rc,(discpoly/.r->#)==0&]==={}];
check["75:25 quartic",zero[(hh/.r->3)-(6dd^4-48dd^3+118dd^2-228dd+441)]];

(* qutrit Fourier matrix; the polynomial is six times the coefficient. *)
om=(-1+I Sqrt[3])/2; ss=a+om b+Conjugate[om]c;
st=ComplexExpand[ss^3-3ss Conjugate[ss]+2(a+b+c)];
tri=Sum[If[i+j<=3,6fall[a,i]fall[b,j]fall[c,3-i-j]om^(j+2(3-i-j))/
  (i! j! (3-i-j)!),0],{i,0,3},{j,0,3}];
check["tritter Newton identity",zero[tri-st]];
check["tritter necessity, two counts equal",
 zero[ComplexExpand[Im[st]]+3Sqrt[3](a-b)(b-c)(c-a)/2]];
check["tritter integer parametrization",zero[(st/.{a->v0+dd,b->v0,c->v0})-(dd(dd-1)(dd-2)+6v0)]];

(* Number-resolving detectors insensitive to internal state; each port
   contains photons in one pure internal mode, no losses. *)
idProb[l_,k_,a0_]:=If[a0<0||a0>l+k,0,a0!(l+k-a0)!/(l! k!) t^(k-a0)(1-t)^(l+a0)
  Sum[Binomial[l,i]Binomial[k,a0-i](-t/(1-t))^i,{i,Max[0,a0-k],Min[l,a0]}]^2];
event[a0_]:=Factor[Sum[Binomial[3,k](1-e)^k e^(3-k) Sum[Binomial[k,j](1-t)^j t^(k-j)
 idProb[3,3-k,a0-j],{j,0,k}],{k,0,3}]];
prob=event[2]; ts=(5+{-1,1}Sqrt[5])/10;
check["six-photon reflection symmetry and ideal dip",zero[prob-event[4]]&&
 zero[(prob/.e->1)-12t(1-t)(1-5t+5t^2)^2]];
check["depth at both settings",And@@(FullSimplify[(prob/.t->#)==3(2-3e^2+e^3)/25]& /@ts)];
check["six-photon detuning curvature and overlap coefficient",
 And@@(FullSimplify[({D[prob,{t,2}]/2,-D[prob,e]}/.{t->#,e->1})=={12,9/25}]& /@ts)];
check["photon-number probability normalized",zero[Sum[event[j],{j,0,6}]-1]];
hom=1-2(1+e)t(1-t);
norm6=Cancel[prob/(prob/.e->0)]; norm2=Cancel[hom/(hom/.e->0)];
check["distinguishable baselines and normalized leakage",
 And@@(FullSimplify[({prob/.e->0,(D[norm6,{t,2}]/2)/.e->1,(-D[norm6,e])/.e->1}/.t->#)
   =={6/25,50,3/2}]& /@ts) &&
 Simplify[({hom/.e->0,(D[norm2,{t,2}]/2)/.e->1,(-D[norm2,e])/.e->1}/.t->1/2)
   =={1/2,8,1}]];

(* Finite search only. Factor every quartic for every physical pair at
   totals 4..240. Multiplicity inside a single polynomial counts once. *)
cap=240;
harvest=Reap[Do[Do[If[MemberQ[{2,3},Exponent[base,x]],Sow[{CoefficientList[base,x],{aa,nn-aa}}]],
  {base,First /@ Rest[FactorList[f4/.{n->nn,d->2aa-nn}]]}],{nn,4,cap},{aa,0,nn}]][[2,1]];
byDegree[j_] := GatherBy[Select[harvest,Length[First[#]]===j+1&],First];
shared=Select[byDegree[2],Length[#]>1&];
show["all repeated quadratic factors in the specified window",shared];
check["finite search counts",Sort[First[First[#]]& /@shared]==={{-3,0,7},{-1,0,5},{-1,0,7}} &&
 (Length /@shared)==={2,2,2}];
cubics=byDegree[3];
show["physical ordered pairs in the window",Sum[nn+1,{nn,4,cap}]];
show["distinct cubics, incidences, maximum multiplicity",{Length[cubics],Total[Length /@cubics],Max[Length /@cubics]}];
show["all repeated cubic factors",Select[cubics,Length[#]>1&]];
check["complete cubic window",Length[cubics]===480 && Total[Length /@ cubics]===480 &&
 Max[Length /@ cubics]===1 && Sum[nn+1,{nn,4,cap}]===29151];
If[MemberQ[$ScriptCommandLine,"export-cubics"],
 Export["cubic_factors.tsv",Prepend[Sort[Join[Last[#],First[#]]& /@ Flatten[cubics,1]],
  {"a","b","c0","c1","c2","c3"}],"TSV"]];
