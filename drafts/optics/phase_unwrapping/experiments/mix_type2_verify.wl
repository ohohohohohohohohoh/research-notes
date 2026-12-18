ClearAll[r, v, affineTriple, exteriorParameters];
Print[$Version];

crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[n, sign], {sign, {1, -1}}, {n, crossNormals}], 1]];
support = Join[{r, r}, ConstantArray[2, 12]];
triples = Flatten[Table[{i, j, k}, {i, 14}, {j, i, 14}, {k, j, 14}], 2];
If[Length[triples] != Binomial[16, 3] || ! DuplicateFreeQ[triples], Exit[1]];

rotation = {{0, 1}, {-1, 1}};
facetPermutations = Flatten[Table[
  symmetry = ArrayFlatten[{{{{timeSign}}, {{0, 0}}}, {{{0}, {0}}, MatrixPower[rotation, j]}}];
  (First[FirstPosition[normals, #]] &) /@ (normals . Inverse[symmetry]),
  {timeSign, {-1, 1}}, {j, 0, 5}], 1];
If[! And @@ ((support[[#]] === support) & /@ facetPermutations), Exit[2]];
If[Sort[Union[facetPermutations[[All, 1]]]] != Range[2] ||
   Sort[Union[facetPermutations[[All, 3]]]] != Range[3, 14], Exit[2]];

parameters = Array[v, 6];
affineTriple[faces_] := Module[{a, pivot, rest, current},
  Table[
    a = normals[[faces[[i]]]];
    pivot = First[FirstPosition[a, c_ /; c != 0]];
    rest = Delete[Range[3], pivot];
    current = ConstantArray[0, 3];
    current[[rest]] = parameters[[2 i - 1 ;; 2 i]];
    current[[pivot]] = (support[[faces[[i]]]] - a . current)/a[[pivot]];
    If[Expand[a . current - support[[faces[[i]]]]] =!= 0, Exit[3]];
    current,
    {i, 3}]
];

exteriorParameters[faces_, outer_] := Module[{points, pairs, linear, outside, positive, feasible},
  points = affineTriple[faces];
  pairs = Total /@ Subsets[points, {2}];
  linear = And @@ DeleteDuplicates[Flatten[
    (Thread[normals . # <= support] &) /@ Join[points, pairs]]];
  outside = normals[[outer]] . Total[points] > support[[outer]];
  positive = And @@ ((normals[[outer]] . # > 0) & /@ points);
  With[{c = linear && outside && positive && 0 < r <= 1, vars = parameters,
      allVars = Append[parameters, r]},
    feasible = Resolve[Exists[allVars, c], Reals];
    Switch[feasible, False, False, True, Reduce[Exists[vars, c], r, Reals],
      _, Print["Unresolved feasibility: ", {faces, outer}]; Exit[4]]]
];

results = Reap[Do[
  failed = 0;
  Do[
    projection = exteriorParameters[triples[[i]], outer];
    If[projection =!= False, failed++; Sow[{outer, triples[[i]], projection}]];
    If[Mod[i, 100] == 0, Print["Outer facet ", outer, " checked ", i, "; nonempty projections ", failed]],
    {i, Length[triples]}];
  Print["Outer facet ", outer, ": ", Length[triples], " checked; ", failed, " nonempty."],
  {outer, {1, 3}}]][[2]];
Print["Exact nonempty parameter projections: ", InputForm[results]];
expected = ({3, {1, 2, #}} & /@ {4, 8, 10, 14});
If[Length[results] != 1 || results[[1, All, 1 ;; 2]] =!= expected ||
   ! And @@ ((With[{p = #}, TrueQ[Resolve[ForAll[{r}, Equivalent[p, 0 < r < 1/2]], Reals]]] &) /@
      results[[1, All, 3]]), Print["Unexpected parameter projections"]; Exit[5]];
Print["All parameter projections verified."];
