(* Exact five-shot bounds for direct photon counting after a partial combiner.
   Run with wolframscript -file threshold_bound.wl.
   All comparisons with 1/3 use rational arithmetic. Displayed angles are in radians.
   The two centered gauge-invariant Gaussian states have covariances
   C_+/- = (I +/- A/3)/20, where A is Petersen adjacency. Each shot is an
   independent temporal mode, with equal prior probabilities for the two states.
   The real orthogonal combiner rotates e_1 and b = (e_2 + ... + e_10)/3 by theta,
   acts as identity on their orthogonal complement, and has first row
   Cos[theta] e_1 + Sin[theta] b. Use the real parameter t = Tan[theta/2].
*)

ClearAll["Global`*"];

check[label_, statement_] := If[TrueQ[statement],
  Print["PASS  ", label],
  Print["FAIL  ", label, "  result: ", InputForm[statement]];
  Exit[1]
];

adjacency = Normal[AdjacencyMatrix[PetersenGraph[]]];
portCount = Length[adjacency];
ports = Range[portCount];
identity = IdentityMatrix[portCount];
first = UnitVector[portCount, 1];
other = (ConstantArray[1, portCount] - first)/3;
projector = Outer[Times, first, first] + Outer[Times, other, other];
generator = Outer[Times, first, other] - Outer[Times, other, first];
den = 1 + t^2;
rotationNumerator = den identity - 2 t^2 projector + 2 t generator;

check["Petersen adjacency spectrum",
  KeySort[Counts[Eigenvalues[adjacency]]] === <|-2 -> 4, 1 -> 5, 3 -> 1|>];
check["orthogonality and first output of the partial combiner",
  Expand[rotationNumerator.Transpose[rotationNumerator] - den^2 identity] ===
    ConstantArray[0, {portCount, portCount}] &&
  Expand[rotationNumerator[[1]] - (1 - t^2) first - 2 t other] ===
    ConstantArray[0, portCount]
];

covariance[sign_] := (identity + sign adjacency/3)/20;
occupationMatrix[sign_] := occupationMatrix[sign] =
  covariance[sign].Inverse[identity + covariance[sign]];
