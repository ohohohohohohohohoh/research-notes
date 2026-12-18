ClearAll[r, c, x, y, H, gauge];
Print[$Version];
check[label_, result_] := (Print[label, ": ", result]; If[! TrueQ[result], Exit[1]]);
H[{z1_, z2_}] := Max[Abs[z1], Abs[z2], Abs[z1 - z2]];
gauge[{t_, z1_, z2_}] := Max[Abs[t], (r Abs[t] + H[{z1, z2}])/2];

reflection = {{1, 0}, {1, -1}};
crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
check["Reflection preserves the transverse body and first coordinate",
  Sort[crossNormals . reflection] == Sort[crossNormals] && First[reflection] == {1, 0}];

assumptions = Element[{r, c, x, y}, Reals] && 0 < r <= 1 && 0 <= c <= 2;
check["Opposite caps imply zero third time",
  Reduce[-1 <= 1 + x <= 1 && -1 <= -1 + x <= 1, x, Reals] === (x == 0)];
check["Each transverse contact has second coordinate at most minus r",
  FullSimplify[Abs[y + 2] <= 2 - r \[Implies] y <= -r, assumptions]];
check["Second-coordinate and exterior signs force the sum contact facet",
  FullSimplify[H[{x, y}] == x - y, assumptions && x + c > 2 && y <= -2 r]];
check["Exterior slope is at most 3 minus 2r",
  FullSimplify[Min[2 - 2 r + c, 4 - 2 r - c] <= 3 - 2 r, assumptions]];
det = Expand[Det[Transpose[{{1, u, v}, {-1, x - u, y - v}, {0, c, 2}}]]];
check["Determinant in the original time coordinate", det == 2 x - c y];
check["Determinant gap identity at the contact", Expand[(det /. y -> x - 2) - 3 -
  ((2 - c) (x - (2 - c)) + (c - 1)^2)] == 0];
check["Absolute determinant strictly exceeds three",
  FullSimplify[(det /. y -> x - 2) > 3, assumptions && x + c > 2]];

example = {{1, 1 - r, -r}, {-1, 1 - r, -r}, {0, 1, 2}};
contacts = Join[example, Total /@ Subsets[example, {2}]];
check["Example satisfies all six boundary contacts",
  FullSimplify[And @@ Thread[(gauge /@ contacts) == 1], 0 < r < 1/2]];
check["Example has a strictly exterior total sum",
  FullSimplify[{1, 1, 0} . DiagonalMatrix[{r, 1, 1}] . Total[example] > 2, 0 < r < 1/2]];
check["Example is nonsingular with determinant 4 minus 2r",
  FullSimplify[Det[Transpose[example]] == 4 - 2 r && 4 - 2 r > 3, 0 < r < 1/2]];

approaching = {{1, x/2, (x - 2)/2}, {-1, x/2, (x - 2)/2}, {0, 1, 2}};
approachingContacts = Join[approaching, Total /@ Subsets[approaching, {2}]];
approachingAssumptions = Element[{r, x}, Reals] && 0 < r < 1/2 && 1 < x <= 2 - 2 r;
check["The type-II infimum family has six boundary contacts",
  FullSimplify[And @@ Thread[(gauge /@ approachingContacts) == 1], approachingAssumptions]];
check["The type-II infimum family has strictly exterior total sum",
  FullSimplify[{1, 1, 0} . DiagonalMatrix[{r, 1, 1}] . Total[approaching] > 2,
    approachingAssumptions]];
check["The type-II infimum of the family is three",
  FullSimplify[Det[Transpose[approaching]] == x + 2, approachingAssumptions] &&
  Limit[Det[Transpose[approaching]], x -> 1, Direction -> "FromAbove"] == 3];

planar = {{1, 1}, {-1, 2}};
check["Reference lattice determinant and index condition", Det[planar] == 3 &&
  Mod[Total[planar], 3] == {0, 0}];
check["The sole point of the index-three planar lattice with H below two is zero",
  Select[Tuples[Range[-1, 1], 2], H[#] < 2 && Mod[Total[#], 3] == 0 &] == {{0, 0}}];
Print["All exact geometric checks passed."];
