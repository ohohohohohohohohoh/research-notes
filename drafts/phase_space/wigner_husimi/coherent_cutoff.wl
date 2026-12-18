(* Fixed photon cutoff. z is dimensionless, Re[z], Im[z] ~ independent
   N(0,1) for A; the Hilbert measure has E[|z|^2]=1. Fock coefficients
   may be complex. n>=1 is an integer. Real perturbations t tend to 0+.
   Checks concern identities used in the proof. Exit code 1 flags failure. *)
passed = 0; failed = {};
check[name_, result_] := If[TrueQ[result], passed++; Print["PASS  ", name],
  AppendTo[failed, name]; Print["FAIL  ", name, "  ", InputForm[result]]];
Print[$Version];
trunc[n_, w_] := Sum[w^j/j!, {j, 0, n}];
weight[n_] := (2^n - 1)/(n + 1)!;

check["Gaussian angular and radial moments",
  FullSimplify[Integrate[Cos[k theta]^2, {theta, 0, 2 Pi},
    Assumptions -> Element[k, Integers] && k > 0] == Pi, Element[k,Integers] && k>0] &&
  FullSimplify[Integrate[r^(2 k+1) Exp[-r^2/2], {r, 0, Infinity},
    Assumptions -> k >= 0] == 2^k Gamma[k+1], k >= 0]];
check["second variation of the modulus",
  FullSimplify[(D[Sqrt[(b+t x)^2+(t y)^2], {t, 2}] /. t -> 0) == y^2/b,
    b > 0 && Element[{x,y}, Reals]]];
check["coherent linear cancellation (generating exponent)",
  Expand[aa bb/2 + 2(s-aa/2)bb/2 - s bb] === 0];
check["first omitted Fock mode",
  FullSimplify[(2^n-1)(n+1)!/((n+1)!)^2 == weight[n],
    Element[n, Integers] && n >= 1]];

(* Angular integration of the formal square root of E_n(t z) times its
   conjugate leaves only equal powers. v=t^2. *)
deficitLeading[n_] := Module[{sq, amp, mass},
  sq = Normal[Series[Sqrt[trunc[n,w]], {w,0,n+1}]];
  amp = Sum[2^j j! Coefficient[sq,w,j]^2 v^j, {j,0,n+1}];
  mass = trunc[n,v];
  Normal[Series[amp^2 - mass, {v,0,n+1}]]
];
check["projected coherent deficits including lower coefficients (n=1..8)",
  And @@ Table[Expand[deficitLeading[n]-weight[n]v^(n+1)] === 0,{n,1,8}]];
check["truncated exponential derivative and leading coefficient",
  FullSimplify[(n+1)/(n+1)! == 1/n!, Element[n,Integers] && n>=0] &&
  And @@ Table[Expand[D[trunc[n,w],w]-trunc[n,w]+w^n/n!] === 0,{n,1,10}]];
check["negative disk at a simple zero",
  Simplify[ComplexExpand[Abs[(x+I y)(u+I v)]^2-Abs[u+I v]^2] ==
    Expand[(x^2+y^2-1)(u^2+v^2)]]];
check["first two root radii",
  Table[Min[Abs[w /. Solve[trunc[n,w]==0,w]]],{n,1,2}] == {1,Sqrt[2]}];
check["first two logarithmic constants",
  FullSimplify[{weight[1]^(1/2)/2,weight[2]^(1/3)} == {1/(2 Sqrt[2]),2^(-1/3)}]];

check["Fock derivative square under variance four",
  FullSimplify[((n!/(n-j)!)^2/n!) 4^(n-j)(n-j)!/j! ==
    Binomial[n,j]4^(n-j), Element[{n,j},Integers] && 0<=j<=n]];
check["outer Gaussian tail moment",
  FullSimplify[Sum[Binomial[n,j]4^(n-j),{j,0,n}]==5^n,
    Element[n,Integers] && n>=0]];
check["sublogarithmic cutoff suppresses the coherent argument",
  Limit[Sqrt[v] Exp[-v/2],v->Infinity]==0 &&
  Limit[Log[v]/v,v->Infinity]==0];
check["coherent rectangle generating function, degrees 0..5",
  And @@ Flatten[Table[
    Expand[Coefficient[Coefficient[
      Normal[Series[Exp[s x],{s,0,p}]] Normal[Series[Exp[t y],{t,0,q}]]
      Normal[Series[Exp[-s t],{s,0,Min[p,q]}]],s,p],t,q] -
      Sum[(-1)^j x^(p-j)y^(q-j)/(j!(p-j)!(q-j)!),{j,0,Min[p,q]}]] === 0,
    {p,0,5},{q,0,5}]]];
