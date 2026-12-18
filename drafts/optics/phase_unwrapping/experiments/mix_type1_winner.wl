(* Exact scalar minimization and admissibility of the distinguished U1 orbit.
   Original height t is real and |t|<=1. 0<r=2 lambda<=1. *)
ClearAll["Global`*"];
failed = 0;
check[label_, result_] := (
  Print[label, " = ", ToString[result, InputForm]];
  If[!TrueQ[result], failed++]
);
exists[vars_, statement_] := With[{v = vars, q = statement}, Resolve[Exists[v, q], Reals]];
domain = 0 < r <= 1;

family = {{1, x, y}, {r (1 - 2 x), 2 - r x, z}, {r (1 - 2 y), 2 - z - 2 r y, 2 - r y}};
oldDet = Expand[Det[family]];
stationaryZ = (2 - r x - r y)/2;
f = 3 - r + r (r - 2) diff/2 + r (12 - 5 r) diff^2/4 + r^2 diff^3/2;
quadratic = 3 r diff^2 + (12 - 5 r) diff + r - 2;
completed = f + r (1 - r diff/2) sum^2 + (z - stationaryZ)^2;
check["determinant square completion",
  Expand[(oldDet - completed) /. {x -> (1 + sum + diff)/2, y -> (1 + sum - diff)/2}] === 0];
check["sum coefficient on the entire contact range",
  exists[{r, diff}, domain && -2 <= diff <= 2 && r (1 - r diff/2) < 0] === False];
check["scalar derivative",
  Expand[D[f, diff] - r quadratic/2] === 0];
check["negative derivative on [-2,0]",
  exists[{r, diff}, domain && -2 <= diff <= 0 && quadratic >= 0] === False];
check["strict increase of derivative factor on [0,2]",
  exists[{r, diff}, domain && 0 <= diff <= 2 && D[quadratic, diff] <= 0] === False];
check["positive derivative factor at 1/4",
  exists[{r}, domain && (quadratic /. diff -> 1/4) <= 0] === False];
check["positive determinant on [0,1/4]",
  exists[{r, diff}, domain && 0 <= diff <= 1/4 && f <= 0] === False];

dStar = 2 (2 - r)/(12 - 5 r + Sqrt[144 - 96 r + 13 r^2]);
check["scalar minimizer lies in (0,1/4)",
  FullSimplify[0 < dStar < 1/4, domain]];
check["scalar minimizer solves the stationary equation",
  FullSimplify[(quadratic /. diff -> dStar) == 0, domain]];
check["endpoint r=1",
  FullSimplify[(f /. diff -> dStar /. r -> 1) == (901 - 61 Sqrt[61])/216]];

scaled = DiagonalMatrix[{r, 1, 1}] .
  (family /. {x -> (1 + diff)/2, y -> (1 - diff)/2, z -> 1 - r/2});
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[z0, s], {s, {1, -1}}, {z0, {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}}}], 1]];
supports = Join[{r, r}, ConstantArray[2, 12]];
vectors = Join[IdentityMatrix[3], {{0, 1, -1}, {-1, 0, 1}, {1, -1, 0}}];
extra = {{-1, 1, 1}, {1, -1, 1}, {1, 1, -1}};
labels = {1, 3, 4, 8, 10, 6};
check["six scaled contact plane identities",
  Expand[MapThread[normals[[#1]] . scaled . #2 &, {labels, vectors}] - supports[[labels]]] === ConstantArray[0, 6]];
checks = Join[
  (And @@ Thread[normals . scaled . # <= supports] &) /@ vectors,
  (Or @@ Thread[normals . scaled . # >= supports] &) /@ extra];
check["six contacts and three extra admissibility vectors over the whole subfamily",
  AllTrue[checks, exists[{r, diff}, domain && 0 <= diff <= 1/4 && ! #] === False &]];

Print["Stationary scalar: ", dStar];
Print["Original-coordinate determinant: ", f];
If[failed > 0, Quit[1]];
Print["All exact U1 winning-orbit checks passed."];
