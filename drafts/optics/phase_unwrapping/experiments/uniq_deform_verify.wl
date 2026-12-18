ClearAll[test, a, x, y, s, aa, bb, ee, vv, signed, classification, signRepresentative];

test[label_, result_] := (
  Print[label, ": ", ToString[result, InputForm]];
  If[result =!= True, Exit[1]]
);

Print[$Version];

a = {{a11, a12, a13}, {a12, a22, a23}, {a13, a23, a33}};
trace = Tr[a];
traceSquare = Tr[a . a];
determinant = Expand[Det[IdentityMatrix[3] + s a]];
test["symmetric deformation determinant expansion",
  Expand[determinant - (1 + s trace + (s^2/2) (trace^2 - traceSquare) + s^3 Det[a])] === 0];

test["positive trace square of all nonzero real symmetric deformations",
  Expand[traceSquare - (a11^2 + a22^2 + a33^2 + 2 (a12^2 + a13^2 + a23^2))] === 0];

aa = {aa1, aa2, aa3};
bb = {bb1, bb2, bb3};
test["rank-one shear determinant",
  Expand[Det[IdentityMatrix[3] + s Outer[Times, aa, bb]] - 1 - s (aa . bb)] === 0];

test["repeated parity would force a parallelogram section",
  Resolve[ForAll[{x, y},
    Equivalent[Abs[x + y] <= 1 && Abs[x - y] <= 1, Abs[x] + Abs[y] <= 1]], Reals]];

