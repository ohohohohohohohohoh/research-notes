ClearAll[x, y, z, affineTriple, bodyFacetTest];
Print[$Version];

crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[n, s], {s, {1, -1}}, {n, crossNormals}], 1]];
support = Join[{1, 1}, ConstantArray[2, 12]];
triples = Flatten[Table[{i, j, k}, {i, 14}, {j, i, 14}, {k, j, 14}], 2];
If[Length[triples] != Binomial[16, 3], Exit[1]];

rotation = {{0, 1}, {-1, 1}};
permutations = Table[
  matrix = ArrayFlatten[{{{{timeSign}}, {{0, 0}}}, {{{0}, {0}}, MatrixPower[rotation, j]}}];
  (First[FirstPosition[normals, #]] &) /@ (normals . Inverse[matrix]),
  {timeSign, {-1, 1}}, {j, 0, 5}];
If[Sort[DeleteDuplicates[Flatten[permutations[[All, All, 1]]]]] != Range[2] ||
   Sort[DeleteDuplicates[Flatten[permutations[[All, All, 3]]]]] != Range[3, 14], Exit[2]];
Print["Facet orbit representatives and sizes: ", {{1, 2}, {3, 12}}];

parameters = Array[v, 6];
affineTriple[faces_] := Module[{points, a, pivot, rest, current},
  points = Partition[Array[w, 9], 3];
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

bodyFacetTest[faces_, outer_] := Module[{points, pairs, linear, outside, positive, r},
  points = affineTriple[faces];
  pairs = Total /@ Subsets[points, {2}];
  linear = And @@ DeleteDuplicates[Flatten[
    (Thread[normals . # <= support] &) /@ Join[points, pairs]]];
  outside = normals[[outer]] . Total[points] > support[[outer]];
  positive = And @@ ((normals[[outer]] . # > 0) & /@ points);
  r = With[{c = linear && outside && positive, vars = parameters}, Resolve[Exists[vars, c], Reals]];
  If[r =!= False, Print["Failed comparison: ", InputForm[{faces, outer, r}]]; Exit[4]];
  r
];

Do[
  count = 0;
  Do[
    If[bodyFacetTest[faces, outer] === False, count++];
    If[Mod[count, 100] == 0, Print["Outer facet ", outer, " checked ", count]],
    {faces, triples}
  ];
  Print["Excluded all ", count, " sorted triples against outer facet ", outer];
  If[count != Length[triples], Exit[5]],
  {outer, {1, 3}}
];
Print["Type II impossible even when pair sums are allowed anywhere in K."];
