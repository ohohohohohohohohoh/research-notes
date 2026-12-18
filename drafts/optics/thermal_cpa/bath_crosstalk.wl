(* Petersen thermal CPA with a modified internal differential-bath coupler.
   Run with wolframscript -file bath_crosstalk.wl. All quantities are per
   independent optical mode. The thermal mean mu is positive.

   alpha in [0,1] is the differential bath-to-device field transmission.
   chi=(1-alpha)/2 is the off-diagonal field coefficient in the two edge
   channels. The reflected branch has field magnitude eta=Sqrt[1-alpha^2].
   t=1-alpha^2=eta^2=4 chi (1-chi) is the removed power fraction. The
   reflected branch is lossless, with no extra bath restoring that coupling.
   An orthogonal mixing of equally populated thermal inputs alone has no effect.

   The contraction b= B k with symmetric internal coupler k can be embedded
   into a real, reciprocal, passive scattering network. The full network
   matrix has blocks Sqrt[I-b b^T], b, b^T, -Sqrt[I-b^T b]. Its orthogonality
   follows by the singular-value decomposition of b. A change of b changes
   the reflection block consistently with conservation of power. *)

Clear["Global`*"];
$Assumptions = Element[{t, alpha, eta, chi, mu, theta}, Reals] &&
  0 <= t <= 1 && 0 <= alpha <= 1 && 0 <= eta <= 1 &&
  0 <= chi <= 1/2 && mu > 0;

results = {};
check[label_, actual_, expected_] := Module[{passed = SameQ[actual, expected]},
  AppendTo[results, passed];
  Print[If[passed, "PASS  ", "FAIL  "], label, " = ", actual];
];

(* Vertex labels in formulas are 0 through 4 and 0' through 4'. Indices
   1 through 5 here are outer vertices, and 6 through 10 are inner vertices. *)
identity = IdentityMatrix[10];
uniform = ConstantArray[1/Sqrt[10], 10];
outerEdges = Table[{j, Mod[j, 5] + 1}, {j, 1, 5}];
spokes = Table[{j, j + 5}, {j, 1, 5}];
innerEdges = Table[{j + 5, Mod[j + 1, 5] + 6}, {j, 1, 5}];
edges = Join[outerEdges, spokes, innerEdges];
edgeColumn[edge_, sign_] :=
  (UnitVector[10, edge[[1]]] + sign UnitVector[10, edge[[2]]])/Sqrt[6];
edgePosition[orientedEdges_, edge_] := First[FirstPosition[orientedEdges, edge]];

