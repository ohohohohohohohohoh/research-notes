(* Allow execution from the project root or the experiments directory. *)
If[!FileExistsQ["round2_equality_cells.wl"] &&
  FileExistsQ["experiments/round2_equality_cells.wl"], SetDirectory["experiments"]];
Print[$Version];
check[label_, condition_] := If[! TrueQ[condition], Print["FAIL: ", label]; Exit[1]];
root[rr_] := 2 (2 - rr)/(12 - 5 rr + Sqrt[144 - 96 rr + 13 rr^2]);
f[rr_, u_] := (6 - 2 rr + rr u) (2 - rr u + 2 rr u^2)/4;
known[rr_] := With[{d = root[rr]}, FullSimplify[
  {{1, (1 + d)/2, (1 - d)/2}, {-rr d, 2 - rr (1 + d)/2, 1 - rr/2},
   {rr d, 1 - rr/2 + rr d, 2 - rr (1 - d)/2}}]];
pointExists[vars_, condition_] := With[{v = vars, c = condition}, Resolve[Exists[v, c], Reals]];

compareWinner[id_, rr_, vars_, domain_, signedDet_, physicalBasis_] := Module[
  {d, target, x, y, z, u, s, zeta, contactChart, gap, factor, solve, point},
  d = FullSimplify[root[rr]];
  target = FullSimplify[f[rr, d]];
  x = physicalBasis[[1, 2]]; y = physicalBasis[[1, 3]]; z = physicalBasis[[2, 3]];
  {u, s, zeta} = {x - y, x + y - 1, z - 1 + rr (x + y)/2};
  contactChart = {{1, x, y}, {rr (1 - 2 x), 2 - rr x, z},
    {rr (1 - 2 y), 2 - z - 2 rr y, 2 - rr y}};
  check[id <> " original contact chart", Expand[physicalBasis - contactChart] == ConstantArray[0, {3, 3}]];
  check[id <> " determinant chart", Expand[Det[physicalBasis] - signedDet] == 0];
  check[id <> " time constraint", pointExists[vars, domain && (u < -2 || u > 2)] === False];
  factor = rr (12 - 5 rr + 2 rr (u + 2 d))/4;
  gap = zeta^2 + rr (1 - rr u/2) s^2 + factor (u - d)^2;
  check[id <> " square gap identity", FullSimplify[signedDet - target - gap == 0]];
  check[id <> " first and second square factors", FullSimplify[
    rr (1 - rr a/2) >= 0 && rr (12 - 5 rr + 2 rr (a + 2 d))/4 > 0,
    -2 <= a <= 2 && Element[a, Reals]]];
  check[id <> " strict second factor at u=d", FullSimplify[rr (1 - rr d/2) > 0]];
  solve = Solve[And @@ Thread[Flatten[physicalBasis] == Flatten[known[rr]]], vars, Reals];
  check[id <> " canonical point is unique in chart", Length[solve] == 1];
  point = FullSimplify[vars /. First[solve]];
  check[id <> " canonical point lies in closed cell", FullSimplify[domain /. First[solve]]];
  check[id <> " point reconstruction", RootReduce[physicalBasis /. First[solve]] == RootReduce[known[rr]]];
  Print["r=", rr, " ", id, " singleton coordinates ", InputForm[point]];
];

oneSingletons = {}; oneEmpty = {};
equality[id_, vars_, domain_, signedDet_, physicalBasis_] := Module[{result},
  If[StringStartsQ[id, "U1.282."],
    compareWinner[id, 1, vars, domain, signedDet, physicalBasis];
    AppendTo[oneSingletons, id],
    result = pointExists[vars, domain && signedDet == f[1, root[1]]];
    check[id <> " exact equality empty", result === False];
    AppendTo[oneEmpty, id];
    Print["r=1 ", id, " equality empty: ", result]]
];
Get["round2_equality_cells.wl"];
check["pure endpoint coverage", Length[oneSingletons] == 4 && Length[oneEmpty] == 3];

