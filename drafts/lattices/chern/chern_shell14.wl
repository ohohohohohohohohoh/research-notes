(* Exact shell-14 calculation for the two-band model of arXiv:2609.31437v1,
   Eqs. (1)-(3). Periodic kx,ky modulo 2 Pi, lattice spacing 1. A common
   positive energy unit can be chosen freely. The hybridization and mass
   arrays use the main-text normalization, with mu0 preceding the mass array. *)
ClearAll["Global`*"];
check[name_, expr_] := If[TrueQ[expr], Print[name, ": OK"],
  Print[name, ": FAILED ", expr]; Exit[1]];
orbits = {{1,0},{1,1},{2,0},{2,1},{2,2},{3,0},{3,1},{3,2},{4,0},
  {4,1},{3,3},{4,2},{5,0},{4,3},{5,1}};
tau53={3,-5,-5,0,2,1,10,3,13,-4,-2,-15,-151,-119,-24};
mu53={-30001,-20969,12740,-36879,-17885,-24720,-6115,28841,-3865,-48436,-48829,
  2139,-50938,-5753,-19015,9824};

(* The last expressions of verifyModel expose the algebraic root data used
   again in the optional fixed-hybridization calculation at the end. *)
sinOverSin[0, x_] := 0;
sinOverSin[i_Integer?Positive, x_] := ChebyshevU[i-1,x];
verifyModel[tau_List,mu_List,target_Integer]:=(
  f = Expand[tau . (Function[o, With[{i=First[o], j=Last[o]},
    sinOverSin[i,u] ChebyshevT[j,v] + sinOverSin[j,u] ChebyshevT[i,v]]] /@ orbits)];
  g = f /. {u -> v, v -> u};
  mass = Expand[First[mu] + Rest[mu] . (Function[o, With[{i=First[o], j=Last[o]},
    ChebyshevT[i,u] ChebyshevT[j,v] + ChebyshevT[j,u] ChebyshevT[i,v]]] /@ orbits)];
  (* X=sin(kx) f(u,v), Y=sin(ky) g(u,v). This expression for the momentum
     Jacobian also works at u or v = +/-1, without division by a sine. *)
  jac = Expand[(u f-(1-u^2) D[f,u]) (v g-(1-v^2) D[g,v])
               -(1-u^2) (1-v^2) D[f,v] D[g,u]];
  toSP[h_] := Module[{r=SymmetricReduction[Expand[h], {u,v}, {s,p}]},
    If[Last[r] =!= 0, Print["Symmetry failure"];Exit[1]]; First[r]];
  inside[h_, x_] := Select[SolveValues[h==0, x, Reals], -1 < # < 1 &];
  signsAt[a_,b_] := (Sign /@ ({jac,mass} /. {u->a,v->b}));
  rows = {{1,Sequence@@signsAt[1,1]},{2,Sequence@@signsAt[1,-1]},
          {1,Sequence@@signsAt[-1,-1]}};
  orbitSP={{2,1},{0,-1},{-2,1}};
  Do[Do[AppendTo[rows, {4,Sequence@@signsAt[a,b]}];AppendTo[orbitSP,{a+b,a b}],
    {b,inside[g /. u->a, v]}], {a,{-1,1}}];
  Do[AppendTo[rows, {4,Sequence@@signsAt[b,b]}];AppendTo[orbitSP,{2 b,b^2}],
    {b,inside[f /. u->v, v]}];
  Print["corner/edge/diagonal orbits: ",Length[rows]];
  (* For other orbits, use s=u+v, p=u v. Roots with u,v distinct are real
     and in (-1,1) exactly when the four strict tests below hold. *)
  eq1=toSP[f+g]; eq2=toSP[Cancel[(f-g)/(u-v)]];
  basis=GroebnerBasis[{eq1,eq2},{p,s},MonomialOrder->Lexicographic];
  univar=SelectFirst[basis,FreeQ[#,p]&];
  linear=SelectFirst[basis,Exponent[#,p]===1&];
  check["Shape basis for all off-diagonal roots",Length[basis]==2 &&
    FreeQ[Coefficient[linear,p],s] && Coefficient[linear,p]=!=0];
  pval=Cancel[-(linear /. p->0)/Coefficient[linear,p]];
  rem[h_] := PolynomialRemainder[h /. p->pval, univar,s];
  check["Elimination back-substitution", rem[eq1]===0 && rem[eq2]===0];
  check["No repeated elimination roots", Exponent[PolynomialGCD[univar,D[univar,s]],s]==0];
  tests=rem /@ {s^2-4p,4-s^2,1-s+p,1+s+p};
  js=rem[toSP[jac]]; ms=rem[toSP[mass]];
  rr=SolveValues[univar==0,s,Reals];
  physical=Select[rr,Function[r,And@@Thread[(tests /. s->r)>0]]];
  Do[AppendTo[rows,{8,Sign[js /. s->r],Sign[ms /. s->r]}];
    AppendTo[orbitSP,{r,pval /. s->r}],{r,physical}];
  check["No vanishing masses or Jacobians", AllTrue[Flatten[rows[[All,{2,3}]]],Abs[#]===1&]];
  signed=Times@@@rows;
  Print["{number of cones, same sign, opposite sign, absolute C}: ",
    {Total[rows[[All,1]]],Total[Select[signed,Positive]],-Total[Select[signed,Negative]],
    Abs[Total[signed]]/2}];
  check["Attained Chern number",Abs[Total[signed]]/2===target];

  (* A regular point in the full parameter family suffices to establish generic
     attainment of the complex mixed-volume count. Use the complete equations
     above; check that no branches overlap and every complex root is simple. *)
  coprime[q_,h_,x_] := Exponent[PolynomialGCD[q,h],x]==0;
  singleBranches=Join[Table[{g /. u->a,jac /. u->a}, {a,{-1,1}}],
    {{f /. u->v,jac /. u->v}}];
  check["Separated and simple complex boundary/diagonal branches",
    And@@(Function[row,coprime[row[[1]],(1-v^2) row[[2]],v]] /@ singleBranches)];
  check["Separated and simple complex off-diagonal branch",
    And@@(coprime[univar,#,s]& /@ {rem[s^2-4p],rem[1-s+p],rem[1+s+p],js})];
  complexCount=4+4 Total[Exponent[First[#],v]& /@ singleBranches]+8 Exponent[univar,s];
  check["Regular complex root count 140",complexCount===140];
);
Print["Full shell-14 maximum: saturating Hamiltonian"];
verifyModel[tau53,mu53,53];
(* For generic hopping parameters, X+Y=X-Y=0 has 140 simple torus roots
   (64+64 are the two areas; 268 is their Minkowski-sum area). A nonzero
   onsite shift can avoid zero mass at all complex roots. Equation (9) of
   arXiv:2609.31437v1 then has dimension 140 and absolute signature 2 |C|.
   The 17 character probes below pair to zero by the toric Euler-Jacobi
   theorem. If a nonzero combination vanished at all 140 roots, choose a
   pencil member of X,Y sharing no factor with it. A Newton square of
   width 4 and the mass polygon of widths 10,10 have mixed area 80.
   Thus the 17 probes stay independent. The residue form must have both
   inertia indices >=17, giving |C| <=70-17. Perturbing any gapped model
   within the real coefficient family preserves the integer C and covers
   nongeneric coefficients. The regular complex count above supplies an
   explicit point in the generic set. *)
(* Convex polygon supports for X+Y and X-Y. All vertices are in cyclic order. *)
pPlus={{0,-5},{5,0},{5,1},{4,3},{3,4},{1,5},{0,5},{-5,0},{-5,-1},
       {-4,-3},{-3,-4},{-1,-5}};
pMinus=({#[[1]],-#[[2]]}& /@ pPlus);
area[vertices_]:=Abs[Total[MapThread[Det[{#1,#2}]&,
  {vertices,RotateLeft[vertices]}]]]/2;
faces=Join[Flatten[Table[{{i,j,12},{i,2j,21},{2i,j,21}},
  {i,{-1,1}},{j,{-1,1}}],2],{{1,0,10},{-1,0,10},{0,1,10},{0,-1,10}}];
insideS[k_]:=And@@(Function[n,Take[n,2].k<Last[n]] /@ faces);
onS=Select[Tuples[Range[-10,10],2],Function[k,
  And@@(Function[n,Take[n,2].k<=Last[n]] /@ faces) &&
  Count[faces,n_ /; Take[n,2].k==Last[n]]>=2]];
sumVertices=Sort[onS,(ArcTan@@#1)<(ArcTan@@#2)&];
check["Newton polygon areas and mixed area",
  {area[pPlus],area[pMinus],area[sumVertices]}=={64,64,268} &&
  And@@(Function[n,Max[Take[n,2].#& /@ pPlus]+Max[Take[n,2].#& /@ pMinus]==Last[n]] /@ faces)];
massSupport=Select[Tuples[Range[-5,5],2],#.#<=26&];
check["Fourier support of the fourteen shells", Sort[DeleteDuplicates[
  Sort[Abs[#],Greater]& /@ DeleteCases[massSupport,{0,0}]]]==Sort[orbits]];
inConvex[k_,v_]:=With[{edges=RotateLeft[v]-v},
  Min[MapThread[Det[{#1,k-#2}]&,{edges,v}]]>=0];
plusSupport=Select[massSupport,# != {0,0} && Times@@#>=0&];
check["Convex hull of the Fourier support of X+Y (X-Y by reflection)",
  Complement[pPlus,plusSupport]=={} && And@@(inConvex[#,pPlus]& /@ plusSupport)];
Q=Join[Select[Tuples[Range[-2,2],2],Total[Abs[#]]<=2&],
       {{-2,-1},{-1,-2},{-2,1},{-1,2}}];
shifts=DeleteDuplicates[Flatten[Table[a-b,{a,Q},{b,Q}],1]];
(* For each touching shift only the orbit (4,3) meets the boundary. Its
   two coefficients are equal in the mass. In the component
   sign(dx) X + sign(dy) Y they also have equal nonzero coefficients:
   the sine factors contribute the same sign after the signed sum. *)
check["All 17-probe residue cancellations",Length[Q]==17 && And@@Table[
  With[{outer=Select[massSupport,!insideS[delta+#]&],sgn=Sign[delta]},
    outer=={} || (Sort[outer]==Sort[{sgn {4,3},sgn {3,4}}] &&
                  Times@@sgn!=0)],
  {delta,shifts}]];
check["Probe rank intersection bound",4*10+4*10<complexCount];
Print["Upper bound for shell 14: ",complexCount/2-Length[Q]];
Print["Fixed hybridization S207: independent auxiliary result"];
tau52 = {-90806,-39106,56980,239328,-31476,-211086,-106712,113188,
  -43194,-489048,14212,-20440,-689564,830816,0};
mu52 = {39400,67860,58106,58711,100480,38184,36632,60539,37651,20466,
  35417,8183,16323,5306,5336,9778};
verifyModel[tau52,mu52,52];
(* Fix the published hybridization in (S207), but allow ALL shell-14 masses
   to vary. The only remaining value above 52 is 53. Its sign can be made
   positive by reversing the mass. Its mismatched orbits must have weight 5.
   For each such pattern a positive dependence rules out a separating mass. *)
order=Ordering[N[orbitSP[[All,1]],35]];
orderedRows=rows[[order]];
features=Prepend[(Function[o,With[{i=First[o],j=Last[o]},
  toSP[ChebyshevT[i,u]ChebyshevT[j,v]+ChebyshevT[j,u]ChebyshevT[i,v]]]] /@ orbits),1];
exactFeatures=(Function[sp,features /. Thread[{s,p}->sp]] /@ orbitSP[[order]]);
mid=Round[N[exactFeatures,35] 10^15]/10^15;
entryError=1/10^14;
check["Certified rational feature enclosures",
  And@@(TrueQ[Abs[#]<entryError]& /@ Flatten[exactFeatures-mid])];
witnesses={{{1,2},{1,3,4,7,8,9,11,12,13,14,15,16,17,18,19,20,22}},
{{1,3},{1,4,6,7,8,9,11,12,13,14,15,16,17,18,19,20,22}},
{{1,4},{3,4,7,8,9,10,11,12,13,14,15,17,18,19,20,21,22}},
{{1,7},{2,3,5,8,9,10,11,12,13,14,15,16,17,18,19,20,22}},
{{1,8},{2,4,5,6,7,9,10,11,13,14,15,16,17,18,19,20,22}},
{{1,11},{1,3,4,5,6,7,8,9,10,11,14,15,16,17,18,19,20}},
{{1,14},{2,4,5,6,7,8,9,10,11,12,15,16,17,19,20,21,22}},
{{1,17},{2,3,5,7,8,9,11,12,13,14,15,16,18,19,21,22,23}},
{{1,18},{3,5,6,7,8,9,10,11,12,13,14,15,17,19,20,21,22}},
{{1,20},{1,3,5,7,8,9,11,12,13,14,15,16,17,18,19,21,22}},
{{1,21},{1,3,4,7,8,9,10,11,12,13,14,15,17,18,19,20,22}},
{{1,22},{1,3,4,5,6,8,9,11,12,13,14,15,16,17,18,19,20}},
{{2,23},{3,6,7,8,9,11,12,13,14,15,16,17,18,19,20,21,23}},
{{3,23},{2,4,6,7,8,9,11,12,13,14,15,16,17,18,19,20,23}},
{{4,23},{1,2,4,6,7,8,10,11,12,13,15,16,17,19,20,21,23}},
{{7,23},{1,2,3,5,8,9,10,11,12,13,14,15,17,18,19,20,23}},
{{8,23},{1,2,4,5,6,7,9,10,11,12,14,15,17,19,20,21,23}},
{{11,23},{2,3,4,5,6,7,9,10,13,14,15,16,17,18,19,20,22}},
{{14,23},{1,2,3,6,7,8,10,11,12,13,14,15,16,19,20,21,23}},
{{17,23},{1,2,3,4,7,8,9,11,12,13,14,15,16,18,19,21,22}},
{{18,23},{1,2,4,6,7,8,10,11,12,13,14,15,17,19,20,21,23}},
{{20,23},{2,3,7,8,9,11,12,13,14,15,16,17,18,19,20,21,23}},
{{21,23},{2,3,4,7,8,9,10,11,12,13,14,15,17,18,19,20,23}},
{{22,23},{2,3,4,7,8,9,11,12,13,14,15,16,17,18,19,20,23}}};
possibilities=Select[Subsets[Range[Length[rows]],{1,5}],Total[orderedRows[[#,1]]]==5&];
check["All 24 possible mismatch patterns are covered",
  Sort[possibilities]===Sort[witnesses[[All,1]]] && Length[possibilities]===24];
certifies[{bad_,supports_}]:=Module[{orient,A0,B,lambda0,q},
  orient=orderedRows[[All,2]]; orient[[bad]]=-orient[[bad]];
  A0=Append[Transpose[(mid orient)[[supports]]],ConstantArray[1,17]];
  B=Inverse[A0];lambda0=Last[Transpose[B]];
  q=Norm[B,Infinity] 17 entryError;
  TrueQ[q<1 && Min[lambda0]>q Norm[lambda0,Infinity]/(1-q)]
];
check["Exact positive-dependence certificates for all patterns",AllTrue[witnesses,certifies]];
Print["Exact maximum for the fixed S207 hybridization and all shell-14 masses: 52"];

