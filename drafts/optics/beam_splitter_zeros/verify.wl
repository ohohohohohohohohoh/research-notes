(* Lossless two-mode beam splitter. a,b are ordered output occupations;
   input occupations are n and a+b-n. All occupations are nonnegative
   integers, a+b >= n, 0 < T < 1, and r = T/(1-T). All are dimensionless.
   In the rational case r=p/q with positive coprime p,q. *)
ClearAll["Global`*"];
check[label_, actual_, expected_] := If[SameQ[actual, expected],
  Print[label, " = ", InputForm[actual]],
  Print["FAILED ", label, ": ", InputForm[actual], " != ", InputForm[expected]]; Exit[1]
];
Print["Kernel: ", $Version];

(* Back-propagating the measured Fock state gives a coefficient proportional
   to [z^n](1+p z)^a (1-q z)^b. Changing the scale of z does not affect zeros.
   Falling factorials implement the binomials as polynomials in a,b. *)
choosePoly[x_, k_Integer] := Product[x - i, {i, 0, k-1}]/k!;
poly[n_Integer, a_, b_, p_, q_] := Sum[
  choosePoly[a, k] choosePoly[b, n-k] p^k (-q)^(n-k), {k, 0, n}];
cubic = Expand[6 poly[3, a, b, p, q]];
reduced = d (d+q) (d+2 q) - p (p+q) (3 d - 2 (p-q)) a;
check["cubic reduction residual", Expand[cubic - (reduced /. d -> p a-q b)], 0];

(* Integer divisor certificate. h=3d-2(p-q), so that h divides the
   constant term below whenever the cubic reduction vanishes. *)
numerator = 27 d (d+q) (d+2 q);
constant = Factor[numerator /. d -> 2 (p-q)/3];
check["divisor constant residual", Expand[constant - 4 (p-q) (2 p+q) (p+2 q)], 0];
check["remainder, general p/q",
  Factor[PolynomialRemainder[numerator, 3 d-2 (p-q), d] - constant], 0];
(* For p=q=1 the denominator can vanish; there are infinitely many
   diagonal zeros as well as off-diagonal ones. *)
check["balanced diagonal", Factor[cubic /. {p -> 1, q -> 1, b -> a}], 0];

pairFromDivisor[h_Integer, pp_Integer, qq_Integer] := Module[
  {diff = (h+2 (pp-qq))/3, outA, outB},
  outA = diff (diff+qq) (diff+2 qq)/(pp (pp+qq) h);
  outB = (pp outA-diff)/qq;
  {outA, outB}
];
physicalQ[pair_] := VectorQ[pair, IntegerQ] && Min[pair] >= 0 && Total[pair] >= 3;
base = constant /. {p -> 3, q -> 1};
check["3:1 divisor constant", base, 280];
signedDivisors = Join[-Divisors[base], Divisors[base]];
check["number of signed divisors", Length[signedDivisors], 32];
physical = Sort[Select[pairFromDivisor[#, 3, 1]& /@ signedDivisors, physicalQ]];
check["complete 3:1 output list", physical, {{1,11},{3,1},{11,55},{70,162}}];
check["residuals in original generating function",
  (Coefficient[(1+3 z)^#[[1]] (1-z)^#[[2]], z, 3]& /@ physical), {0,0,0,0}];

(* Independently propagate |3,a+b-3> forward: up to a nonzero factor
   the coefficient of the first output mode is [x^a](sqrt(3)x-1)^3
   (x+sqrt(3))^(a+b-3). Only four binomial terms are needed. *)
forward[a_Integer, b_Integer] := Sum[
  If[0 <= a-i <= a+b-3,
    Binomial[3,i] Sqrt[3]^i (-1)^(3-i) Binomial[a+b-3,a-i] Sqrt[3]^(b-3+i), 0],
  {i,0,3}];
check["direct forward Fock residuals", (Simplify[forward @@ #]& /@ physical), {0,0,0,0}];

(* For irrational algebraic r, a conjugate s != r yields another curve.
   For degree n both curves have distinct leading directions at infinity
   (ra-b)^n/n! and (sa-b)^n/n!. Bezout's theorem bounds the intersection
   by n^2 points. The n(n+1)/2 pairs with a+b<n are common nonphysical
   points, leaving at most n(n-1)/2 physical zeros. This is a general
   mathematical argument. Below we check the degree-three ingredients. *)
top = Coefficient[Expand[poly[3, t a, t b, r, 1]], t, 3];
check["cubic leading form residual", Expand[6 top-(r a-b)^3], 0];
check["distinct leading directions resultant residual",
  Expand[Resultant[(r-b)^3, (s-b)^3, b] - (r-s)^9], 0];
unphysical = Select[Tuples[Range[0,2],2], Total[#] < 3&];
check["unphysical common zeros", (Expand[poly[3, #[[1]], #[[2]], r, 1]]& /@ unphysical),
  ConstantArray[0,6]];

(* Equality in the bound occurs for T=(5 +/- sqrt(5))/10. Prove
   completeness a second way by solving the rational coefficient equations
   after reduction modulo the irreducible quadratic. No finite search box. *)
minimal = r^2-3 r+1;
transmissions = (5+{-1,1} Sqrt[5])/10;
check["irrational transmissions, minimal polynomial residuals",
  (FullSimplify[minimal /. r -> #/(1-#)]& /@ transmissions), {0,0}];
goldenPairs = {{2,4},{4,2},{8,8}};
goldenAmplitudes = (Factor[poly[3, #[[1]], #[[2]], r, 1]]& /@ goldenPairs);
Print["Three amplitude polynomials: ", ToString[goldenAmplitudes, InputForm]];
check["irrational example, exact remainders",
  (PolynomialRemainder[#, minimal, r]& /@ goldenAmplitudes), {0,0,0}];
remainder = PolynomialRemainder[6 poly[3, a, b, r, 1], minimal, r];
equations = (# == 0& /@ CoefficientList[remainder, r]);
allGolden = Sort[{a,b} /. Solve[equations, {a,b}, Reals]];
check["complete real intersections for the quadratic example", allGolden,
  Sort[Join[unphysical, goldenPairs]]];
