(* Exact scalar checks for one dimensionless optical mode, hbar = 1.
   eta is power transmissivity. x,y are real components of z = 2 Conjugate[alpha].
   u is |z|^2/2, d is positive normalized defect, p is vacuum probability.
   Analytical compactness, all-state inequalities and general sequence limits
   are handled in audit_parts/loss.md, not inferred from these checks. *)
ClearAll["Global`*"];
results = {};
SetAttributes[check, HoldRest];
check[name_, test_] := Module[{res = TimeConstrained[test, 12, "timeout"]},
  AppendTo[results, {name, res}];
  Print[If[TrueQ[res], "PASS ", "FAIL "], name,
    If[TrueQ[res], "", "  " <> ToString[res, InputForm]]]
];
Print[$Version];

(* Optical normalization and Gaussian kernel. *)
assEta = 0 < eta < 1;
vac = 2 Exp[-2 (x^2+y^2)]/Pi;
scaledVac = (vac /. {x -> x/2, y -> -y/2})/4;
check["N01 displaced-parity vacuum pushed from alpha to z",
  Simplify[scaledVac == Exp[-(x^2+y^2)/2]/(2 Pi)]];
check["N02 Fock versus phase-space radial Jacobians",
  FullSimplify[{r Exp[-r^2/2], 2 r Exp[-r^2]} /. r -> Sqrt[2 u], u>0]/
    Sqrt[2 u] == {Exp[-u], 2 Exp[-2 u]}];
check["N03 Gaussian detailed balance via exponent difference",
  FullSimplify[x^2+(y-Sqrt[eta] x)^2/(1-eta) -
    y^2-(x-Sqrt[eta] y)^2/(1-eta) == 0, assEta]];
check["N04 Gaussian characteristic semigroup variance",
  FullSimplify[1-eta+eta (1-e0) == 1-eta e0]];
check["N05 interference density Radon Nikodym factor",
  FullSimplify[(Exp[-u/eta]/eta)/Exp[-u] == Exp[-(1/eta-1)u]/eta,
    eta>0 && u>=0]];
check["N06 centered versus physically normalized defect",
  FullSimplify[(1+v) ((1+dx)^2/(1+v)-1) == 2 dx+dx^2-v, v>=0]];
check["N07 output amplitude identity before first-order estimate",
  FullSimplify[(Sqrt[(1+d)/p]-1)(Sqrt[(1+d)/p]+1) ==
    (d+1-p)/p, d>=0 && 0<p<=1]];

(* Integer photon numbers and real radial arguments. *)
fockMix[nn_, rr_, ee_] := Sum[
  Binomial[nn,j] ee^j (1-ee)^(nn-j) (-1)^j LaguerreL[j,rr], {j,0,nn}];
expandedMix[nn_, rr_, ee_] := Sum[
  Binomial[nn,j] (1-2 ee)^(nn-j) (ee rr)^j/j!, {j,0,nn}];
check["F01 lossy Fock Wigner polynomial, exact degrees zero through eight",
  And @@ Table[Expand[fockMix[n,u,eta]-expandedMix[n,u,eta]] == 0,{n,0,8}]];
check["F02 factor two at half loss, exact degrees zero through eight",
  And @@ Table[Expand[fockMix[n,u,1/2]-(u/2)^n/n!] == 0,{n,0,8}]];
check["F03 input vacuum leakage monotonic in real extension of photon number",
  FullSimplify[D[1-(1-eta)^n,n] > 0 && (1-(1-eta)^n /. n -> 1) == eta,
    assEta && n>=1]];
check["F04 displaced parity geometric trace integral",
  FullSimplify[2 eta/(1-(2 eta-1)) == eta/(1-eta), 1/2<eta<1]];
rho2 = {{1+(1-eta) eps^2, eps Sqrt[eta]}, {eps Sqrt[eta], eta eps^2}}/(1+eps^2);
check["F05 lossy qubit mixedness determinant",
  Together[Det[rho2]-(1-eta) eta eps^4/(1+eps^2)^2] == 0];
qW = Tr[rho2 . {{1, x+I y}, {x-I y,x^2+y^2-1}}];
check["F06 lossy qubit disk and central negative value",
  FullSimplify[qW == (eta eps^2 ((x+1/(eps Sqrt[eta]))^2+y^2) +
    (1-2 eta) eps^2)/(1+eps^2) &&
    (qW /. {x -> -1/(eps Sqrt[eta]),y->0}) < 0,
    1/2<eta<=1 && eps>0 && Element[{x,y},Reals]]];

psi[r_] := r^2/(1+Sqrt[1+r^2]);
check["O01 radial Laplacian gives scalar subharmonic bound",
  FullSimplify[D[psi[r],{r,2}]+D[psi[r],r]/r ==
    (2+r^2)/(1+r^2)^(3/2) <= 2/(1+r^2)^(1/2), r>0]];
check["O02 pointwise negative part paid by Orlicz cost",
  Reduce[r>=0 && 2 Max[0,2r-1]>8 psi[r], r, Reals] === False];
