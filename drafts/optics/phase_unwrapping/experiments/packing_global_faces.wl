ClearAll[facetConstraints, intersectsQ, facetAction, candidates, direction, reference,
  x1, x2, x3, y1, y2, y3];

Print[$Version];

crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[normal, sign], {sign, {1, -1}}, {normal, crossNormals}], 1]];
support = Join[{1, 1}, ConstantArray[2, 12]];
labels = Range[Length[normals]];

rotation = {{0, 1}, {-1, 1}};
reflection = {{0, 1}, {1, 0}};
facetAction[timeSign_, transverse_] := Module[{symmetry, transformed},
  symmetry = ArrayFlatten[{{{{timeSign}}, {{0, 0}}}, {{{0}, {0}}, transverse}}];
  transformed = normals . Inverse[symmetry];
  (First[FirstPosition[normals, #]] &) /@ transformed
];
group = DeleteDuplicates[Flatten[Table[
  facetAction[sign, MatrixPower[rotation, j] . MatrixPower[reflection, reflect]],
  {sign, {-1, 1}}, {j, 0, 5}, {reflect, 0, 1}], 2]];
If[Length[group] != 24 || ! And @@ (Sort[#] == labels & /@ group), Exit[1]];
opposite = (First[FirstPosition[normals, -#]] &) /@ normals;

facetConstraints[index_, point_] := Join[
  Thread[normals . point <= support],
  {normals[[index]] . point == support[[index]]}
];

intersectsQ[{i_, j_, k_}] := Module[{x = {x1, x2, x3}, y = {y1, y2, y3}, result},
  result = With[{vars = Join[x, y], condition = And @@ Join[
    facetConstraints[i, x], facetConstraints[j, y], facetConstraints[k, x + y]]},
    Resolve[Exists[vars, condition], Reals]];
  If[result =!= True && result =!= False, Print["Unresolved: ", {i, j, k}]; Exit[1]];
  result
];

triples = Tuples[labels, 3];
orbits = GatherBy[triples, Function[triple, First[Sort[(#[[triple]] &) /@ group]]]];
allowedPlus = ConstantArray[False, {Length[labels], Length[labels], Length[labels]}];
Do[
  If[intersectsQ[First[orbit]], Do[allowedPlus[[Sequence @@ triple]] = True, {triple, orbit}]],
  {orbit, orbits}];
allowedMinus = allowedPlus[[All, opposite, All]];
Print["Facets and body symmetry order: ", {Length[labels], Length[group]}];
Print["Ordered-triple orbits tested by exact rational feasibility: ", Length[orbits]];
Print["Feasible plus/minus ordered triples: ", {Count[allowedPlus, True, {3}], Count[allowedMinus, True, {3}]}];
Print["Feasible plus/minus triple orbits: ", {
  Count[orbits, orbit_ /; Extract[allowedPlus, First[orbit]], {1}],
  Count[orbits, orbit_ /; Extract[allowedMinus, First[orbit]], {1}]}];

plusTargets = Map[Flatten[Position[#, True, {1}]] &, allowedPlus, {2}];
minusTargets = Map[Flatten[Position[#, True, {1}]] &, allowedMinus, {2}];
outputFile = FileNameJoin[{Directory[], "packing_global_faces.csv"}];
exportResult = Export[outputFile, Join[
  {{"i", "j", "sum targets k (space separated)", "difference targets k (space separated)"}},
  ({#[[1]], #[[2]], StringRiffle[ToString /@ Extract[plusTargets, #], " "],
      StringRiffle[ToString /@ Extract[minusTargets, #], " "]} &) /@ Tuples[labels, 2]], "CSV"];
If[exportResult === $Failed || ! FileExistsQ[outputFile], Print["CSV export failed."]; Exit[1]];

candidates[fixed_, direction_] := candidates[fixed, direction] = Module[
  {targets, countSix = 0, countSeven = 0, list4, list5, list6},
  targets = If[direction == 1, plusTargets, minusTargets];
  Do[
    list4 = Intersection[targets[[j, k]], fixed];
    list5 = Intersection[If[direction == 1, targets[[i, k]], targets[[k, i]]], fixed];
    list6 = Intersection[targets[[i, j]], fixed];
    countSix += Length[list4] Length[list5] Length[list6];
    If[direction == 1,
      Do[countSeven += Length[Intersection[fixed, plusTargets[[i, f4]],
        plusTargets[[j, f5]], plusTargets[[k, f6]]]],
        {f4, list4}, {f5, list5}, {f6, list6}]],
    {i, fixed}, {j, fixed}, {k, fixed}];
  {countSix, countSix Length[fixed], countSeven}
];

Print["Raw surviving assignments for U1 (6 contacts): ", First[candidates[labels, -1]]];
Print["Raw surviving assignments for U2, U3, U3 plus three extra sums: ", candidates[labels, 1]];

fixedSets = Function[permutation, Select[labels, Function[index, permutation[[index]] == index]]] /@ group;
Print["Symmetry orbits for U1 (6 contacts): ", Total[First[candidates[#, -1]] & /@ fixedSets]/Length[group]];
Print["Symmetry orbits for U2, U3, U3 plus three extra sums: ",
  Total[candidates[#, 1] & /@ fixedSets]/Length[group]];

Print["Facet numbering (normal coordinates, support): ", Transpose[{labels, normals, support}]];
