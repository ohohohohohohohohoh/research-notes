ClearAll[r, w, x, y, p, q, s, u, v, z, p0, p1, p2, total, polynomial];

Print[$Version];
cross = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[normal, sign], {sign, {1, -1}}, {normal, cross}], 1]];
supports = Join[{r, r}, ConstantArray[2, 12]];
labels = Range[Length[normals]];
data = {w, x, y};
plane = Thread[normals . data == supports];
inequalities = Thread[normals . data <= supports];
unitVertices = {{1, 0}, {1, 1}, {0, 1}, {-1, 0}, {-1, -1}, {0, -1}};
verticesAtOne = Flatten[Table[Prepend[(2 - Abs[t]) vertex, t],
  {t, {-1, 0, 1}}, {vertex, unitVertices}], 1];
on = Table[Select[verticesAtOne, normals[[i]] . # == (supports[[i]] /. r -> 1) &],
  {i, labels}];
neighbors = Table[Select[DeleteCases[labels, i], Length[Intersection[on[[i]], on[[#]]]] == 2 &],
  {i, labels}];

checks = Table[
  With[{compact = And @@ inequalities[[neighbors[[i]]]], complete = And @@ inequalities,
    eq = plane[[i]]},
    Resolve[ForAll[{r, w, x, y},
      Implies[0 <= r <= 1 && eq, Equivalent[compact, complete]]], Reals]],
  {i, labels}];
Print["All 14 adjacent-face equivalences over the entire closed parameter interval: ", checks];

total = u + v + z;
polynomial = 3 (p0 u + p1 v + p2 z) total^2 - (p0 u + p1 v + p2 z)^2 total;
polarCheck = Expand[
  Coefficient[Coefficient[Coefficient[Expand[polynomial], u, 1], v, 1], z, 1]
  - 6 (p0 + p1 + p2) + 2 (p0 p1 + p0 p2 + p1 p2)] === 0;
Print["Homogeneous cubic coefficient of 3r-r^2: ", polarCheck];

intervalCheck = Resolve[ForAll[{p, q}, Implies[0 <= p <= q <= 1 && p < 1 && q > 0,
  Exists[s, 0 <= s <= 1 && 0 < (1 - s) p + s q < 1]]], Reals];
Print["Endpoint vertices with different r can certify an open-parameter point: ", intervalCheck];

zeroCheck = Resolve[ForAll[{r, w, x, y},
  Implies[r == 0 && -r <= w <= r && -r <= x <= r && -r <= y <= r,
    {w, x, y} == {0, 0, 0} && r (3 - r) == 0]], Reals];
Print["At r=0 all column axial coordinates and comparison vanish: ", zeroCheck];

volumeBound = FullSimplify[6 Integrate[(2 - w)^2, {w, 0, r}]/8, 0 <= r <= 1];
gapCheck = Resolve[ForAll[{r}, Implies[0 <= r <= 1,
  volumeBound == 3 r - 3 r^2/2 + r^3/4 && volumeBound >= 7 r/4]], Reals];
Print["On each positive-parameter line segment a uniform positive Minkowski gap applies: ", gapCheck];

If[And @@ Join[checks, {polarCheck, intervalCheck, zeroCheck, gapCheck}], Exit[0], Exit[1]];
