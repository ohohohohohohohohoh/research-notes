(* All x, y, s are real and dimensionless, with hbar=1 and z=x+i y.
   a>0 is a real coherent amplitude, t>0 its relative weight, eta is
   power transmissivity, and epsilon>0 is the Fock perturbation weight. *)
ClearAll["Global`*"];
failures = {};
checks = 0;
check[name_, expression_] := (checks++; If[TrueQ[expression], Print["PASS ", name],
  AppendTo[failures, name]; Print["FAIL ", name, ": ", InputForm[expression]]]);
Print[$Version];

g[x_] := Exp[-x^2/2]/Sqrt[2 Pi];
polynomial[z_] := 1 - epsilon z^2/Sqrt[2];
fockWigner = Sum[(-1)^j Abs[D[polynomial[z], {z, j}] /. z -> x+I y]^2/j!, {j, 0, 2}];
check["Fig. 1 exact Fock perturbation polynomial", FullSimplify[
  fockWigner == 1-Sqrt[2] epsilon (x^2-y^2)+epsilon^2 LaguerreL[2, x^2+y^2],
  Element[{x,y}, Reals] && epsilon>0]];
check["Fig. 1 local displayed cut is positive on [-3,3]", Resolve[
  ForAll[x, -3<=x<=3, (1-(3/50)x^2/Sqrt[2])^2+(3/50)^2(1-2x^2)>0], Reals]];
check["Fig. 1 cat midpoint is negative at y=pi/a", FullSimplify[
  (1+(7/200)^2) Exp[-(26/5)^2/2] - 2 (7/200) < 0]];

check["Fig. 2 coherent cross term has a Gaussian envelope at the midpoint", FullSimplify[
  g[x] Exp[-a^2/2+a x]==g[x-a], Element[x, Reals] && a>0]];
check["Fig. 2 pure-loss marginal Gaussian square completion", FullSimplify[
  (x-a)^2+(s-Sqrt[eta] x)^2/(1-eta) == (s-Sqrt[eta]a)^2+
  (x-(a (1-eta)+Sqrt[eta]s))^2/(1-eta), Element[{s,x}, Reals] && a>0 && 0<eta<1]];
characteristic = Integrate[g[y] Exp[I a y], {y,-Infinity,Infinity},
  Assumptions -> Element[a, Reals]];
check["Fig. 2 Gaussian characteristic gives wrapped Fourier coefficients", characteristic == Exp[-a^2/2]];
check["Fig. 2 output cat trace equals input trace", FullSimplify[
  1+t^2+2 t Exp[-(1-eta) a^2/2] (characteristic /. a->Sqrt[eta]a) ==
  1+t^2+2 t Exp[-a^2/2], a>0 && t>0 && 0<=eta<=1]];
check["Fig. 2 absorbed Gaussian tilt for the Husimi overlap", FullSimplify[
  g[s+a] t Exp[-a^2/2+a (s+a)] == t g[s], Element[s, Reals] && a>0 && t>0]];
check["Fig. 2 uniform-phase Husimi elliptic-integral parameter", FullSimplify[
  1+r^2+2r Cos[angle] == (1+r)^2(1-4r Sin[angle/2]^2/(1+r)^2),
  r>=0 && Element[angle, Reals]]];
check["Fig. 2 Husimi small-amplitude angular coefficients",
  Table[Binomial[1/2,j]^2,{j,1,3}] == {1/4,1/64,1/256}];
check["Fig. 2 Hilbert overlap removed in scaled input defect", Expand[
  (1+t (1-overlap))^2-(1+t^2+2 t v)-t(2(1-overlap)-2v+t((1-overlap)^2-1))] == 0];
check["Fig. 2 scaled input defect decreases with overlap", FullSimplify[
  D[2(1-overlap)-2v+t((1-overlap)^2-1),overlap]<0, 0<=overlap<=1 && t>0]];
check["Fig. 2 threshold has one minimum", FullSimplify[
  {(D[Cosh[b s-l],s]/.s->l/b)==0,D[Cosh[b s-l],{s,2}]>0},
  Element[{s,l}, Reals] && b>0] == {True,True}];
uniformNeg = FullSimplify[Integrate[-h-Cos[angle],{angle,Pi-ArcCos[h],Pi+ArcCos[h]},
  Assumptions -> 0<h<1]/(2Pi), 0<h<1];
check["Fig. 2 angular negative-part formula", FullSimplify[
  uniformNeg==(Sqrt[1-h^2]-h ArcCos[h])/Pi, 0<h<1]];
check["Fig. 2 phase average decreases with threshold", FullSimplify[D[uniformNeg,h]<=0, 0<h<1]];
check["Fig. 2 tail harmonic geometric bound", (n^2>=1+3(n-1)/.n->1) &&
  FullSimplify[Factor[n^2-1-3(n-1)]>=0, n>=2]];
check["Fig. 2 asymptotic separation exceeds Gaussian width", Limit[
  l^(3/4)/Sqrt[2(l+l^(3/4))], l->Infinity] == Infinity];
check["Fig. 2 coherence reaches the crossover at fixed lambda", FullSimplify[
  Limit[Exp[-lambda (l+l^(3/4))/(l-Log[2])],l->Infinity,
   Assumptions->lambda>=0]==Exp[-lambda], lambda>=0]];

profile[q_] := 2^q Gamma[(3-q)/2]/(Sqrt[Pi] Gamma[1-q/2]);
check["Fig. 3 beta expression", FullSimplify[
  FunctionExpand[profile[q]-2^q/Beta[1/2,1-q/2]]==0, 1<q<2]];
check["Fig. 3 two lower-bound endpoint limits", {
  Limit[profile[q],q->2,Direction->"FromBelow"],
  Limit[profile[q],q->1,Direction->"FromAbove"]}=={0,2/Pi}];
logProfile[q_] := q Log[2]+LogGamma[(3-q)/2]-Log[Pi]/2-LogGamma[1-q/2];
check["Fig. 3 log profile is stationary at the full-recovery end", FullSimplify[
  FunctionExpand[D[logProfile[q],q]/.q->1] == 0]];
check["Fig. 3 log-profile curvature is ordered trigamma difference", FullSimplify[
  D[logProfile[q],{q,2}]==(PolyGamma[1,(3-q)/2]-PolyGamma[1,1-q/2])/4, 1<q<2]];
(* Trigamma is strictly decreasing on x>0 by its positive-term reciprocal square series. *)
check["Fig. 3 trigamma series comparison", FullSimplify[
  1/(n+(3-q)/2)^2<1/(n+1-q/2)^2, 1<q<2 && Element[n, Integers] && n>=0]];

Print["Passed ", checks-Length[failures], "/", checks, " scalar checks."];
If[failures =!= {}, Exit[1]];
