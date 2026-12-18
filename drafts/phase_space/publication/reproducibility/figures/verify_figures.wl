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

(* Fig. 3 finite-defect centered monomial h(z) = (z/Sqrt[2 U])^(2k) checks *)
(* Setting a = Log[s/2] <= 0 (0 < s <= 2) and b = Log[U] >= Log[2] (U >= 2), (s/(2 U))^k < s/2 iff k (a - b) < a. *)
check["Fig. 3 monomial centering on (0,2]", Resolve[
  ForAll[{a, b, k}, a <= 0 && b >= Log[2] && k >= 2, k (a - b) < a], Reals]];
check["Fig. 3 monomial centering peak at s=2k", FullSimplify[
  (D[Exp[-s/2] (s/(2 U))^k, s] /. s -> 2 k) == 0 &&
  (Exp[-s/2] (s/(2 U))^k /. s -> 2 k) == (k/(E U))^k, U > 0 && k > 0]];
check["Fig. 3 monomial centering upper bound < 1 for k/U<=1.3, k>=2",
  N[Exp[-1] + (13/(10 E))^2, 20] < 1];
check["Fig. 3 monomial angular negative-part derivative > 0", FullSimplify[
  D[(Sqrt[4 w^2 - 1] - ArcCos[1/(2 w)])/Pi, w] == Sqrt[4 w^2 - 1]/(Pi w), w > 1/2]];
check["Fig. 3 Lemma S1 quadratic margin identity", FullSimplify[
  4 ((2 k)!/(2 U)^(2 k)) (4^k (k!)^2/(2 k)!) == 4 (k!/U^k)^2, U > 0 && Element[k, PositiveIntegers]]];

(* Independent high-precision exact-Laguerre check against fig3_finite_monomials.csv at U=30 *)
scriptDir = If[StringLength[$InputFileName] > 0, DirectoryName[ExpandFileName[$InputFileName]], Directory[]];
csvPath = SelectFirst[{
  FileNameJoin[{scriptDir, "data", "fig3_finite_monomials.csv"}],
  FileNameJoin[{"reproducibility", "figures", "data", "fig3_finite_monomials.csv"}]
}, FileExistsQ, ""];
check["Fig. 3 finite monomials CSV exists", StringLength[csvPath] > 0];
If[StringLength[csvPath] > 0,
  rows = Import[csvPath, "CSV"];
  hdr = First[rows];
  dataRows = Rest[rows];
  idx[col_] := First[FirstPosition[hdr, col]];
  exactRatio[Uval_, kval_] := Module[{beta2, u, am1, d, nval},
    beta2 = (2 kval)!/(2 Uval)^(2 kval);
    am1 = NIntegrate[
      Exp[-u] ((2/Pi) (1 + (u/Uval)^kval) EllipticE[4 (u/Uval)^kval/(1 + (u/Uval)^kval)^2] - 1),
      {u, 0, Uval, Uval + 60, Infinity}, WorkingPrecision -> 35, AccuracyGoal -> 20, PrecisionGoal -> 10];
    d = (2 am1 + am1^2 - beta2)/(1 + beta2);
    nval = NIntegrate[
      With[{ww = (u/Uval)^kval, bbg = 1 + beta2 LaguerreL[2 kval, 2 u]},
        With[{rr = bbg/(2 ww)},
          2 Exp[-u] Piecewise[{{0, rr >= 1}, {-bbg, rr <= -1}},
            2 ww (Sqrt[1 - rr^2] - rr ArcCos[rr])/Pi]]],
      {u, 0, Uval 2^(-1/kval), Uval, Uval + 60, Infinity},
      WorkingPrecision -> 35, AccuracyGoal -> 20, PrecisionGoal -> 10]/(1 + beta2);
    {N[d, 20], N[nval/d, 20]}
  ];
  Do[
    With[{sel = Select[dataRows, #[[idx["U"]]] == 30 && #[[idx["k"]]] == kk &]},
      check["Fig. 3 CSV row exists for U=30, k=" <> ToString[kk], Length[sel] == 1];
      If[Length[sel] == 1,
        With[{row = First[sel], ex = exactRatio[30, kk]},
          check["Fig. 3 exact Laguerre N/D enclosed for U=30, k=" <> ToString[kk],
            row[[idx["ratio_lo"]]] <= ex[[2]] <= row[[idx["ratio_hi"]]]];
        ]
      ]
    ],
    {kk, {10, 19, 29}}
  ];
];

Print["Passed ", checks-Length[failures], "/", checks, " scalar checks."];
If[failures =!= {}, Exit[1]];
