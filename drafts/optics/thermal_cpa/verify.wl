(* Run with wolframscript -file verify.wl. All checks use exact arithmetic.
   The single-edge thermal mean mu is nonnegative. For the geometric sums
   in the interior, the occupation probability p satisfies 0 < p < 1.
   The LPS spectral and girth estimates are inputs from the graph theorem.
   This script checks their algebraic consequences. *)

ClearAll["Global`*"];

check[label_, statement_] := If[
  TrueQ[statement],
  Print["PASS  ", label],
  Print["FAIL  ", label, "  result: ", ToString[statement, InputForm]];
  Exit[1]
];
report[label_, value_] := Print[label, " = ", ToString[value, InputForm]];
zeroMatrixQ[matrix_] := And @@ Map[
  TrueQ[FullSimplify[# == 0]] &,
  DeleteDuplicates[Flatten[matrix]]
];

(* The Petersen graph as the Kneser graph on the 2-subsets of 1,...,5. *)
vertices = Subsets[Range[5], {2}];
vertexCount = Length[vertices];
vertexIndices = Range[vertexCount];
edges = Select[Subsets[vertexIndices, {2}], Function[edge,
  Intersection @@ vertices[[edge]] === {}
]];
edgeCount = Length[edges];
degree = 3;
idVertex = IdentityMatrix[vertexCount];
idEdge = IdentityMatrix[edgeCount];
adjacency = Normal[SparseArray[
  Thread[Join[edges, Reverse /@ edges] -> 1],
  {vertexCount, vertexCount}
]];
neighbors = Map[Flatten[Position[#, 1]] &, adjacency];
emissivity[sign_] := (idVertex + sign adjacency/degree)/2;
ePlus = emissivity[1];
eMinus = emissivity[-1];
uniform = ConstantArray[1/Sqrt[vertexCount], vertexCount];

check["Petersen order, size, and degree",
  {vertexCount, edgeCount} === {10, 15} &&
  Length /@ neighbors === ConstantArray[degree, vertexCount]
];
check["Petersen adjacency spectrum",
  KeySort[Counts[Eigenvalues[adjacency]]] === <|-2 -> 4, 1 -> 5, 3 -> 1|>
];
plusSpectrum = Sort[Tally[Eigenvalues[ePlus]]];
minusSpectrum = Sort[Tally[Eigenvalues[eMinus]]];
check["emissivity spectra",
  plusSpectrum === {{1/6, 4}, {2/3, 5}, {1, 1}} &&
  minusSpectrum === {{0, 1}, {1/3, 5}, {5/6, 4}}
];
check["uniform mode has emissivities 1 and 0",
  ePlus.uniform === uniform && eMinus.uniform === 0 uniform
];
report["Petersen emissivity spectra (eigenvalue, multiplicity)",
  {plusSpectrum, minusSpectrum}
];

gaugeExistsQ[ports_] := Module[
  {plusBlock = ePlus[[ports, ports]], minusBlock = eMinus[[ports, ports]]},
  AnyTrue[Tuples[{1, -1}, Length[ports]], Function[signs,
    With[{phase = DiagonalMatrix[signs]},
      phase.plusBlock.phase === minusBlock
    ]
  ]]
];
smallPortSets = Subsets[vertexIndices, {1, 4}];
check["every nonempty set of up to four ports has a diagonal sign gauge",
  Length[smallPortSets] == 385 && AllTrue[smallPortSets, gaugeExistsQ]
];

(* Enumerate each simple cycle once, fixing its smallest vertex and orientation. *)
cyclesFrom[path_] := Module[
  {first = First[path], current = Last[path], closed, nextVertices},
  closed = If[Length[path] >= 3 && MemberQ[neighbors[[current]], first] &&
    path[[2]] < current, {path}, {}];
  nextVertices = Complement[Select[neighbors[[current]], # > first &], path];
  Join[closed, Catenate[cyclesFrom[Append[path, #]] & /@ nextVertices]]
];
simpleCycles = Catenate[cyclesFrom /@ (List /@ vertexIndices)];
oddCycles = Select[simpleCycles, OddQ[Length[#]] &];
oddCycleCounts = KeySort[Counts[Length /@ oddCycles]];
check["simple odd-cycle counts", oddCycleCounts === <|5 -> 12, 9 -> 20|>];
report["Petersen simple odd-cycle counts", oddCycleCounts];

traceDifferences = Table[
  Tr[MatrixPower[ePlus, order] - MatrixPower[eMinus, order]],
  {order, 1, 5}
];
check["trace power differences through order five",
  traceDifferences === {0, 0, 0, 0, 5/162}
];
report["trace power differences (orders 1 through 5)", traceDifferences];

(* A fixed orientation of edge e=(u,v) gives column (u + sign v)/sqrt(2d). *)
edgeIncidence[sign_] := Transpose[Map[Function[edge,
  (idVertex[[First[edge]]] + sign idVertex[[Last[edge]]])/Sqrt[2 degree]
], edges]];
adjacencyEigenvalues = {3, 1, -2};
adjacencyProjector[eigenvalue_] := Dot @@ Map[
  (adjacency - # idVertex)/(eigenvalue - #) &,
  DeleteCases[adjacencyEigenvalues, eigenvalue]
];
scatteringEigenvalue[sign_, eigenvalue_] := Sqrt[(1 - sign eigenvalue/degree)/2];
spectralMatrix[weight_] := Total[Map[
  weight[#] adjacencyProjector[#] &,
  adjacencyEigenvalues
]];

Do[
  edgeMatrix = edgeIncidence[sign];
  scatter = spectralMatrix[scatteringEigenvalue[sign, #] &];
  inverse = spectralMatrix[1/(1 + scatteringEigenvalue[sign, #]) &];
  complement = idEdge - Transpose[edgeMatrix].inverse.edgeMatrix;
  dilation = ArrayFlatten[{{scatter, edgeMatrix}, {Transpose[edgeMatrix], -complement}}];
  check["incidence identity for sign " <> ToString[sign],
    edgeMatrix.Transpose[edgeMatrix] === emissivity[sign]
  ];
  check["symmetric scattering defect equals emissivity for sign " <> ToString[sign],
    scatter === Transpose[scatter] &&
    zeroMatrixQ[idVertex - scatter.Transpose[scatter] - emissivity[sign]]
  ];
  check["one-frequency orthogonal dilation for sign " <> ToString[sign],
    zeroMatrixQ[dilation.Transpose[dilation] - IdentityMatrix[vertexCount + edgeCount]]
  ],
  {sign, {1, -1}}
];

(* All-click probability from inclusion-exclusion on no-click probabilities.
   For a thermal marginal with covariance mu E[U], no-click is
   1/det(I + mu E[U]); the empty marginal contributes 1. *)
pentagon = First[Select[oddCycles, Length[#] == 5 &]];
check["the tested Petersen pentagon is chordless",
  Total[adjacency[[pentagon, pentagon]], 2] === 10
];
allClickSeries[matrix_, ports_, order_] := 1 + Total[Map[Function[subset,
  (-1)^Length[subset] Normal[Series[
    1/Det[IdentityMatrix[Length[subset]] + mu matrix[[subset, subset]]],
    {mu, 0, order}
  ]]
], Rest[Subsets[ports]]]];
pentagonCoefficients = Table[
  Table[Coefficient[allClick, mu, order], {order, 0, 5}],
  {allClick, Expand[allClickSeries[#, pentagon, 5]] & /@ {ePlus, eMinus}}
];
check["pentagon all-click coefficients through order four vanish",
  AllTrue[pentagonCoefficients, Most[#] === ConstantArray[0, 5] &]
];
pentagonLeading = Last /@ pentagonCoefficients;
check["both leading all-click coefficients are positive, and differ by 4 / 6^5",
  AllTrue[pentagonLeading, Positive] &&
  First[pentagonLeading] - Last[pentagonLeading] === 4/6^5
];
report["pentagon all-click leading coefficients (+, -)", pentagonLeading];

(* A single thermal mode has geometric photon number. At mu = 0 its
   limiting law is point mass at zero. Its probability generating function
   at 1+t is 1/(1-mu t) near t = 0. *)
geometricSum = Assuming[
  0 < p < 1 && 0 <= z <= 1,
  FullSimplify[Sum[(1 - p) (p z)^number, {number, 0, Infinity}]]
];
check["single thermal mode probability generating function",
  TrueQ[FullSimplify[
    geometricSum == (1 - p)/(1 - p z), 0 < p < 1 && 0 <= z <= 1
  ]]
];
check["thermal generating function with p = mu/(1+mu)",
  TrueQ[FullSimplify[
    ((1 - p)/(1 - p z) /. {p -> mu/(1 + mu), z -> 1 + t}) == 1/(1 - mu t),
    mu >= 0 && Element[t, Reals] && 1 - mu t > 0
  ]]
];
factorialCumulants = Table[
  Expand[order! SeriesCoefficient[-Log[1 - mu t], {t, 0, order}]],
  {order, 1, 5}
];
check["single-mode factorial cumulants through order five",
  factorialCumulants === Table[(order - 1)! mu^order, {order, 1, 5}]
];
ordinaryCumulants = Table[
  Expand[order! SeriesCoefficient[-Log[1 - mu (Exp[t] - 1)], {t, 0, order}]],
  {order, 1, 5}
];
check["ordinary and factorial cumulants agree under the Stirling transform",
  ordinaryCumulants === Table[Sum[
    StirlingS2[order, index] factorialCumulants[[index]], {index, 1, order}
  ], {order, 1, 5}]
];
fifthFactorialDifference = factorialCumulants[[5]] traceDifferences[[5]];
check["total photon number fifth factorial cumulant difference",
  fifthFactorialDifference === 20 mu^5/27
];
report["total photon number fifth factorial cumulant difference", fifthFactorialDifference];

(* Photons in the uniform mode have geometric mean mu for + and zero for -.
   Declaring + on any click gives error (1+mu)^(-M)/2 at equal priors.
   The local lower bound follows from TV_product <= M TV_single. *)
occupation[mean_] := mean/(1 + mean);
uniformModeShots[mean_] := Ceiling[Log[3/2]/Log[1 + mean]];
uniformThresholdQ[mean_, shots_] := (1 + mean)^(shots - 1) < 3/2 <= (1 + mean)^shots;
finiteMean = 1/10;
finiteOccupation = occupation[finiteMean];
finiteTvBound = Total[KeyValueMap[#2 finiteOccupation^#1 &, oddCycleCounts]];
localShots = Ceiling[1/(3 finiteTvBound)];
coherentShots = uniformModeShots[finiteMean];
check["one third TV is necessary for equal-prior error at most one third",
  TrueQ[FullSimplify[
    Equivalent[(1 - tv)/2 <= 1/3, tv >= 1/3], 0 <= tv <= 1
  ]]
];
check["Petersen occupation, union bound, and shot bounds",
  finiteOccupation === 1/11 &&
  finiteTvBound === 175712/2357947691 &&
  localShots === 4474 &&
  coherentShots === 5 && uniformThresholdQ[finiteMean, coherentShots]
];
report["finite-graph local TV bound", finiteTvBound];
report["Petersen local shot lower bound and coherent shot upper bound",
  {localShots, coherentShots}
];

(* For nonbipartite LPS with graph parameter 5, import d = 6,
   |lambda_nontrivial| <= 2 sqrt(5), g >= 2 log_5(q), N = q(q^2-1)/2.
   In a d-regular graph the count of length-l cycles is at most
   N d (d-1)^(l-1)/(2 l) by counting oriented rooted nonbacktracking walks.
   Replacing 1/l by 1/g and extending the sum gives
   N d/[2(d-1) g] ((d-1)p)^g/[1-(d-1)p] for (d-1)p < 1. *)
lpsDegree = 6;
lpsMean = 1/124;
lpsOccupation = occupation[lpsMean];
lpsRatio = (lpsDegree - 1) lpsOccupation;
lpsGap = 1/2 - (2 Sqrt[5])/(2 lpsDegree);
lpsTvCoefficient = lpsDegree/(2 (lpsDegree - 1) (1 - lpsRatio));
lpsOrder[q_] := q (q^2 - 1)/2;
lpsGirthLowerBound[q_] := 2 Log[q]/Log[5];
lpsCoherentShots = uniformModeShots[lpsMean];
check["LPS nontrivial emissivity gap is strictly positive",
  lpsGap === 1/2 - Sqrt[5]/6 && TrueQ[FullSimplify[lpsGap > 0]]
];
check["fixed illumination gives a 1/25 ratio and coefficient 5/8",
  lpsOccupation === 1/125 && lpsRatio === 1/25 && lpsTvCoefficient === 5/8
];
check["LPS union-bound exponential is decreasing and equals q^(-4) at the girth bound",
  TrueQ[FullSimplify[D[lpsRatio^g, g] < 0, Element[g, Reals]]] &&
  TrueQ[FullSimplify[lpsRatio^lpsGirthLowerBound[q] == q^-4, q > 1]]
];
check["LPS conversion of N q^(-4) to a constant times N^(-1/3)",
  TrueQ[FullSimplify[lpsOrder[q]^(4/3) q^-4 < 2^(-4/3), q > 1]]
];
check["LPS constant coherent shot upper bound",
  lpsCoherentShots === 51 && uniformThresholdQ[lpsMean, lpsCoherentShots]
];
report["LPS gap, TV coefficient before N q^(-4)/g, and coherent shots",
  {lpsGap, lpsTvCoefficient, lpsCoherentShots}
];

(* Bounded phase errors on the uniform combiner, not on the device.
   For every undirected edge, |theta_i-theta_j| <= 2 eps <= Pi.
   Averaging its cosine bounds the dark-mode emissivity by Sin[eps]^2. *)
check["edge-phase leakage bound identity",
  FullSimplify[(1 - Cos[2 eps])/2 == Sin[eps]^2, Element[eps, Reals]]
];
fiveShotError = ((1 + Cos[Pi/36]^2/10)^-5 + 1 -
  (1 + Sin[Pi/36]^2/10)^-5)/2;
check["five shots suffice for five-degree phase errors",
  TrueQ[FullSimplify[fiveShotError < 1/3]]
];
report["five-shot upper bound with five-degree phase errors", N[fiveShotError, 12]];

Print["All exact checks passed."];
Exit[0];