check["Gaussian envelope overlap",
  Expand[-(x^2+y^2)/4-((x-a)^2+y^2)/4+((x-a/2)^2+y^2)/2+a^2/8]===0];
check["oscillatory Gaussian Fourier coefficient",
  FullSimplify[Integrate[Cos[b y]Exp[-y^2/2]/Sqrt[2 Pi],{y,-Infinity,Infinity},
    Assumptions -> Element[b,Reals]] == Exp[-b^2/2],Element[b,Reals]]];
check["logarithmic construction constants",
  FullSimplify[5 Log[2]>3 && 8/8+1/2>1]];

(* Exact global comparison for the two-dimensional cutoff. *)
rice[l_] := (1+l)BesselI[0,l/2]+l BesselI[1,l/2];
hh[2,k_] := (8k^2+4k+1);
hh[1,k_] := 2(2k+1)^2;
wallis[k_] := Binomial[2k,k]/4^k;
jj[2,k_] := 2k; jj[1,k_] := 2k+1;
target[j_] := 2j+1+1/(4(j+1));
ratio[p_,k_] := target[jj[p,k]]/hh[p,k];
check["global Rice squared coefficients through degree 17",
  Module[{vpoly=Normal[Series[rice[l]^2,{l,0,17}]]},
    And @@ Flatten[Table[With[{j=jj[p,k]},
      j! Coefficient[vpoly,l,j] == hh[p,k] wallis[k]^2],{p,{1,2}},{k,0,8}]]]];
check["positive consecutive differences of both Wallis quotients",
  And @@ Table[With[{diff=Factor[((2k+2)/(2k+1))^2 ratio[p,k+1]-ratio[p,k]]},
    Resolve[ForAll[k,k>=0,diff>0],Reals]],{p,{1,2}}]];
check["limits of both Wallis quotients",
  And @@ Table[FullSimplify[Limit[ratio[p,k]/wallis[k]^2,k->Infinity] == Pi/2],
    {p,{1,2}}]];
check["negative disk moment bound and consecutive majorants",
  FullSimplify[Integrate[(1-v)v^j,{v,0,1},Assumptions->j>=1] ==
    1/((j+1)(j+2)),j>=1] &&
  Resolve[ForAll[j,j>=1,0<(j+2)/(2(j+1)(j+3))<1],Reals]];
bzero=Integrate[(1-v)Exp[-v/2],{v,0,1}];
rOne=(4 Exp[-1/2]-2)/(Pi/2-1);
check["single photon and strict global coefficient gap",
  FullSimplify[bzero/(Pi/2-1)==rOne && rOne>2/3]];

(* Finite-dimensional denominator and error certificates. m(f)=1, u is
   the probability outside the vacuum, x,y,z are nonnegative amplitudes. *)
check["second midpoint coefficient",
  FullSimplify[SeriesCoefficient[q[w+b]q[w-b], {b,0,2}] ==
     q[w]q''[w]-q'[w]^2]];
quad = x+y w+z w^2;
check["quadratic curvature polynomial",
  Expand[quad D[quad,{w,2}]-D[quad,w]^2] ==
    Expand[2 x z-y^2-2 y z w-2 z^2 w^2]];
qLower = (2 x z-y^2)^2 + 2 y^2 z^2 + 4 z^4/3;
check["all complex quadratics via the worst constant-term phase",
  Resolve[ForAll[{x,y,z},
    x>=0 && y>=0 && z>=0 && x^2+y^2+2z^2==1,
    100 qLower >= (y^2+2z^2)^3], Reals]];
check["quadratic positivity disk for u<=10^-6",
  Resolve[ForAll[v,0<v<=1/1000,
    Sqrt[1-v^2]-Sqrt[v/2+1/8]>Sqrt[v^2+v]],Reals]];
check["quadratic tail certificate monotonicity and endpoint",
  FullSimplify[D[Exp[-1/(8 Sqrt[v])]/v^3,v]>0,0<v<=10^-6] &&
  FullSimplify[120000 Exp[6-125]10^18<10^-27]];
check["ratio enclosure with a positive denominator margin",
  Resolve[ForAll[{nn,dd,err,num,den},
    err>=0 && nn>=0 && num>=0 && dd>2err &&
    Abs[num-nn]<=3err && Abs[den-dd]<=2err,
    Max[0,nn-3err]/(dd+2err)<=num/den<=(nn+3err)/(dd-2err)], Reals]];
Print["passed=",passed,"; failed=",Length[failed]];
If[failed === {}, Exit[0], Exit[1]];