ee = IdentityMatrix[2];
hex = Join[ee, {ee[[1]] - ee[[2]]}, -ee, {ee[[2]] - ee[[1]]}];
regular = RootReduce[({{1, 1/2}, {0, Sqrt[3]/2}} . #) & /@ hex];
test["an affine image of the dual hexagon is regular, with middle half-width double the edge half-width",
  And @@ (FullSimplify[# . # == 1] & /@ regular) &&
    Sort[Select[regular, #[[2]] === 0 &][[All, 1]]] === {-1, 1} &&
    Sort[Select[regular, #[[2]] == Sqrt[3]/2 &][[All, 1]]] === {-1/2, 1/2}];

normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[n, side], {side, {-1, 1}}, {n, hex}], 1]];
supports = Join[{1, 1}, ConstantArray[2, 12]];
faceTriplets = Select[Subsets[Range[14], {3}], Det[normals[[#]]] != 0 &];
vertices = Union@Select[
  (LinearSolve[normals[[#]], supports[[#]]] &) /@ faceTriplets,
  And @@ MapThread[LessEqual, {normals . #, supports}] &];
vertexTriplets = Subsets[Range[Length[vertices]], {3}];
maxDet = Max[Abs[Det[vertices[[#]]]] & /@ vertexTriplets];
test["the pure-calibration body has 18 vertices and maximum three-column volume 4",
  Length[vertices] == 18 && maxDet == 4];
target = (901 - 61 Sqrt[61])/216;
test["the critical value is strictly larger than four thirds",
  FullSimplify[target > 4/3]];

classes = DeleteCases[Tuples[{0, 1}, 3], {0, 0, 0}];
test["for any missing parity, an occupied parity basis can send it to 111",
  And @@ Table[Module[{choices = Subsets[DeleteCases[classes, missing], {3}]},
    AnyTrue[choices, OddQ[Det[#]] && Mod[Total[#], 2] === missing &]], {missing, classes}]];

standard = IdentityMatrix[3];
tailClasses = {{0, 1, 1}, {1, 0, 1}, {1, 1, 0}, {1, 1, 1}};
signRepresentative[v_] := If[First[DeleteCases[v, 0]] > 0, v, -v];
tailCandidates = Table[
  Union[signRepresentative /@ Tuples[(If[# == 1, {-1, 1}, {-2, 0, 2}] &) /@ parity]],
  {parity, tailClasses}];

classification[contacts_] := Module[{pts = Join[contacts, -contacts], types = {}, b1, b2, b3},
  Do[
    {b1, b2, b3} = basis;
    If[Abs[Det[basis]] != 1, Continue[]];
    If[ContainsAll[pts, {b2 - b3, b3 - b1, b1 - b2}], AppendTo[types, 1]];
    If[ContainsAll[pts, {b2 + b3, b1 + b3, b1 + b2}],
      AppendTo[types, If[MemberQ[pts, b1 + b2 + b3], 3, 2]]],
    {basis, Permutations[pts, {3}]}];
  Union[types]
];

Do[
  all = (Join[standard, #] &) /@ Tuples[Take[tailCandidates, n]];
  pass = Select[all, Max[Abs[Det[#]] & /@ Subsets[#, {3}]] <= 2 &];
  results = Tally[classification /@ pass];
  Print["Total contact pairs: ", n + 3, "; raw and index-bounded counts: ",
    {Length[all], Length[pass]}, "; test types: ", Sort[results]];
  test["complete coverage of " <> ToString[n + 3] <> " contact pairs",
    If[n == 3,
      Length[all] == 216 && Length[pass] == 20 && Sort[results] === {{{1}, 4}, {{2}, 16}},
      Length[all] == 864 && Length[pass] == 28 && results === {{{1, 3}, 28}}]],
  {n, {3, 4}}];

shell = {{1, 0}, {1, 1}, {0, 1}, {-1, 0}, {-1, -1}, {0, -1}};
parametricVertices = Flatten[Table[Prepend[(2 - r Abs[t]) point, t],
  {t, {-1, 0, 1}}, {point, shell}], 1];
volume = FullSimplify[6 Integrate[(2 - r t)^2, {t, 0, 1}]];
test["native-coordinate volume over the whole mixed range", Expand[volume - (24 - 12 r + 2 r^2)] === 0];
parametricDet = DeleteDuplicates[Expand[Det[#]] & /@ Subsets[parametricVertices, {3}]];
maxCandidates = Union[(FullSimplify[Abs[#], 0 < r <= 1] &) /@ parametricDet];
Print["Absolute vertex triple determinant polynomials: ", maxCandidates];
maximum = Max[4, 4 (2 - r), 3 (2 - r)^2];
test["exact vertex maximum and lattice index bound throughout the open positive range",
  Resolve[ForAll[{r}, Evaluate[Implies[0 < r <= 1,
    Max @@ maxCandidates == maximum && maximum < volume/2]]], Reals]];

tripletCoordinates = DeleteCases[Tuples[{-1, 0, 1}, 3], {0, 0, 0}];
test["any index-three representative with a zero centered coordinate violates admissibility",
  And @@ (Total[Abs[#]] <= 2 & /@ Select[tripletCoordinates, MemberQ[#, 0] &]) &&
  And @@ (Total[Abs[#]] == 3 & /@ Select[tripletCoordinates, FreeQ[#, 0] &])];
vectors = Array[cc, {3, 3}];
test["the index-three centroid and two old columns have index one",
  Expand[Det[ReplacePart[vectors, 1 -> 3 vectors[[1]] - vectors[[2]] - vectors[[3]]]]
    - 3 Det[vectors]] === 0];

equatorCandidates = Table[
  Union[signRepresentative /@ Select[
    Tuples[(If[# == 1, {-3, -1, 1, 3}, {-2, 0, 2}] &) /@ parity], Total[#] == 0 &]],
  {parity, Take[tailClasses, 3]}];
indexThreeBase = Append[standard, {3, -1, -1}];
indexThreeRaw = (Join[indexThreeBase, #] &) /@ Tuples[equatorCandidates];
indexThreePass = Select[indexThreeRaw, Max[Abs[Det[#]] & /@ Subsets[#, {3}]] <= 3 &];
withType = {#, classification[#]} & /@ indexThreePass;
Print["Seven pairs with an index-three frame; raw and index-bounded counts: ",
  {Length[indexThreeRaw], Length[indexThreePass]}, "; test types: ", Sort[Tally[withType[[All, 2]]]]];
test["seven-pair index-three exact enumeration",
  Length[indexThreeRaw] == 125 && Length[indexThreePass] == 8 &&
    Sort[Tally[withType[[All, 2]]]] === {{{}, 4}, {{1}, 3}, {{2}, 1}}];

av = {0, 1, -1}; bv = {1, 0, -1}; cv = {1, -1, 0};
ap = {2, -1, -1}; bp = {3, -2, -1}; cp = {3, -1, -2}; top = Last[indexThreeBase];
badLists = {{av, bv, cp}, {av, bp, cv}, {av, bp, cp}, {ap, bp, cp}};
averages = {{-standard[[2]], -av, top}, {-standard[[3]], av, top}, {-cp, bp, bp}, {-cp, bp, bp}};
test["the four exceptions each contain an unlisted nonzero lattice point in the contact convex hull",
  Sort[(#[[1, 5 ;; 7]] &) /@ Select[withType, Last[#] === {} &]] === Sort[badLists] &&
  And @@ MapThread[Function[{list, source}, Module[{pts, candidate},
    pts = Join[indexThreeBase, list];
    pts = Join[pts, -pts];
    candidate = Total[source]/3;
    ContainsAll[pts, source] && VectorQ[candidate, IntegerQ] &&
      candidate =!= {0, 0, 0} && ! MemberQ[pts, candidate]]], {badLists, averages}]];

Print["All exact deformation, mixed-parameter index, and contact classification checks passed."];
