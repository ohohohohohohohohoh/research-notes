(* Reproduce the branch and prove feasibility and strict local optimality. *)
Get["mix_branch_derive.wl"];

assert[statement_, label_] := If[TrueQ[statement], Print[label, ": PASS"],
  Print[label, ": FAIL: ", InputForm[statement]]; Exit[1]];
noReal[condition_] := With[{f = condition}, Resolve[Exists[{c, dd}, f], Reals] === False];
rectangle = 0 < c <= 1 && 1/8 < dd < 1/6;
equation = 3 c dd^2 + (12 - 5 c) dd + c - 2;
branchDomain = rectangle && equation == 0;
dExact = 2 (2 - c)/(12 - 5 c + Sqrt[144 - 96 c + 13 c^2]);
factoredDet = (6 - 2 c + c dd) (2 - c dd + 2 c dd^2)/4;
target = (901 - 61 Sqrt[61])/216;
assert[FullSimplify[(equation /. dd -> dExact) == 0 && 1/8 < dExact < 1/6, 0 < c <= 1],
  "Radical parametrizes the root in the exact certificate interval"];
cFromD = (2 - 12 dd)/(1 - 5 dd + 3 dd^2);
assert[Together[equation /. c -> cFromD] === 0 &&
    FullSimplify[D[cFromD, dd] < 0 && 1 - 5 dd + 3 dd^2 > 0, 1/8 < dd < 1/6] &&
    RootReduce[(cFromD /. dd -> (Sqrt[61] - 7)/6) - 1] === 0 &&
    (cFromD /. dd -> 1/6) === 0, "Rational reparametrization and its exact endpoint range"];
assert[noReal[0 < c <= 1 && -2 <= dd <= 0 && equation == 0],
  "Negative balanced root violates the time-coordinate test"];
assert[With[{f = 0 < c <= 1 && c dd == 2 &&
    Abs[(1 + sum + dd)/2] <= 1 && Abs[(1 + sum - dd)/2] <= 1 &&
    (D[reducedDet, difference] /. difference -> dd) == 0},
    Resolve[Exists[{c, dd, sum}, f], Reals] === False],
  "Unbalanced stationary equations have no time-feasible solution"];
assert[Expand[Det[branch] - factoredDet] === 0 && noReal[rectangle && factoredDet <= 0],
  "Factored determinant agrees and stays positive"];
assert[RootReduce[(factoredDet /. dd -> dExact /. c -> 1) - target] === 0 &&
  (factoredDet /. dd -> dExact /. c -> 0) === 3, "Both endpoint determinants"];

normal2 = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[a, sign c], {sign, {1, -1}}, {a, normal2}], 1]];
supports = Join[{1, 1}, ConstantArray[2, 12]];
testVectors = Join[IdentityMatrix[3], {{0, 1, -1}, {-1, 0, 1}, {1, -1, 0}}];
facetIds = {1, 3, 4, 8, 10, 6};
affineResiduals = Expand[MapThread[#1 . chart . #2 &, {normals[[facetIds]], testVectors}] -
  supports[[facetIds]] - variables];
assert[affineResiduals === ConstantArray[0, 6] &&
    Abs[Det[Outer[D, Flatten[chart], Join[{x, y, z}, variables]]]] === 1,
  "Support slacks give an invertible full-dimensional basis chart"];

zCenter = 1 - c (x + y)/2;
assert[Expand[(det - (z - zCenter)^2) /. symmetryCoordinates] === reducedDet,
  "Completed square separates the third tangent coordinate"];
gapCoefficient = c (12 - 5 c + 2 c (difference + 2 dd))/4;
gapIdentity = reducedDet - factoredDet - c (1 - c difference/2) sum^2 -
  gapCoefficient (difference - dd)^2 - c equation (difference - dd)/2;
assert[Expand[gapIdentity] === 0 &&
    With[{f = rectangle && -2 <= difference <= 2 &&
      (gapCoefficient <= 0 || c (1 - c difference/2) < 0)},
      Resolve[Exists[{c, dd, difference}, f], Reals] === False],
  "Determinant gap certifies unique minimum on the contact time-coordinate box"];
sortedHessian = D[reducedDet + zeta^2, {{sum, difference, zeta}, 2}] /. {sum -> 0, difference -> dd};
tangentDiag = {c (2 - c dd), c (12 - 5 c + 6 c dd)/2, 2};
assert[Expand[sortedHessian - DiagonalMatrix[tangentDiag]] === ConstantArray[0, {3, 3}] &&
  noReal[rectangle && Or @@ (# <= 0 & /@ tangentDiag)], "Positive definite tangent Hessian"];
assert[noReal[rectangle && Or @@ (# <= 0 & /@ multis)], "All six slack derivatives are positive"];

adjugate = Transpose[Table[
  (-1)^(i + j) Det[branch[[DeleteCases[Range[3], i], DeleteCases[Range[3], j]]]],
  {i, 3}, {j, 3}]];
assert[Expand[adjugate . branch - factoredDet IdentityMatrix[3]] === ConstantArray[0, {3, 3}],
  "Adjugate identity"];
coordLimit = Abs[adjugate] . {1, 2, 2};
assert[noReal[rectangle && Or @@ Thread[coordLimit >= 3 factoredDet]],
  "Coefficient search is uniformly contained in the open box (-3,3)^3"];

facetResiduals[n_] := Expand[normals . branch . n - supports];
facetGaps = MapThread[Delete[facetResiduals[#1], #2] &, {testVectors, facetIds}];
assert[noReal[rectangle && Or @@ (# >= 0 & /@ Flatten[facetGaps])],
  "Exactly one support face is active at each nominated contact"];

coefficients = Select[DeleteCases[Tuples[Range[-2, 2], 3], {0, 0, 0}],
  First[DeleteCases[#, 0]] > 0 &];
otherCoefficients = Complement[coefficients, testVectors, -testVectors];
corners = Flatten[Table[{c -> a, dd -> b}, {a, {0, 1}}, {b, {1/8, 1/6}}], 1];
cornerWitness[poly_] := Module[{values = (poly /. # &) /@ corners},
  Exponent[poly, c] <= 1 && Exponent[poly, dd] <= 1 &&
  Min[values] >= 0 && Max[values[[3 ;; 4]]] > 0];
cornerCovered = Select[otherCoefficients, AnyTrue[facetResiduals[#], cornerWitness] &];
remaining = Complement[otherCoefficients, cornerCovered];
Print["Noncontact coefficient pairs covered by a fixed bilinear facet separator: ",
  Length[cornerCovered], "/", Length[otherCoefficients], "; real QE needed for ", remaining];
Do[
  assert[noReal[branchDomain && And @@ (# <= 0 & /@ facetResiduals[n])], {"Strict noncontact", n}],
  {n, remaining}];
assert[noReal[rectangle && D[factoredDet, c] >= 0], "Branch determinant decreases strictly with calibration fraction"];
Print["Small-c determinant expansion: ", Series[factoredDet /. dd -> dExact, {c, 0, 2}]];
Print["Uniform strict local certificate passed for all 0 < lambda <= 1/2."];
