Print[$Version];
crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[n, s], {s, {1, -1}}, {n, crossNormals}], 1]];
support = Join[{1, 1}, ConstantArray[2, 12]];
axes = IdentityMatrix[3];
contacts = Join[axes, 1 - axes];
bodyRows = Flatten[Table[Flatten[Outer[Times, vector, normal]],
  {vector, contacts}, {normal, normals}], 1];
bodyRhs = Flatten[ConstantArray[support, Length[contacts]]];
bodyCount = Length[bodyRhs];
triples = Flatten[Table[{i, j, k}, {i, 14}, {j, i, 14}, {k, j, 14}], 2];

rotation = {{0, 1}, {-1, 1}};
facetPermutations = Flatten[Table[
  symmetry = ArrayFlatten[{{{{timeSign}}, {{0, 0}}}, {{{0}, {0}}, MatrixPower[rotation, j]}}];
  (First[FirstPosition[normals, #]] &) /@ (normals . Inverse[symmetry]),
  {timeSign, {-1, 1}}, {j, 0, 5}], 1];
If[! And @@ ((support[[#]] === support) & /@ facetPermutations), Exit[1]];
If[Sort[Union[facetPermutations[[All, 1]]]] != Range[2] ||
   Sort[Union[facetPermutations[[All, 3]]]] != Range[3, 14], Exit[1]];

file = FileNameJoin[{Directory[], "round2_type2_farkas.json"}];
data = Import[file, "RawJSON"];
keys = Flatten[Table[Prepend[faces, outer], {outer, {1, 3}}, {faces, triples}], 1];
If[! ListQ[data] || Length[data] != Length[keys] || Sort[data[[All, 1 ;; 4]]] =!= Sort[keys],
  Print["Missing or duplicate certificate keys"]; Exit[2]];

verify[{outer_, f1_, f2_, f3_, sparse_}] := Module[{faces, rows, rhs, vec, target, indices},
  faces = {f1, f2, f3};
  rows = Join[bodyRows, MapThread[Flatten[Outer[Times, #1, #2]] &, {axes, normals[[faces]]}]];
  rhs = Join[bodyRhs, support[[faces]]];
  If[! MatrixQ[sparse, IntegerQ] || Dimensions[sparse][[2]] != 3 || Min[sparse[[All, 3]]] <= 0,
    Return[False]];
  indices = sparse[[All, 1]];
  If[! DuplicateFreeQ[indices] || Min[indices] < 1 || Max[indices] > Length[rows], Return[False]];
  vec = Normal[SparseArray[((#[[1]] -> #[[2]]/#[[3]]) &) /@ sparse, Length[rows]]];
  target = Flatten[ConstantArray[normals[[outer]], 3]];
  Min[Take[vec, bodyCount]] >= 0 && vec . rows === target && vec . rhs <= support[[outer]]
];

results = TrueQ[verify[#]] & /@ data;
If[! And @@ results, Print["Failed keys: ", Pick[data[[All, 1 ;; 4]], results, False]]; Exit[3]];
Print["Checked covering facet permutations: ", Length[facetPermutations]];
Print["Checked full rational coefficient/constant certificate: ", Length[data]];
Print["Largest denominator present: ", Max[Flatten[(#[[5, All, 3]] &) /@ data]]];
Print["All Type II exterior cases excluded by exact linear inequalities."];
