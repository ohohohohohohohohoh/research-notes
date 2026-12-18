Print[$Version];
crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[n, sign], {sign, {1, -1}}, {n, crossNormals}], 1]];
constant = Join[{0, 0}, ConstantArray[2, 12]];
slope = Join[{1, 1}, ConstantArray[0, 12]];
axes = IdentityMatrix[3];
contacts = Join[axes, 1 - axes];
rowFor[vector_, face_] := Append[Flatten[Outer[Times, vector, normals[[face]]]], -slope[[face]]];
rRow = Append[ConstantArray[0, 9], 1];
bodyRows = Join[Flatten[Table[rowFor[v, f], {v, contacts}, {f, 14}], 1], {rRow, -rRow}];
bodyRhs = Join[Flatten[ConstantArray[constant, Length[contacts]]], {1, 0}];
bodyCount = Length[bodyRhs];
triples = Flatten[Table[{i, j, k}, {i, 14}, {j, i, 14}, {k, j, 14}], 2];
keys = Flatten[Table[Prepend[faces, outer], {outer, {1, 3}}, {faces, triples}], 1];
exceptionKeys = ({3, 1, 2, #} &) /@ {4, 8, 10, 14};

rotation = {{0, 1}, {-1, 1}};
facetPermutations = Flatten[Table[
  symmetry = ArrayFlatten[{{{{timeSign}}, {{0, 0}}}, {{{0}, {0}}, MatrixPower[rotation, j]}}];
  (First[FirstPosition[normals, #]] &) /@ (normals . Inverse[symmetry]),
  {timeSign, {-1, 1}}, {j, 0, 5}], 1];
If[! TrueQ[And @@ ((constant[[#]] === constant && slope[[#]] === slope) & /@ facetPermutations)],
  Exit[1]];
If[Sort[Union[facetPermutations[[All, 1]]]] != Range[2] ||
   Sort[Union[facetPermutations[[All, 3]]]] != Range[3, 14], Exit[1]];

file = FileNameJoin[{Directory[], "mix_type2_farkas.json"}];
data = Import[file, "RawJSON"];
If[! ListQ[data] || Length[data] != Length[keys] || Sort[data[[All, 1 ;; 4]]] =!= Sort[keys],
  Print["Missing or duplicate certificate keys"]; Exit[2]];

verify[{outer_, f1_, f2_, f3_, mode_, sparse_}] := Module[
  {faces, rows, rhs, vec, target, limit, indices, key, flatOuter},
  faces = {f1, f2, f3};
  key = Prepend[faces, outer];
  If[MemberQ[exceptionKeys, key] =!= (mode === "exception"), Return[False]];
  rows = Join[bodyRows, MapThread[rowFor, {axes, faces}]];
  rhs = Join[bodyRhs, constant[[faces]]];
  If[! MatrixQ[sparse, IntegerQ] || Dimensions[sparse][[2]] != 3 || Min[sparse[[All, 3]]] <= 0,
    Return[False]];
  indices = sparse[[All, 1]];
  If[! DuplicateFreeQ[indices] || Min[indices] < 1 || Max[indices] > Length[rows], Return[False]];
  vec = Normal[SparseArray[((#[[1]] -> #[[2]]/#[[3]]) &) /@ sparse, Length[rows]]];
  flatOuter = Flatten[ConstantArray[normals[[outer]], 3]];
  {target, limit} = Switch[mode,
    "bound", {Append[flatOuter, -slope[[outer]]], constant[[outer]]},
    "zero_r", {rRow, 0},
    "exception", {Append[flatOuter, 2], 3},
    _, Return[False]];
  Min[Take[vec, bodyCount]] >= 0 && vec . rows === target && vec . rhs <= limit
];

results = TrueQ[verify[#]] & /@ data;
If[! And @@ results, Print["Failed cases: ", Pick[data[[All, 1 ;; 5]], results, False]]; Exit[3]];
Print["Covering facet permutations: ", Length[facetPermutations]];
Print["Exact parameterized certificates by type: ", Counts[data[[All, 5]]]];
Print["Largest denominator: ", Max[Flatten[(#[[6, All, 3]] &) /@ data]]];
Print["All 1120 rational certificates verified."];
