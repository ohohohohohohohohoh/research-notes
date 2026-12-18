ClearAll[r, x1, x2, x3, y1, y2, y3, facets, orbit, facetAction, support, interval];
Print[$Version];

crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[normal, sign], {sign, {1, -1}}, {normal, crossNormals}], 1]];
support = Join[{r, r}, ConstantArray[2, 12]];
facets = Range[Length[normals]];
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
opposite = (First[FirstPosition[normals, -#]] &) /@ normals;
If[Length[group] != 24 || ! And @@ (Sort[#] == facets & /@ group), Exit[1]];

constraints[index_, point_] := Join[
  Thread[normals . point <= support],
  {normals[[index]] . point == support[[index]]}
];

interval[{i_, j_, k_}] := Module[
  {x = {x1, x2, x3}, y = {y1, y2, y3}, result, lo, hi, equivalent},
  result = With[{vars = Join[x, y], condition = And @@ Join[
    {0 <= r <= 1}, constraints[i, x], constraints[j, y], constraints[k, x + y]]},
    Reduce[Resolve[Exists[vars, condition], Reals], r, Reals]];
  If[result === False, Return[{}]];
  lo = MinValue[{r, result}, r, Reals];
  hi = MaxValue[{r, result}, r, Reals];
  If[! (IntegerQ[lo] || Head[lo] === Rational) || ! (IntegerQ[hi] || Head[hi] === Rational),
    Print["Non-rational endpoint: ", {i, j, k, result, lo, hi}]; Exit[1]];
  equivalent = Resolve[ForAll[{r}, Evaluate[Equivalent[result, lo <= r <= hi]]], Reals];
  If[equivalent =!= True,
    Print["Not the expected closed interval: ", {i, j, k, result, lo, hi}]; Exit[1]];
  {lo, hi}
];

triples = Tuples[facets, 3];
orbits = GatherBy[triples, Function[triple, First[Sort[(#[[triple]] &) /@ group]]]];
intervals = ConstantArray[{}, {Length[facets], Length[facets], Length[facets]}];
orbitIntervals = Table[
  With[{bounds = interval[First[orbit]]},
    Do[intervals[[Sequence @@ triple]] = bounds, {triple, orbit}];
    bounds],
  {orbit, orbits}];
Print["Triple-orbit interval counts: ", Tally[orbitIntervals]];
Print["Ordered plus-triple interval counts: ", Tally[Flatten[intervals, 2]]];

fields[bounds_] := If[bounds === {}, {"", ""}, ToString[#, InputForm] & /@ bounds];
output = Join[{{"i", "j", "k", "plus_lo", "plus_hi", "minus_lo", "minus_hi"}},
  (Join[#, fields[Extract[intervals, #]],
    fields[Extract[intervals, {#[[1]], opposite[[#[[2]]]], #[[3]]}]]] &) /@ triples];
written = Export[FileNameJoin[{Directory[], "mix_orbits_face_intervals.csv"}], output, "CSV"];
If[written === $Failed || ! FileExistsQ[written], Exit[1]];
Print["CSV records: ", Length[output] - 1];