vacuum[sign_] := vacuum[sign] = 1/Det[identity + covariance[sign]];
opticalOccupation[sign_] := ((1 + sign #/3)/(21 + sign #/3)) & /@ {3, 1, -2};
multiplicities = {1, 5, 4};
check["the common eigenbasis has the stated geometric occupation parameters",
  opticalOccupation[1] === {1/11, 1/16, 1/61} &&
  opticalOccupation[-1] === {0, 1/31, 1/13} &&
  And @@ Table[
    vacuum[sign] == Times @@ ((1 - opticalOccupation[sign])^multiplicities),
    {sign, {-1, 1}}
  ]
];

(* For the count vector n, p(n)=vacuum Per(K[n])/Product[n_i!].
   Here K=C(I+C)^(-1) in the counting basis, and K[n] repeats rows and
   columns according to n. The following is that formula for 0 to 3 photons.
   Probabilities are ordered by integer partitions: 0, 1, 2, 1+1,
   3, 2+1, 1+1+1. All repeated-port configurations are included. *)
oneTwoThreeFactors[matrix_] := Module[{diag = Diagonal[matrix]},
  Join[
    {1},
    diag,
    diag^2,
    Function[{pair}, With[{i = pair[[1]], j = pair[[2]]},
      diag[[i]] diag[[j]] + matrix[[i, j]]^2
    ]] /@ Subsets[ports, {2}],
    diag^3,
    Flatten[Table[
      If[i == j, Nothing, diag[[i]]^2 diag[[j]] + 2 diag[[i]] matrix[[i, j]]^2],
      {i, ports}, {j, ports}
    ]],
    Function[{triple}, With[{i = triple[[1]], j = triple[[2]], k = triple[[3]]},
      diag[[i]] diag[[j]] diag[[k]] + diag[[i]] matrix[[j, k]]^2 +
        diag[[j]] matrix[[i, k]]^2 + diag[[k]] matrix[[i, j]]^2 +
        2 matrix[[i, j]] matrix[[j, k]] matrix[[k, i]]
    ]] /@ Subsets[ports, {3}]
  ]
];

sectorSizes = Binomial[portCount + # - 1, #] & /@ Range[0, 3];
orders = Flatten[MapIndexed[ConstantArray[First[#2] - 1, #1] &, sectorSizes]];
countNumerators[sign_] := Module[{transformed, factors},
  transformed = Expand[
    rotationNumerator.occupationMatrix[sign].Transpose[rotationNumerator]];
  factors = oneTwoThreeFactors[transformed];
  Expand[vacuum[sign] factors den^(6 - 2 orders)]
];
nPlus = countNumerators[1];
nMinus = countNumerators[-1];

(* The two density matrices commute before the combiner and are diagonal
   in the same multimode Fock basis. A common passive rotation preserves
   total photon number. On each sector its measurement probabilities are
   a stochastic map of the common eigenbasis probabilities, so measuring
   the sector cannot have greater TV contribution than the quantum trace
   norm on it. Grouping eigenbasis configurations by the occupations
   of the three eigenspaces accounts for every configuration. *)
safePower[_, 0] = 1;
safePower[value_, exponent_] := value^exponent;
modesBySector[total_] :=
  Join[#, {total - Total[#]}] & /@ Select[
    Tuples[Range[0, total], 2], Total[#] <= total &];
numberOfConfigurations[counts_] :=
  Times @@ MapThread[Binomial[#1 + #2 - 1, #2] &, {multiplicities, counts}];
fockProbability[sign_, counts_] :=
  vacuum[sign] Times @@ MapThread[safePower, {opticalOccupation[sign], counts}];
groupedSectorWeights[sign_, total_] := Function[counts,
  numberOfConfigurations[counts] fockProbability[sign, counts]
] /@ modesBySector[total];
sectorMass[sign_, total_] := Total[groupedSectorWeights[sign, total]];
sectorTraceBound[total_] := Total[Abs[
  groupedSectorWeights[1, total] - groupedSectorWeights[-1, total]]]/2;

check["the exact low-count probabilities sum to the known sector masses",
  Length[nPlus] === 286 && Length[nMinus] === 286 &&
  (And @@ Flatten[Table[
    Expand[Total[Pick[If[sign == 1, nPlus, nMinus], orders, order]] -
      sectorMass[sign, order] den^6] === 0,
    {sign, {-1, 1}}, {order, 0, 3}
  ]])
];

tailCutoff = 10;
remainingMass = 1 - Sum[
  (sectorMass[1, num] + sectorMass[-1, num])/2, {num, 0, tailCutoff}];
tailBound = Sum[sectorTraceBound[num], {num, 4, tailCutoff}] + remainingMass;
check["the quantum upper bound for the >=4-photon tail is below 0.002492",
  0 <= remainingMass <= tailBound < 2492/10^6];

(* On an interval [a,b], let D_k and P_{i,k} be the degree-12 Bernstein
   coefficients of (1+t^2)^6 and the numerator of each low-count
   probability difference. If D_k>0, the low-count TV is bounded by
   Max_k Sum_i |P_{i,k}|/(2 D_k), since Bernstein basis functions are
   nonnegative. Identical polynomials are counted with multiplicity. *)
degree = 12;
tally = Tally[Expand[nPlus - nMinus]];
coeffs = PadRight[CoefficientList[#[[1]], t], degree + 1] & /@ tally;
weights = tally[[All, 2]];
denCoeffs = PadRight[CoefficientList[den^6, t], degree + 1];
bernsteinTransform[a_, b_] := Table[
  Sum[Binomial[j, h] safePower[a, j - h] (b - a)^h
    Binomial[k, h]/Binomial[degree, h], {h, 0, Min[k, j]}],
  {j, 0, degree}, {k, 0, degree}
];
bernsteinBound[a_, b_] := Module[{transform, bernDen},
  transform = bernsteinTransform[a, b];
  bernDen = denCoeffs.transform;
  If[Min[bernDen] <= 0, Print["Nonpositive denominator coefficient"]; Exit[1]];
  Max[(weights.Abs[coeffs.transform])/(2 bernDen)]
];

tImpossible = 231/500;
grid = Subdivide[0, tImpossible, 10];
singleBound = Max[bernsteinBound @@@ Partition[grid, 2, 1]] + tailBound;
(* Maximal coupling gives TV(P^5,Q^5) <= 1-(1-TV(P,Q))^5. *)
fiveBound = 1 - (1 - singleBound)^5;
check["five-shot full-count TV below 1/3 on the entire certified interval",
  0 <= fiveBound < 1/3];
Print["theta upper end (rad) = ", N[2 ArcTan[tImpossible], 15]];
Print["single-shot TV upper bound = ", N[singleBound, 15]];
Print["five-shot full-count TV upper bound = ", N[fiveBound, 15]];

(* A click in the first output in any shot is sufficient at the witness.
   Its marginal mean is the first diagonal of the rotated covariance. *)
tWitness = 49403/100000;
firstRow = rotationNumerator[[1]]/den /. t -> tWitness;
means = (firstRow.covariance[#].firstRow &) /@ {1, -1};
clickWitness = (1 + means[[2]])^(-5) - (1 + means[[1]])^(-5);
check["specified five-shot click rule gives TV above 1/3", clickWitness > 1/3];
Print["theta at click witness (rad) = ", N[2 ArcTan[tWitness], 15]];
Print["five-shot click rule TV = ", N[clickWitness, 15]];

(* The full star rotation ends at theta = ArcTan[3]. Its half-angle
   tangent is (Sqrt[10] - 1)/3, which lies below 721/1000.
   Bound the slightly larger rational interval so that Bernstein
   coefficients and the two-shot comparison are all rational. *)
tStarOuter = 721/1000;
check["rational enclosure of the full star-rotation interval",
  tStarOuter > 0 && (1 + 3 tStarOuter)^2 > 10];
starGrid = Subdivide[0, tStarOuter, 10];
starSingleBound = Max[bernsteinBound @@@ Partition[starGrid, 2, 1]] + tailBound;
starTwoBound = 1 - (1 - starSingleBound)^2;
check["two-shot full-count TV below 1/3 for every star-rotation angle",
  0 <= starSingleBound < 1 && 0 <= starTwoBound < 1/3];
Print["full star interval single-shot TV upper bound = ", N[starSingleBound, 15]];
Print["full star interval two-shot TV upper bound = ", N[starTwoBound, 15]];
Print["full star interval two-shot equal-prior error lower bound = ",
  N[(1 - starTwoBound)/2, 15]];

(* The same bound rules out four shots. At the uniform endpoint the
   first output is a common eigenmode and a one-port click test succeeds
   with five shots, so the best shot count over this family is five. *)
starFourBound = 1 - (1 - starSingleBound)^4;
uniform = ConstantArray[1/Sqrt[portCount], portCount];
uniformMeans = FullSimplify[(uniform.covariance[#].uniform &) /@ {1, -1}];
uniformFiveClickTV = (1 + uniformMeans[[2]])^(-5) - (1 + uniformMeans[[1]])^(-5);
check["four shots fail throughout the star interval and five suffice at the endpoint",
  starFourBound < 1/3 && uniformMeans === {1/10, 0} && uniformFiveClickTV > 1/3
];
Print["full star interval four-shot TV upper bound = ", N[starFourBound, 15]];
Print["uniform endpoint five-shot click TV = ", N[uniformFiveClickTV, 15]];
Exit[0];