winnerRecord = SelectFirst[(ImportString[#, "RawJSON"] &) /@ Import["mix_cells_U1.jsonl", "Lines"],
  Lookup[#, "id"] == 210 &];
check["mixed winner labels", winnerRecord["labels"] == {1, 3, 4, 8, 10, 6}];
section[records_, rr_] := Module[{data, on, below, above, cut},
  data = (Rest[#]/First[#] &) /@ records;
  on = Most /@ Select[data, Last[#] == rr &];
  below = Select[data, Last[#] < rr &];
  above = Select[data, Last[#] > rr &];
  cut[left_, right_] := Most[((Last[right] - rr) left + (rr - Last[left]) right) /
    (Last[right] - Last[left])];
  Sort[DeleteDuplicates[Join[on, Flatten[Table[cut[p, q], {p, below}, {q, above}], 1]]]]
];

columnChart[records_, rr_, variables_] := Module[
  {vs, origin, directions, rows, pivots, rowReduced, coefficients, entries},
  vs = section[records, rr];
  origin = First[vs];
  directions = (# - origin &) /@ vs;
  rows = Select[RowReduce[directions], # =!= ConstantArray[0, 9] &];
  pivots = (First[FirstPosition[#, v_ /; v != 0]] &) /@ rows;
  check["Section dimension equals input chart", Length[pivots] == Length[variables]];
  coefficients = Inverse[rows[[All, pivots]]] . rows;
  entries = origin + (variables - origin[[pivots]]) . coefficients;
  rowReduced = Transpose[Partition[entries, 3]];
  check["Exact chart vertex reconstruction",
    And @@ ((Expand[entries /. Thread[variables -> #[[pivots]]]] == #) & /@ vs)];
  rowReduced
];

halfSingletons = {}; halfEmpty = {};
decide[id_, rr_, vars_, domain_, signedDet_] := Module[{index, scaledBasis, physicalBasis, result},
  check["isolated fixed-column query", rr == 1/2];
  If[StringStartsQ[id, "U1.210."],
    index = ToExpression[Last[StringSplit[id, "."]]] + 1;
    scaledBasis = columnChart[winnerRecord["pending"][[index]], rr, vars];
    check[id <> " storage sign", Expand[Det[scaledBasis] - signedDet] == 0];
    physicalBasis = DiagonalMatrix[{1/rr, 1, 1}] . scaledBasis;
    compareWinner[id, rr, vars, domain, signedDet/rr, physicalBasis];
    AppendTo[halfSingletons, id],
    result = pointExists[vars, domain && signedDet < rr f[rr, 1/6]];
    check[id <> " strictly stronger rational bound", result === False &&
      FullSimplify[f[rr, 1/6] > f[rr, root[rr]]]];
    AppendTo[halfEmpty, id];
    Print["r=1/2 ", id, " strict next bound empty: ", result]]
];
halfCalls = Select[Import["mix_counter_fixed_cells.wl", "Lines"],
  StringContainsQ[#, RegularExpression["^decide\\[\"[^\"]+\",1/2,"]] &];
check["mixed half-section coverage", Length[halfCalls] == 7];
Scan[ToExpression, halfCalls];
check["mixed half-section equality split", Length[halfSingletons] == 4 && Length[halfEmpty] == 3];

sevenCells = Import["mix_type3_cells.json", "RawJSON"];
topVertex = {1/2, -1/2, 1/2, -1/2, -1/2, 1/2, 0, 2, 1, 1/2};
check["seven-contact cell count", Length[sevenCells] == 21];
Do[
  vertices = Map[ToExpression, cell["vertices"], {2}];
  check["seven-contact restricted fiber",
    Max[vertices[[All, 10]]] == 1/2 && Select[vertices, Last[#] == 1/2 &] == {topVertex}],
  {cell, sevenCells}];
Print["All 21 mixed seven-contact cells have the same singleton fiber at r=1/2."];
Print["All fixed equality and degeneration checks passed."];
