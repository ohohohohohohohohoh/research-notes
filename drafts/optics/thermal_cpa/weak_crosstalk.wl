(* Verify the geometric and odd-cycle witnesses for weak coherent crosstalk. *)

checks = {};
record[label_, result_, expected_] := Module[{passed = SameQ[result, expected]},
  AppendTo[checks, passed];
  Print[label, ": ", result, If[passed, " [PASS]", " [FAIL]"]]
];

(* One temporal mode. The two edge ports have mean mu a and coherence ±mu b. *)
physical = Element[{a, b, mu, theta, phase, shift}, Reals] &&
  mu > 0 && 0 < b < a && Abs[shift] < a;
covariance[sign_] := mu {{a, sign b}, {sign b, a}};
mixer = {{Cos[theta], Exp[I phase] Sin[theta]},
  {-Exp[-I phase] Sin[theta], Cos[theta]}};
record["Calibrated beamsplitter unitarity residual",
  FullSimplify[mixer.ConjugateTranspose[mixer] - IdentityMatrix[2],
    Assumptions -> physical], ConstantArray[0, {2, 2}]];
record["Detected-port mean difference after mixing",
  FullSimplify[Diagonal[mixer.(covariance[1] - covariance[-1]).
      ConjugateTranspose[mixer]], Assumptions -> physical],
  {2 b mu Cos[phase] Sin[2 theta], -2 b mu Cos[phase] Sin[2 theta]}];

(* A single-port thermal count law is geometric on 0, 1, ... . *)
geometricProbability[mean_, n_] := (mean/(1 + mean))^n/(1 + mean);
record["Single-port photon-count PGF coefficient residuals",
  FullSimplify[Table[SeriesCoefficient[1/(1 + mean (1 - z)), {z, 0, n}] -
      geometricProbability[mean, n], {n, 0, 5}], Assumptions -> mean > 0],
  ConstantArray[0, 6]];
affinity[plus_, minus_] := 1/(Sqrt[(1 + plus) (1 + minus)] - Sqrt[plus minus]);
record["Thermal geometric root-affinity sum residual",
  FullSimplify[
    Sum[Sqrt[geometricProbability[plus, n] geometricProbability[minus, n]],
      {n, 0, Infinity}] - affinity[plus, minus],
    Assumptions -> plus > 0 && minus > 0], 0];

(* Rationalizing both roots makes the joint limit mu -> 0, shift -> 0 regular. *)
affinityDenominator = Sqrt[(1 + mu a)^2 - mu^2 shift^2] -
  mu Sqrt[a^2 - shift^2];
rationalized = 1/(a + Sqrt[a^2 - shift^2]) -
  mu/(1 + mu a + Sqrt[(1 + mu a)^2 - mu^2 shift^2]);
record["Uniform geometric-affinity rationalization residual",
  FullSimplify[affinityDenominator - 1 - mu shift^2 rationalized,
    Assumptions -> physical], 0];
record["Shift-to-angle Hellinger curvature residual",
  FullSimplify[(rationalized /. shift -> 0) (2 b Cos[phase])^2 -
    2 mu b^2 Cos[phase]^2/(mu a (1 + mu a)), Assumptions -> physical], 0];

(* Derivatives of the bivariate count PGF give the normally ordered Wick moments. *)
countPGF[sign_] := 1/Det[IdentityMatrix[2] +
  covariance[sign].DiagonalMatrix[{1 - z1, 1 - z2}]];
localWick[sign_] := FullSimplify[
  {D[countPGF[sign], z1], D[countPGF[sign], {z1, 2}],
    D[countPGF[sign], z1, z2]} /. {z1 -> 1, z2 -> 1},
  Assumptions -> physical];
record["Wick local moments {mean, factorial second, cross}",
  Table[localWick[sign], {sign, {1, -1}}],
  ConstantArray[{a mu, 2 a^2 mu^2, (a^2 + b^2) mu^2}, 2]];
record["Local total-count second moment residual",
  FullSimplify[Table[2 Total[localWick[sign]] -
    (2 a mu + (6 a^2 + 2 b^2) mu^2), {sign, {1, -1}}],
    Assumptions -> physical], {0, 0}];

(* A Petersen edge can be mixed while a disjoint shortest odd cycle is observed. *)
petersen = Normal[AdjacencyMatrix[PetersenGraph[]]];
vertices = Range[Length[petersen]];
fiveCycleQ[rs_] := Total /@ petersen[[rs, rs]] === ConstantArray[2, 5];
ring = SelectFirst[Subsets[vertices, {5}],
  fiveCycleQ[#] && fiveCycleQ[Complement[vertices, #]] &];
otherRing = Complement[vertices, ring];
mixedEdge = otherRing[[First[Position[petersen[[otherRing, otherRing]], 1, {2}]]]];
record["Petersen contains two vertex-disjoint pentagons and no triangles",
  {fiveCycleQ[ring], fiveCycleQ[otherRing], Tr[MatrixPower[petersen, 3]]},
  {True, True, 0}];
record["Mixed edge is present and disjoint from the measured pentagon",
  {Extract[petersen, mixedEdge], Intersection[mixedEdge, ring]}, {1, {}}];
Print["Measured pentagon vertices: ", ring, "; mixed edge: ", mixedEdge];

permanent[m_] := Total[
  (Times @@ MapIndexed[m[[First[#2], #1]] &, #]) & /@
    Permutations[Range[Length[m]]]];
ringCovariance[sign_] := a IdentityMatrix[5] + sign b petersen[[ring, ring]];
record["Petersen all-click leading coefficient difference",
  Factor[permanent[ringCovariance[1]] - permanent[ringCovariance[-1]]],
  4 b^5];

(* A common rotation of the disjoint edge does not change the pentagon marginal. *)
realMixer = mixer /. phase -> 0;
petersenMixer = IdentityMatrix[Length[petersen]];
petersenMixer[[mixedEdge, mixedEdge]] = realMixer;
record["Petersen marginalized covariance is unchanged for both signs",
  Table[
    With[{cov = a IdentityMatrix[Length[petersen]] + sign b petersen},
      FullSimplify[(petersenMixer.cov.Transpose[petersenMixer])[[ring, ring]] -
        cov[[ring, ring]], Assumptions -> physical]],
    {sign, {1, -1}}], ConstantArray[0, {2, 5, 5}]];

(* If the all-click probabilities are mu^5 c+ and mu^5 c- to leading
   order, their Bernoulli Hellinger distance squared starts at order mu^5. *)
leadingClickAffinity = mu^5 Sqrt[clickPlus clickMinus] +
  Sqrt[(1 - mu^5 clickPlus) (1 - mu^5 clickMinus)];
record["Petersen Bernoulli Hellinger leading coefficient residual",
  FullSimplify[SeriesCoefficient[1 - leadingClickAffinity, {mu, 0, 5}] -
    (Sqrt[clickPlus] - Sqrt[clickMinus])^2/2,
    Assumptions -> clickPlus > 0 && clickMinus > 0], 0];
record["Crosstalk power-to-angle ratio at zero", Limit[Sin[theta]^2/theta^2,
  theta -> 0], 1];

Exit[If[And @@ checks, 0, 1]];
