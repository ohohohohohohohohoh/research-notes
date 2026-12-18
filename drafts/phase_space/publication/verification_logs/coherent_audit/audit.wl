(* Independent checks for coherent_uniform.tex and coherent_multimode.tex.
   hbar = 1. Coordinates, radii and parameters are dimensionless.
   Symbols in each test are real unless explicitly complexified. *)
$HistoryLength = 0;
Print[$Version];
checks = {};
SetAttributes[verify, HoldRest];
verify[label_, statement_, assumptions_: True] := Module[{result},
  result = FullSimplify[statement, Assumptions -> assumptions];
  AppendTo[checks, TrueQ[result]];
  Print[label, ": ", ToString[result, InputForm]]
];
radialDelta[f_, u_] := 2 D[f, u] + 2 u D[f, {u, 2}];
lap[f_, x_, y_] := D[f, {x, 2}] + D[f, {y, 2}];

(* Source-independent calculations of the Jensen weights and energy. *)
verify["A01 slice probability",
  Integrate[Exp[-u] u^(m - 1)/Gamma[m], {u, 0, Infinity}, Assumptions -> m > 0] == 1,
  m > 0];
verify["A02 Gamma radial moment",
  Integrate[(2 u)^n Exp[-u] u^(m - 1)/Gamma[m], {u, 0, Infinity},
    Assumptions -> m > 0 && n >= 0] == 2^n Gamma[m + n]/Gamma[m], m > 0 && n >= 0];
verify["A03 Gamma survival derivative",
  D[Gamma[m, u]/Gamma[m], u] == -Exp[-u] u^(m - 1)/Gamma[m], m > 0 && u > 0];
verify["A04 Gamma survival at zero",
  Limit[Gamma[m, u]/Gamma[m], u -> 0, Direction -> "FromAbove",
    Assumptions -> m > 0 && Element[m, Integers]] == 1, m > 0 && Element[m, Integers]];
verify["A05 Jensen potential derivative and radial Laplacian",
  With[{du = -Gamma[m, u]/(4 Pi u Gamma[m])},
    2 du + 2 u D[du, u] == Exp[-u] u^(m - 1)/(2 Pi Gamma[m])], m > 0 && u > 0];
verify["A06 origin flux",
  With[{du = -Gamma[m, u]/(4 Pi u Gamma[m])},
    2 Pi (2 u) du == -Gamma[m, u]/Gamma[m]], m > 0 && u > 0];
verify["A07 one-mode exponential integral kernel",
  radialDelta[ExpIntegralE[1, u]/(4 Pi), u] == Exp[-u]/(2 Pi), u > 0];
verify["A08 Jensen disk energy per monomial",
  n^2 Integrate[r^(2 n - 1) Log[s/r], {r, 0, s},
    Assumptions -> s > 0 && n > 0] == s^(2 n)/4, s > 0 && n > 0];
verify["A09 one-mode full Jensen derivative energy",
  n 2^(n - 2) Integrate[Exp[-u] u^(n - 1), {u, 0, Infinity}, Assumptions -> n > 0]
    == 2^(n - 2) Gamma[n + 1], n > 0];
verify["A10 Fock disk moment boundary integrand",
  D[-r^(2 n) Exp[-r^2], r] == 2 r^(2 n + 1) Exp[-r^2] - 2 n r^(2 n - 1) Exp[-r^2],
  n > 0 && r > 0];
verify["A11 total degree factor covers Fock disk norm",
  Reduce[n >= 2 && 2^(n - 2) < 1, n, Reals] === False];

(* Curvature, canonical cutoff and the scalar Green bound. *)
verify["A12 component logarithmic curvature",
  radialDelta[-u - v + (j - 1) Log[u + v], u] == -2 + 2 (j - 1) v/(u + v)^2,
  u > 0 && v >= 0 && j >= 0];
verify["A13 1/(4 u) curvature estimate",
  1/(4 u) - v/(u + v)^2 == (u - v)^2/(4 u (u + v)^2), u > 0 && v >= 0];
sigma[v_] := 10 v^3 - 15 v^4 + 6 v^5;
verify["A14 cutoff C2 matching data",
  {sigma[0], sigma[1], sigma'[0], sigma'[1], sigma''[0], sigma''[1]} == {0, 1, 0, 0, 0, 0}];
