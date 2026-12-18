(* Check the fixed-port photon-counting bound for any finite brightness. *)

checks = {};
record[label_, result_, expected_] := Module[{passed = SameQ[result, expected]},
  AppendTo[checks, passed];
  Print[label, ": ", result, If[passed, " [PASS]", " [FAIL]"]]
];

(* r is the mean single-port occupation; z is a count-generating variable. *)
u[z_] := r (1 - z)/(1 + r (1 - z));
geometricParameter = r/(1 + r);
geometricSeries = geometricParameter -
  (1 - geometricParameter) geometricParameter z/(1 - geometricParameter z);
record["u equals its geometric generating function",
  Together[u[z] - geometricSeries], 0];

absoluteSum = FullSimplify[
  probability + (1 - probability) Sum[probability^k, {k, 1, Infinity}],
  Assumptions -> 0 < probability < 1
];
record["Absolute coefficient sum", absoluteSum, 2 probability];
record["Absolute coefficient sum below 2 for every finite r > 0",
  FullSimplify[(absoluteSum /. probability -> geometricParameter) < 2,
    Assumptions -> Element[r, Reals] && r > 0],
  True];

(* Verify a generic matrix entry of the PGF denominator factorization. *)
record["PGF factorization entry residual",
  Together[((1 + r (1 - z)) identityEntry + beta adjacencyEntry r (1 - z))/
    (1 + r (1 - z)) - (identityEntry + beta adjacencyEntry u[z])],
  0];
record["Log-ratio Taylor coefficients through order 9",
  Table[SeriesCoefficient[Log[1 - x] - Log[1 + x], {x, 0, k}] +
    If[OddQ[k], 2/k, 0], {k, 1, 9}],
  ConstantArray[0, 9]];

(* The LPS family has d=6, normalized bulk bound Sqrt[5]/3, and
   girth at least 2 Log[5,q] with N < q^3. *)
betaValue = 1/64;
bulkBound = Sqrt[5]/3;
alpha = 2 betaValue;
emissivityGap = FullSimplify[1 - (1 + betaValue bulkBound)/(1 + betaValue)];
rate = FullSimplify[-1 - 2 Log[5, alpha]/3];
record["Conservative emissivity gap", emissivityGap, (3 - Sqrt[5])/195];
record["Rate is positive", FullSimplify[rate > 0], True];
record["Girth-to-rate residual",
  FullSimplify[n alpha^(2 Log[5, n]/3) - n^(-rate), Assumptions -> n > 1],
  0];
Print["Numerical sample exponent: ", N[rate, 10]];

(* Contrast against a phase-calibrated coherent projection of the uniform mode. *)
record["Intensity Bhattacharyya overlap residual",
  FullSimplify[
    2 Sqrt[eta^2 (1 - beta)/(1 + beta)]/(eta + eta (1 - beta)/(1 + beta)) -
      Sqrt[1 - beta^2],
    Assumptions -> eta > 0 && 0 < beta < 1],
  0];

(* PetersenGraph gives a 10-port instance with odd girth 5. *)
normalizedAdjacency = Normal[AdjacencyMatrix[PetersenGraph[]]]/3;
identity = IdentityMatrix[Length[normalizedAdjacency]];
ePlus = (identity + betaValue normalizedAdjacency)/(1 + betaValue);
eMinus = (identity - betaValue normalizedAdjacency)/(1 + betaValue);
record["Petersen emissivity spectra",
  Reverse[Sort[#]] & /@ {Eigenvalues[ePlus], Eigenvalues[eMinus]},
  {
    Join[{1}, ConstantArray[193/195, 5], ConstantArray[38/39, 4]],
    Join[ConstantArray[194/195, 4], ConstantArray[191/195, 5], {63/65}]
  }];
record["Petersen all principal minors through fourth order agree",
  And @@ Table[Det[ePlus[[subset, subset]]] === Det[eMinus[[subset, subset]]],
    {subset, Subsets[Range[Length[identity]], {1, 4}]}],
  True];
record["Petersen trace-moment differences through fifth order",
  Table[Tr[MatrixPower[ePlus, k] - MatrixPower[eMinus, k]], {k, 1, 5}],
  {0, 0, 0, 0, 80/(81 65^5)}];

Exit[If[And @@ checks, 0, 1]];
