(* Check separation of contact hulls under the body symmetry group. *)
(* The cap and side inequalities have respective supports 1 and 2. *)
capNormal = {1, 0, 0};
sideNormal = {cc, 1, 0};
crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[v, sign cc], {sign, {1, -1}}, {v, crossNormals}], 1]];
supports = Join[{1, 1}, ConstantArray[2, 12]];
base = {{1, (1 + dd)/2, (1 - dd)/2}, {-cc dd, 2 - cc (1 + dd)/2, 1 - cc/2},
  {cc dd, 1 - cc/2 + cc dd, 2 - cc (1 - dd)/2}};
contact = Join[IdentityMatrix[3], {{0, 1, -1}, {-1, 0, 1}, {1, -1, 0}}];
rotation = {{0, 1}, {-1, 1}};
reflection = {{0, 1}, {1, 0}};
symmetries = Flatten[Table[ArrayFlatten[{{{{sgn}}, {{0, 0}}},
  {{{0}, {0}}, MatrixPower[rotation, j] . MatrixPower[reflection, k]}}], {sgn, {-1, 1}},
  {j, 0, 5}, {k, 0, 1}], 2];
points = DeleteDuplicates[Expand /@ Flatten[Table[aa . base . nn, {aa, symmetries}, {nn, contact}], 1]];
capPoints = Select[points, Expand[capNormal . #] === 1 &];
sidePoints = Select[points, Expand[sideNormal . #] === 2 &];
rect = 0 <= cc <= 1 && 1/8 <= dd <= 1/6;
gaugeForms[v_] := MapThread[#1 . v/#2 &, {normals, supports}];
diameterPolynomials[face_] := DeleteDuplicates[Flatten[
  Table[Expand[gaugeForms[a - b]], {a, face}, {b, face}], 2]];
decide[ps_] := Module[{g, result, outcomes = {}},
  Do[
    g = ps[[i]];
    result = With[{f = rect && g >= 1}, Resolve[Exists[{cc, dd}, f], Reals]];
    If[result =!= False, AppendTo[outcomes, {g, result}]],
    {i, Length[ps]}];
  outcomes];
capPolys = diameterPolynomials[capPoints];
sidePolys = diameterPolynomials[sidePoints];
Print["Wolfram version ", $Version];
normalized = MapThread[#1/#2 &, {normals, supports}];
symmetryCheck = Length[DeleteDuplicates[symmetries]] == 24 &&
  AllTrue[symmetries, Sort[Expand[normalized . #]] === Sort[normalized] &];
Print["Body gauge and 24 distinct symmetries: ", symmetryCheck];
Print["Distinct transformed basis contacts: ", Length[points]];
Print["Coordinates on positive cap: ", capPoints];
Print["Coordinates on representative upper side facet: ", sidePoints];
Print["Distinct linear gauge evaluations for cap differences: ", Length[capPolys]];
Print["Distinct linear gauge evaluations for side differences: ", Length[sidePolys]];
capBad = decide[capPolys];
sideBad = decide[sidePolys];
Print["Cap-difference assignments violating gauge < 1: ", capBad];
Print["Side-difference assignments violating gauge < 1: ", sideBad];
Print["Exact strict diameter bound on the whole rectangle: ", capBad === {} && sideBad === {}];
exceptionalIndex = Abs[Det[{{0, 0, 1}, {1, -3, 1}, {1, 0, 0}}]];
Print["Independent contact triple in the only no-test orbit has lattice index: ", exceptionalIndex];
If[!symmetryCheck || capBad =!= {} || sideBad =!= {} || exceptionalIndex =!= 3, Exit[1]];