verify["A15 first derivative range by exact real elimination",
  Reduce[0 <= v <= 1 && (sigma'[v] < 0 || sigma'[v] > 2), v, Reals] === False];
verify["A16 second derivative range by exact real elimination",
  Reduce[0 <= v <= 1 && Abs[sigma''[v]] > 15, v, Reals] === False];
verify["A17 radial cutoff product curvature",
  With[{du = sigma'[r/s - 1]/s, ddu = sigma''[r/s - 1]/s^2, e = sigma[r/s - 1]},
    -e^2 (2 ddu/e - 2 du^2/e^2 + 2 du/(r e)) == 2 du^2 - 2 e (ddu + du/r)],
  s > 0 && s < r < 2 s];
verify["A18 one-mode and multimode curvature constants",
  22 + 42/s^2 <= 33 && 4 (5/2 + 42/s^2) <= 52, s >= 2];
verify["A19 central log singularity translation integral",
  2 Integrate[Log[(4 r)/t], {t, 0, 4 r}, Assumptions -> r > 0] == 8 r, r > 0];
verify["A20 small/intermediate/large scalar bounds and outer constants",
  4 Pi < 45 && 4 Pi + 32 < 45 && 8 + 8/3 < 45 &&
    33*45/(2 Pi) < 237 && 52*45/(2 Pi) < 373];
verify["A21 lower bound for modulus difference in far t range",
  Sqrt[1 + t^2] > 4 r \[Implies] Abs[t] > 3 r, r >= 1 && Element[t, Reals]];
verify["A22 Green rescaling identity",
  1 + 2 w/(1 + I t) == (1 + I t + 2 w)/(1 + I t), Element[t, Reals]];
verify["A23 circle radius and squared angular speed",
  With[{x = -Cos[q]^2, y = -Sin[q] Cos[q]},
    (x + 1/2)^2 + y^2 == 1/4 && D[x, q]^2 + D[y, q]^2 == 1], Element[q, Reals]];
verify["A24 value plane smooth Laplacians",
  lap[Sqrt[1 + x^2 + y^2] - 1, x, y] == (2 + x^2 + y^2)/(1 + x^2 + y^2)^(3/2) &&
  lap[Sqrt[(1 + x)^2 + y^2], x, y] == 1/Sqrt[(1 + x)^2 + y^2],
  Element[{x, y}, Reals] && (1 + x)^2 + y^2 > 0];
verify["A25 subharmonic Laplacian comparison via separate positive bounds",
  (x + 1)^2 + y^2 <= 2 (1 + x^2 + y^2) && 2 + x^2 + y^2 <= 2 (1 + x^2 + y^2),
  Element[{x, y}, Reals]];

(* Gaussian localization and coherent cross term. *)
verify["A26 Gamma exponential moment",
  Integrate[Exp[-u/2] u^(m - 1)/Gamma[m], {u, 0, Infinity}, Assumptions -> m > 0]
    == 2^m, m > 0];
verify["A27 moving radius exponents",
  With[{r2 = Log[1/d]/8},
    Sqrt[d] Exp[2 r2] == d^(1/4) && Exp[-r2/16] == d^(1/128) &&
    Exp[-r2/32] == d^(1/256) && d Exp[r2/2] == d^(15/16)], 0 < d < 1];
verify["A28 pure-state projection distance eigenvalues in overlap span",
  With[{p = {{1, 0}, {0, 0}}, v = {Sqrt[t], Sqrt[1 - t]}},
    CharacteristicPolynomial[p - Outer[Times, v, v], y] == y^2 - (1 - t)], 0 <= t <= 1];
verify["A29 Wigner coherent cross envelope and phase",
  With[{a = a1 + I a2, b = b1 + I b2, z = x + I y},
    With[{v = Conjugate[z] a - Conjugate[b] a + Conjugate[b] z -
              (a Conjugate[a] + b Conjugate[b] + z Conjugate[z])/2},
      ComplexExpand[Re[v]] == -ComplexExpand[(z - a - b) Conjugate[z - a - b]]/2 &&
      ComplexExpand[Im[v] - Im[(Conjugate[b] - Conjugate[a]) z - Conjugate[b] a]] == 0]],
  Element[{a1, a2, b1, b2, x, y}, Reals]];
verify["A30 single photon parity coefficient",
  (D[Exp[q w] (z - w), w] /. w -> 0 /. q -> Conjugate[z]) == (z Conjugate[z] - 1),
  Element[z, Complexes]];
verify["A31 photon amplitude norm and negative integral",
  Integrate[r^2 Exp[-r^2/2], {r, 0, Infinity}]^2 == Pi/2 &&
    2 Integrate[(1 - r^2) Exp[-r^2/2] r, {r, 0, 1}] == 4 Exp[-1/2] - 2];
verify["A32 exact lower-bound ratio and normalized defect",
  With[{pairs = m t + m (m - 1) t^2/2, debt = (1 + m t)^2 - (1 + m t^2)},
    debt == 2 pairs && (4 pairs/Pi)/debt == 2/Pi && debt/(1 + m t)^2 > 0], m >= 1 && t > 0];
verify["A33 absolute cosine mean", Integrate[Abs[Cos[q]], {q, 0, Pi}]/Pi == 2/Pi];
verify["A34 Gaussian interference damping",
  Integrate[Exp[-x^2/2] Cos[q x]/Sqrt[2 Pi], {x, -Infinity, Infinity},
    Assumptions -> Element[q, Reals]] == Exp[-q^2/2], Element[q, Reals]];
verify["A35 single photon comparison", (4 Exp[-1/2] - 2)/(Pi/2 - 1) > 2/Pi];

(* Exact outward rational comparisons and a single Green singularity. *)
atanPair[q_] := {Sum[(-1)^j/((2 j + 1) q^(2 j + 1)), {j, 0, 23}],
  Sum[(-1)^j/((2 j + 1) q^(2 j + 1)), {j, 0, 22}]};
{al, ah} = atanPair[5];
{bl, bh} = atanPair[239];
{pl, ph} = {16 al - 4 bh, 16 ah - 4 bl};
el = Sum[(-1)^j/(2^j j!), {j, 0, 19}];
eh = el + 1/(2^20 20!);
{rl, rh} = {(4 el - 2)/(ph/2 - 1), (4 eh - 2)/(pl/2 - 1)};
verify["A36 outward interval comparisons using rational arithmetic",
  63661977/10^8 < 2/ph < 2/pl < 63661978/10^8 &&
  74654/10^5 < rl < rh < 74655/10^5 && rl - 2/pl > 1099/10000];
verify["A37 odd reciprocal-square sum from the zeta evaluation",
  (1 - 1/4) Zeta[2] == Pi^2/8];
verify["A38 exact critical-value data",
  With[{p = -8 z^2 (z - 1)^2},
    (p /. z -> 0) == 0 && (D[p, z] /. z -> 0) == 0 &&
    (p /. z -> 1/2) == -1/2 && (D[p, z] /. z -> 1/2) == 0 &&
    (D[p, {z, 2}] /. z -> 1/2) != 0]];
verify["A39 physical and projective defect conversions",
  (a^2 - m)/a^2 == ((a^2 - m)/m)/(1 + (a^2 - m)/m) &&
  Equivalent[def <= delta, def/(1 + def) <= delta/(1 + delta)],
  a > 0 && m > 0 && a^2 >= m && def >= 0 && delta > 0];
verify["A40 parity coordinate Jacobian per mode",
  With[{xy = {x, y}, coords = {Sqrt[2] x, -Sqrt[2] y}},
    Abs[Det[Table[D[coords[[i]], xy[[j]]], {i, 1, 2}, {j, 1, 2}]]] == 2]];
verify["A41 signed flux jumps for the truncated Green annulus",
  With[{flux = 2 Pi r D[Log[a/r], r]},
    (flux /. r -> rho) - 0 == -2 Pi && 0 - (flux /. r -> a) == 2 Pi],
  0 < rho < a < 1/2];

Print["Passed ", Count[checks, True], "/", Length[checks]];
If[And @@ checks, Exit[0], Exit[1]];