makeModel[orientedEdges_, secondEdge_, sign_] := Module[
  {b, v, direction, original, differentialCoupler, modified},
  b = Transpose[edgeColumn[#, sign] & /@ orientedEdges];
  v = (UnitVector[15, edgePosition[orientedEdges, {1, 2}]] -
       UnitVector[15, edgePosition[orientedEdges, secondEdge]])/Sqrt[2];
  direction = b.v;
  original = b.Transpose[b];
  differentialCoupler = IdentityMatrix[15] - (1 - alpha) Outer[Times, v, v];
  modified = FullSimplify[
    b.differentialCoupler.Transpose[differentialCoupler].Transpose[b]];
  <|"Base" -> original, "Direction" -> direction,
    "Modified" -> FullSimplify[original - t Outer[Times, direction, direction]],
    "RankOneResidual" -> FullSimplify[
      modified - original + (1 - alpha^2) Outer[Times, direction, direction]]|>
];

allPairs = Subsets[Range[10], {2}];
pgfDeterminant[matrix_, ports_, z_] := Det[
  IdentityMatrix[Length[ports]] + mu matrix[[ports, ports]].DiagonalMatrix[1 - z]];
noClickDeterminant[matrix_, ports_] :=
  pgfDeterminant[matrix, ports, ConstantArray[0, Length[ports]]];
triangleProduct[matrix_, {i_, j_, k_}] := matrix[[i, j]] matrix[[j, k]] matrix[[k, i]];

Do[
  (* Order 2 uses outer edges 0->1 and 3->2. Order 3 uses the disjoint
     induced matching 0->1 and 2'->4'. *)
  orientedEdges = If[leakageOrder == 2,
    Replace[edges, {3, 4} -> {4, 3}, {1}], edges];
  secondEdge = If[leakageOrder == 2, {4, 3}, {8, 10}];
  positive = makeModel[orientedEdges, secondEdge, 1];
  negative = makeModel[orientedEdges, secondEdge, -1];
  ePlus = positive["Modified"];
  eMinus = negative["Modified"];
  label = "order " <> ToString[leakageOrder] <> "  ";

  check[label <> "bath congruence residuals",
    Max[Abs[Flatten[{positive["RankOneResidual"], negative["RankOneResidual"]}]]], 0];
  check[label <> "CPA and dark uniform mode",
    FullSimplify[{ePlus.uniform - uniform, eMinus.uniform}],
    ConstantArray[0, {2, 10}]];
  check[label <> "unperturbed minus maximum eigenvalue", Max[Eigenvalues[negative["Base"]]], 5/6];
  check[label <> "minus maximum eigenspace directions surviving all t",
    Length[NullSpace[Join[5 identity/6 - negative["Base"], {negative["Direction"]}]]], 3];
  check[label <> "all one-port photon-counting PGFs match",
    And @@ Table[FullSimplify[pgfDeterminant[ePlus, {i}, {z1}] -
        pgfDeterminant[eMinus, {i}, {z1}]] === 0, {i, 10}], True];
  offDiagonalRows = Join[ePlus - DiagonalMatrix[Diagonal[ePlus]],
    eMinus - DiagonalMatrix[Diagonal[eMinus]]];
  check[label <> "off-diagonal absolute row sums are at most 3/4",
    FullSimplify[And @@ (Total[Abs[#]] <= 3/4 & /@ offDiagonalRows)], True];

  pairDifferences = Select[Table[
      {pair, Expand[ePlus[[pair[[1]], pair[[2]]]]^2 - eMinus[[pair[[1]], pair[[2]]]]^2]},
      {pair, allPairs}], Last[#] =!= 0 &];
  check[label <> "nonzero pair magnitude-square differences", pairDifferences,
    If[leakageOrder == 2, {{{2, 3}, t/18}}, {}]];
  mismatchedPairPgfs = Select[allPairs,
    Factor[pgfDeterminant[ePlus, #, {z1, z2}] - pgfDeterminant[eMinus, #, {z1, z2}]] =!= 0 &];
  check[label <> "all mismatched two-port photon-counting PGFs", mismatchedPairPgfs,
    If[leakageOrder == 2, {{2, 3}}, {}]];

  If[leakageOrder == 2,
    trigger = {2, 3};
    check[label <> "covariance difference",
      Expand[mu^2 (ePlus[[2, 3]]^2 - eMinus[[2, 3]]^2)], mu^2 t/18];
    check[label <> "all-click probability difference numerator",
      Factor[noClickDeterminant[eMinus, trigger] - noClickDeterminant[ePlus, trigger]], mu^2 t/18],
    trigger = {1, 5, 10};
    check[label <> "third factorial cumulant difference",
      Factor[2 mu^3 (triangleProduct[ePlus, trigger] - triangleProduct[eMinus, trigger])], mu^3 t/108];
    check[label <> "all-click probability difference numerator",
      Factor[noClickDeterminant[ePlus, trigger] - noClickDeterminant[eMinus, trigger]], mu^3 t/108]
  ],
  {leakageOrder, {2, 3}}];

check["field-to-power relation in edge basis",
  Factor[(1 - alpha^2 /. alpha -> 1 - 2 chi) - 4 chi (1 - chi)], 0];
check["field-to-power relation in reflected branch",
  FullSimplify[(1 - alpha^2 /. alpha -> Sqrt[1 - eta^2]) - eta^2], 0];

portRotation = identity;
portRotation[[1, 1]] = portRotation[[2, 2]] = Cos[theta];
portRotation[[1, 2]] = Sin[theta];
portRotation[[2, 1]] = -Sin[theta];
rotatedDifference = mu (portRotation.(positive["Base"] - negative["Base"]).Transpose[portRotation])[[1, 1]];
check["adjacent external-port rotation yields single-port mean leakage",
  FullSimplify[rotatedDifference - mu Sin[2 theta]/3], 0];

(* At mu=0.1 the shared diagonal leaves a zero first log-PGF term. The
   off-diagonal absolute row sums are at most 3/4 and each scalar PGF
   factor has coefficient norm at most 1/5. The second log-PGF term is
   at most 1/450. The remaining geometric bound sums all orders m>=3. *)
secondOrderNormBound = (1/18) (1/5)^2;
tailNormBound = 2 10 (3/20)^3/(3 (1 - 3/20));
logNormBound = secondOrderNormBound + tailNormBound;
fiveModeTvBound = 5/2 (Exp[logNormBound] - 1);
check["log-PGF coefficient norm bound", logNormBound, 439/15300];
check["five fixed-port PNR modes cannot attain error 1/3",
  FullSimplify[fiveModeTvBound < 1/3], True];
coherentError[m_] := (1 + 1/10)^(-m)/2;
check["coherent uniform-mode measurement first attains error 1/3 at five modes",
  coherentError[5] <= 1/3 && coherentError[4] > 1/3, True];
Print["Five-mode TV upper bound: ", N[fiveModeTvBound, 8]];

Exit[If[And @@ results, 0, 1]];
