(* One bosonic mode, hbar=1, vacuum bath, power transmission 0<eta<1.
   z=x+I y with real x,y; d in (0,1) is the normalized output defect.
   The radial tail variable s is positive. All checks are exact.
   The Hilbert space and integration arguments are in loss_output.tex. *)
ClearAll["Global`*"];
checks = 0;
failed = {};
check[name_, result_] := (checks++;
  If[TrueQ[result], Print["PASS  ", name],
    AppendTo[failed, name]; Print["FAIL  ", name, "  ", InputForm[result]]]);
Print[$Version];

(* Binomial loss acts on t^N by the substitution t -> 1-eta+eta t. *)
pgf = Sum[Binomial[n, j] eta^j (1-eta)^(n-j) t^j, {j, 0, n},
  Assumptions -> Element[n, Integers] && n >= 1 && 0 < eta < 1 && t > 0];
check["binomial photon generator", FullSimplify[
  pgf == (1-eta+eta t)^n, Element[n, Integers] && n >= 1 && 0<eta<1 && t>0]];
(* The generator is polynomial in t, so evaluation also holds at 0 and -1. *)
check["vacuum and parity kernels", {(1-eta+eta t)/.t->0,
  (1-eta+eta t)/.t->-1} == {1-eta,1-2 eta}];
check["integrated absolute parity weights", FullSimplify[
  2 eta Sum[(2 eta-1)^j, {j,0,Infinity}, Assumptions->1/2<eta<1]-1 ==
  (2 eta-1)/(1-eta), 1/2<eta<1]];
leak[n_] := 1-(1-eta)^n;
check["vacuum leakage bound by monotonicity from n=1", FullSimplify[
  leak[1]==eta && D[leak[n],n]>0, 0<eta<1 && n>=1]];
check["output amplitude and centering scale", FullSimplify[
  (Sqrt[(1+d)/p]-1) (Sqrt[(1+d)/p]+1) == (d+1-p)/p, d>0 && 0<p<=1]];

psi[r_] := Sqrt[1+r^2]-1;
check["Orlicz radial Laplacian", FullSimplify[
  D[psi[r], {r,2}]+D[psi[r],r]/r == (2+r^2)/(1+r^2)^(3/2), r>0]];
check["scalar subharmonic comparison", FullSimplify[
  (2+r^2)/(1+r^2)^(3/2)/(2 Sqrt[2]) <= 1/Sqrt[2(1+r^2)], r>=0]];
check["orthogonal component denominator", FullSimplify[
  2 (1+x^2+y^2+b^2)-((1+x)^2+y^2+b^2) == (x-1)^2+y^2+b^2]];
check["Orlicz dilation", FullSimplify[psi[c r]<=c^2 psi[r],
  c>=1 && r>=0]];
check["negative part paid by Orlicz norm", Resolve[ForAll[r, r>=0,
  2 Max[0,2r-1]<=8 psi[r]], Reals]];
check["tail Cauchy-Schwarz factor", FullSimplify[psi[r](psi[r]+2)==r^2,r>=0]];
check["Bargmann evaluation norm", FullSimplify[
  Sum[b^(2j)/j!,{j,0,Infinity}]==Exp[b^2], b>=0]];

cost[l_] := (1-l^2)/2-eta(1-l)^2/(1-eta);
opt = l /. First[Solve[D[cost[l],l]==0,l]];
check["Gaussian dilation optimum", FullSimplify[
  opt == 2 eta/(1+eta) && 0<opt<1 && D[cost[l],{l,2}]<0 &&
  cost[opt]==(1-eta)/(2(1+eta)),0<eta<1]];
check["exact Gaussian density comparison", FullSimplify[
  -r^2/2+eta(1-l)^2 r^2/(1-eta) == -(l r)^2/2-cost[l] r^2,0<eta<1]];
check["two dimensional dilation Jacobian", Det[D[{l x,l y},{{x,y}}]]==l^2];
check["Gaussian endpoint tail", FullSimplify[
  Integrate[r Exp[-r^2/2],{r,s/2,Infinity},Assumptions->s>0]==Exp[-s^2/8],s>0]];
check["growing disk powers", FullSimplify[
  {Sqrt[d] Exp[eta Log[1/d]/2], d Exp[Log[1/d]/2], Exp[-Log[1/d]/16]} ==
  {d^((1-eta)/2), Sqrt[d], d^(1/16)}, 0<eta<1 && 0<d<1]];

(* Qubit example from the two-mode isometry:
   output = |0+eps sqrt[eta] 1><...|+(1-eta)eps^2|0><0|.
   W_{|1>} / W_0 = x^2+y^2-1. *)
qubit = 1+2 eps Sqrt[eta] x+eps^2(eta(x^2+y^2-1)+1-eta);
check["qubit Wigner square and sign", FullSimplify[
  qubit==(1+eps Sqrt[eta] x)^2+eps^2 eta y^2+eps^2(1-2eta) &&
  (qubit /. {x->-1/(eps Sqrt[eta]),y->0})==eps^2(1-2eta),
  eps>0 && 0<eta<1]];
check["qubit Wigner mass", FullSimplify[
  Integrate[qubit Exp[-(x^2+y^2)/2]/(2 Pi),{x,-Infinity,Infinity},
    {y,-Infinity,Infinity},Assumptions->eps>0 && 0<eta<1]==1+eps^2,
  eps>0 && 0<eta<1]];
check["uniform threshold exponent", Min[1/16,cost[opt]/.eta->3/4]==1/16 &&
  FullSimplify[{(b^(16/17))^(1/16),b/b^(16/17)}=={b^(1/17),b^(1/17)},b>0]];
Print[checks-Length[failed], "/", checks, " checks passed."];
If[failed =!= {},Exit[1]];
