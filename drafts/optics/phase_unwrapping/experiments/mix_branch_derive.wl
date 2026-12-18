(* Exact symbolic derivation for the continuation of the U1 orbit. *)
base = {{1, x, y}, {c (1 - 2 x), 2 - c x, z},
  {c (1 - 2 y), 2 - z - 2 c y, 2 - c y}};
det = Expand[Det[base]];
zRule = First[Solve[D[det, z] == 0, z]];
transverseDet = Factor[det /. zRule];
symmetryCoordinates = {x -> (1 + sum + difference)/2, y -> (1 + sum - difference)/2};
reducedDet = Expand[transverseDet /. symmetryCoordinates];
Print["B: ", base];
Print["det: ", Factor[det]];
Print["z-stationary rule: ", zRule];
Print["det after z elimination: ", Factor[reducedDet]];
Print["sum gradient: ", Factor[D[reducedDet, sum]]];
Print["difference gradient: ", Factor[D[reducedDet, difference]]];
Print["balanced stationary solutions: ", FullSimplify[
  Solve[(D[reducedDet, difference] /. sum -> 0) == 0, difference], 0 < c <= 1]];
Print["unbalanced elimination: ", Factor[Resultant[D[reducedDet, sum]/sum,
  D[reducedDet, difference], sum]]];
variables = Array[slack, 6];
{r1, r2, r3, r4, r5, r6} = variables;
chart = {
  {1 + r1, x, y},
  {c (1 + r1 - 2 x) + r2 - r6, 2 - c x + r2, z},
  {c (1 + r1 - 2 y) + r3 - r5, 2 - z - 2 c y + r2 + r3 - r4, 2 - c y + r3}
};
rule = {x -> (1 + dd)/2, y -> (1 - dd)/2, z -> 1 - c/2};
zeroSlack = Thread[variables -> 0];
branch = chart /. zeroSlack /. rule;
multis = Factor /@ (D[Det[chart], {variables}] /. zeroSlack /. rule);
Print["candidate B: ", branch];
Print["candidate det: ", Factor[Det[branch]]];
Print["slack derivatives: ", multis];
Print["transverse inverse cofactors: ", Map[Factor, Transpose[Table[
  (-1)^(i + j) Det[branch[[DeleteCases[Range[3], i], DeleteCases[Range[3], j]]]],
  {i, 3}, {j, 3}]], {2}]];
