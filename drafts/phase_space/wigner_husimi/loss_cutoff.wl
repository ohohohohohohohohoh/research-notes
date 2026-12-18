(* Single optical mode, hbar=1, vacuum environmental mode. eta is power
   transmissivity. The two real coordinates of gamma are independent N(0,1).
   d>0 is an input defect, t>0 a small amplitude, and k a positive integer.
   This script checks scalar identities. Compactness and uniform estimates
   are proved in loss_cutoff.tex. *)
ClearAll["Global`*"];
failures = {};
count = 0;
check[label_, test_] := (count++; If[TrueQ[test], Print["PASS ", label],
    AppendTo[failures, label]; Print["FAIL ", label, "  ", InputForm[test]]]);

gaussianMGF = Integrate[Exp[-x^2/2 + a x]/Sqrt[2 Pi], {x, -Infinity, Infinity},
    Assumptions -> Element[a, Reals]];
check["vacuum Gaussian generating function", gaussianMGF == Exp[a^2/2]];
(* The kernel conditional on the output is also Gaussian, by reversibility. *)
check["beam splitter joint Gaussian is reversible", FullSimplify[
  x^2 + (y - Sqrt[eta] x)^2/(1-eta) ==
  y^2 + (x - Sqrt[eta] y)^2/(1-eta), 0 < eta < 1]];
check["analytic noise moments cancel in generating function", FullSimplify[
  Exp[a^2 (1-eta)/2] Exp[(I a)^2 (1-eta)/2] == 1]];
check["vacuum to Fock coherence", FullSimplify[
  D[Exp[s Sqrt[eta] z], {s, n}] /. s -> 0, 
  Assumptions -> 0 < eta <= 1 && Element[n, Integers] && n >= 1] ==
  FullSimplify[(Sqrt[eta] z)^n, 0 < eta <= 1 && Element[n, Integers] && n >= 1]];
check["two-dimensional change of Gaussian density", FullSimplify[
  (Exp[-r^2/(2 eta)]/eta)/Exp[-r^2/2] ==
  Exp[-(1/eta-1) r^2/2]/eta, r >= 0 && eta > 0]];
psi[r_] := Sqrt[1+r^2]-1;
check["subharmonic radial test", FullSimplify[
  D[psi[r],{r,2}]+D[psi[r],r]/r == (2+r^2)/(1+r^2)^(3/2), r>0]];
check["comparable Gaussian on the small disk", FullSimplify[
  ((r+1/(1+r))^2-r^2)/2 <= 3/2, r >= 0]];
check["normalized and centered defects", Factor[
  ((1+x)^2/(1+v)-1) (1+v) - (2x+x^2-v)] == 0];
check["logarithmic error in crossover exponent", FullSimplify[
  Limit[(1/(1-lam/ell)-1) (ell-b Log[ell]), ell->Infinity,
    Assumptions->lam>=0 && Element[b, Reals]] == lam,
    lam>=0 && Element[b, Reals]]];

check["radial exponential law", FullSimplify[
  (r Exp[-r^2/2] /. r -> Sqrt[2 u]) D[Sqrt[2 u],u] == Exp[-u], u>0]];
radialIntegral = Integrate[u^k Exp[-u], {u,0,Infinity},
  Assumptions->Element[k,Integers] && k>=1];
check["L1 monomial normalization", FullSimplify[radialIntegral == k!,
  Element[k,Integers] && k>=1]];
check["squared Hilbert norm", FullSimplify[
  (2 k)!/(4^k (k!)^2) == Binomial[2 k,k]/4^k, Element[k,Integers] && k>=1]];
check["tilted radial mean and variance", FullSimplify[
  {(k+1)!/k!, (k+2)!/k! - ((k+1)!/k!)^2} == {k+1,k+1},
  Element[k,Integers] && k>=1]];
check["angular absolute interference", Integrate[Abs[Cos[th]],{th,0,2 Pi}]/(2 Pi) == 2/Pi];
check["photon cutoff and loss exponent", FullSimplify[
  Limit[(ell+ell^(3/4)) Log[1-lam/ell],ell->Infinity, Assumptions->lam>0] == -lam,
  lam>0]];
check["radial concentration margin", Limit[
  (ell^(3/4) - 3 (ell+ell^(3/4))^(2/3) - Log[ell+ell^(3/4)])/ell^(3/4),
   ell->Infinity] == 1];
check["Orlicz radial scaling", FullSimplify[
  psi[q r] <= q^2 psi[r], r>=0 && q>=1]];
check["gamma cutoff variance bound at a linear gap", FullSimplify[
  Limit[(1+b ell)/(ell-Log[1+ell]-cc-1-b ell)^2,ell->Infinity,
    Assumptions->0<b<1 && Element[cc,Reals]]==0,
    0<b<1 && Element[cc,Reals]]];
check["intermediate monomial boundary profile", FullSimplify[
  Limit[p u Log[1+s/u],u->Infinity,Assumptions->1/2<p<1 && Element[s,Reals]]
  == p s, 1/2<p<1 && Element[s,Reals]]];
check["intermediate diagonal exponent", FullSimplify[
  2 p (1-Log[p])>1, 1/2<p<1]];
check["absolute projection representation", Integrate[Abs[Cos[th]],{th,0,Pi}]/2==1];
check["positive part Mellin integral", FullSimplify[
  Integrate[(a r-b) r^(-q-1),{r,b/a,Infinity},
   Assumptions->a>0 && b>0 && 1<q<2] == a^q b^(1-q)/(q (q-1)),
   a>0 && b>0 && 1<q<2]];
angularMellin = 2 Integrate[Cos[th]^(1-q),{th,0,Pi/2},Assumptions->1<q<2];
check["angular Mellin / beta identity", FullSimplify[
  FunctionExpand[angularMellin-Beta[1/2,1-q/2]]==0, 1<q<2]];
profile[q_] := 2^q Gamma[(3-q)/2]/(Sqrt[Pi] Gamma[1-q/2]);
check["intermediate profile at its two ends",
  {Limit[profile[q],q->1,Direction->"FromAbove"],
   Limit[profile[q],q->2,Direction->"FromBelow"]}=={2/Pi,0}];
Print["Passed ",count-Length[failures],"/",count," scalar checks."];
If[failures =!= {}, Exit[1]];