check["O03 orthogonal-component rationalization bound",
  Expand[2 (1+x^2+y^2+b2)-((1+x)^2+y^2+b2)-(x-1)^2-y^2-b2] == 0];
check["O04 small-disk shift bound for radial localization",
  FullSimplify[((r+1/(1+r))^2-r^2)/2 <= 3/2, r>=0]];
bl[l_] := (1-l^2)/2-eta (1-l)^2/(1-eta);
lstar = 2 eta/(1+eta);
check["O05 Gaussian evaluation cost exactly completes the square",
  Together[bl[l]-(1-eta)/(2(1+eta))+
    (1+eta)(l-lstar)^2/(2(1-eta))] == 0];
check["O06 positivity domain for b(l), l strictly between zero and one",
  FullSimplify[Equivalent[bl[l]>0, l>(3 eta-1)/(1+eta)], assEta && 0<l<1]];
check["O07 explicit counterexample to unconditional positivity of b(l)",
  (bl[1/2] /. eta -> 3/4) == -3/8];
check["O08 disk interior and endpoint amplitude tail powers",
  FullSimplify[{Sqrt[d] Exp[eta Log[1/d]/2], d Exp[Log[1/d]/2],
    Exp[-Log[1/d]/16]} == {d^((1-eta)/2),Sqrt[d],d^(1/16)}, assEta && 0<d<1]];
check["O09 global bound balances defect at half-transmission",
  FullSimplify[{a^((1/(1+1/16))/16), a/a^(1/(1+1/16))} ==
    {a^(1/17),a^(1/17)} && Min[1/16, (1-3/4)/(2 (1+3/4))]==1/16,a>0]];

assK = Element[k,Integers] && k>=1;
check["C01 lower-family exact L1 radial moment",
  Integrate[Exp[-u] u^k/Gamma[k+1],{u,0,Infinity},Assumptions->assK] == 1];
check["C02 lower-family gamma mean and variance",
  FullSimplify[{Gamma[k+2]/Gamma[k+1],
    Gamma[k+3]/Gamma[k+1]-(Gamma[k+2]/Gamma[k+1])^2}=={k+1,k+1},assK]];
check["C03 exact angular modulus factor",
  2 Integrate[Cos[theta],{theta,0,Pi/2}]/Pi == 2/Pi];
check["C04 Hilbert occupation from Gaussian and binomial coefficient",
  FullSimplify[Integrate[2 Exp[-2 u] u^(2k),{u,0,Infinity},Assumptions->assK]/
    Gamma[k+1]^2 == Binomial[2k,k]/4^k, assK]];
check["C05 sharp rate on explicit representative scaling",
  FullSimplify[Limit[(ll+ll^(3/4)) Log[1-lambda/ll],ll->Infinity,
    Assumptions->lambda>0] == -lambda,lambda>0]];
check["C06 logarithmic correction negligible on finite-lambda model scaling",
  FullSimplify[Limit[(1/(1-lambda/ll)-1) (ll-Log[1+ll]-cc),ll->Infinity,
    Assumptions->lambda>0 && Element[cc,Reals]] == lambda,lambda>0]];
check["C07 cutoff boundary pointwise profile on representative scaling",
  FullSimplify[Limit[u Log[1+s/u],u->Infinity,Assumptions->Element[s,Reals]]==s,
    Element[s,Reals]]];
check["C08 intermediate monomial two-sided Laplace domination exponents",
  FullSimplify[2p-1>0 && 1-p>0 && 2p(1-Log[p])>1, 1/2<p<1]];
assQ = a>0 && xx>0 && 1<q<2;
check["C09 positive-part primitive with proper Mellin convergence",
  FullSimplify[Integrate[(a b-xx)b^(-q-1),{b,xx/a,Infinity},Assumptions->assQ] ==
    a^q xx^(1-q)/(q(q-1)),assQ]];
shape[q_] := 2^q Gamma[(3-q)/2]/(Sqrt[Pi] Gamma[1-q/2]);
check["C10 beta profile positive in the intermediate range",
  FullSimplify[shape[q]>0 && FunctionExpand[2^q/Beta[1/2,1-q/2]]==shape[q],1<q<2]];
check["C11 intermediate profile endpoint limits from admissible side",
  {Limit[shape[q],q->1,Direction->"FromAbove"],
    Limit[shape[q],q->2,Direction->"FromBelow"]} == {2/Pi,0}];
check["C12 joint loss and cutoff Mellin boundary density prefactor",
  FullSimplify[Limit[Exp[-(1/(1-lambda/u)-1)(u+s)]/(1-lambda/u),
    u->Infinity,Assumptions->lambda>0 && Element[s,Reals]] == Exp[-lambda],
    lambda>0]];
check["C13 moving cutoff Chebyshev bound at representative fixed slope",
  FullSimplify[Limit[(1+c ll)/(ll-Log[1+ll]-1-c ll)^2,ll->Infinity,
    Assumptions->0<c<1] == 0,0<c<1]];

passed = Count[results[[All,2]], True];
Print[passed,"/",Length[results], " exact checks passed."];
If[passed != Length[results], Exit[1]];
