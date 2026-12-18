ClearAll[ell, q, rho, kappa, range, delta, u, x, y, a1, a2, n, constructionMatrix,
  row, m, basis, improvedMatrix, improvedRow, improvedBasis, test, wrapCollisionQ];

test[name_, result_] := Module[{},
  Print[name, ": ", ToString[result, InputForm]];
  If[result =!= True, Exit[1]]
];

Print[$Version];

m = {{2, 1}, {1, 2}};
constructionMatrix[ell_] := {{2 ell + 1, 1 - ell}, {-ell, 2 ell - 1}};
row[ell_] := {0, ell};
improvedMatrix[ell_] := {{3 ell + 1, -ell}, {-ell, 3 ell - 1}};
improvedRow[ell_] := {ell, ell};

test["optical determinant and constants",
  FullSimplify[1/((kappa range/(2 Pi)) (delta range/Pi)^2) ==
    (2 Pi)^3/(4 kappa delta^2 range^3) &&
    (2 Pi)^3/(4 kappa)/(25/12) == 3 (2 Pi)^3/(25 kappa) &&
    (2 Pi)^3/(4 kappa)/2 == (2 Pi)^3/(8 kappa) &&
    (2 Pi)^3/(4 kappa)/(7/4) == (2 Pi)^3/(7 kappa),
    kappa > 0 && range > 0 && delta > 0]];

test["section gauge from projected square",
  Resolve[ForAll[{x, y}, Equivalent[
    Exists[u, Abs[u] <= 1 && Abs[x + u] <= 1 && Abs[y + u] <= 1],
    Abs[x] <= 2 && Abs[y] <= 2 && Abs[x - y] <= 2]], Reals]];

test["section areas and body volume",
  FullSimplify[4 (1 + a1 + a2) == 4 (
    Det[{{1, 0}, {0, 1}}] + Det[{{1, 0}, {a1, a2}}] +
    Det[{{a1, a2}, {0, 1}}]) &&
    24 Integrate[(1 - u/2)^2, {u, 0, 1}] == 14, a1 > 0 && a2 > 0]];

test["noncentral lateral face",
  Resolve[ForAll[{u, y}, Equivalent[
    0 <= u <= 1 && Abs[2 - u] <= 2 - u && Abs[y] <= 2 - u &&
      Abs[2 - u - y] <= 2 - u, 0 <= u <= 1 && 0 <= y <= 2 - u]], Reals] &&
    {0, 0} + {1, 1} =!= {1, 0} + {0, 2}];

test["cube contraction and critical-determinant comparison factors",
  Resolve[ForAll[{a1, x, y}, Implies[0 < a1 <= 1 && Abs[x] <= 1 && Abs[y] <= 1,
    Abs[((1 + a1)/2) x - ((1 - a1)/2) y] <= 1]], Reals] &&
  FullSimplify[((1 + a1)/2) x - ((1 - a1)/2) y - a1 y == ((1 + a1)/2) (x - y)] &&
  FullSimplify[(kappa + a)^2/(4 kappa) == a + (kappa - a)^2/(4 kappa), kappa > 0]];

test["change of reference-channel coordinates",
  FullSimplify[
    With[{first = (q a1 - wrap1)/rho, second = (q a2 - wrap2)/rho},
      (wrap1/a1 - q)/rho == -first/a1 &&
      (wrap1 a2/a1 - wrap2)/rho == second - (a2/a1) first &&
      wrap1/(a1 range) == q/range - (rho/(a1 range)) first &&
      Abs[Det[{{-1/a1, 0}, {-a2/a1, 1}}]] == 1/a1],
    a1 > 0 && rho > 0 && range > 0]];

basis = {{1, 1/3, 2/3}, {0, 0, 0}, {0, 0, 0}};
basis[[2 ;; 3, 2 ;; 3]] = (5/6) m;
test["candidate lattice determinant", Det[basis] == 25/12];

shortVectors = Select[Tuples[Range[-2, 2], 2],
  # != {0, 0} && Max[Join[Abs[m . #], {Abs[#[[1]] - #[[2]]]}]] <= 2 &];
test["six shortest transverse vectors and nonzero residue classes",
  Sort[shortVectors] == Sort[{{1, 0}, {-1, 0}, {0, 1}, {0, -1}, {1, -1}, {-1, 1}}] &&
    And @@ (Mod[{1, 2} . #, 3] != 0 & /@ shortVectors) &&
    And @@ (Max[Join[Abs[m . #], {Abs[#[[1]] - #[[2]]]}]] == 2 & /@ shortVectors)];

test["construction determinant and cyclic quotient generator",
  FullSimplify[Det[constructionMatrix[ell]] == 3 ell^2 + ell - 1 &&
    Det[constructionMatrix[ell]] row[ell] . Inverse[constructionMatrix[ell]] . {1, 1} ==
      Det[constructionMatrix[ell]] + 1 &&
    Inverse[constructionMatrix[ell]] . {1, 1} ==
      {3 ell - 2, 3 ell + 1}/Det[constructionMatrix[ell]],
    ell >= 1 && Element[ell, Integers]]];

test["construction exact lattice basis limits",
  Limit[row[ell] . Inverse[constructionMatrix[ell]], ell -> Infinity] == {1/3, 2/3} &&
    Limit[5 ell Inverse[constructionMatrix[ell]]/2, ell -> Infinity] == (5/6) m &&
    Limit[1 + Inverse[constructionMatrix[ell]] . {1, 1}, ell -> Infinity] == {1, 1} &&
    Limit[Det[constructionMatrix[ell]]/(3 ell^2), ell -> Infinity] == 1];

improvedBasis = {{1, 1/2, 1/2}, {0, 3/2, 1/2}, {0, 1/2, 3/2}};
test["improved determinant and four shortest transverse vectors",
  With[{m1 = {{3, 1}, {1, 3}}},
    Det[improvedBasis] == 2 &&
      Sort[Select[Tuples[Range[-1, 1], 2],
        # != {0, 0} && Max[Join[Abs[m1 . #], {2 Abs[#[[1]] - #[[2]]]}]] <= 3 &]] ==
      Sort[{{1, 0}, {-1, 0}, {0, 1}, {0, -1}}]]];

test["improved construction algebra and exact lattice basis limits",
  FullSimplify[Det[improvedMatrix[ell]] == 8 ell^2 - 1 &&
    Det[improvedMatrix[ell]] improvedRow[ell] . Inverse[improvedMatrix[ell]] . {1, 1} ==
      Det[improvedMatrix[ell]] + 1 &&
    Inverse[improvedMatrix[ell]] . {1, 1} ==
      {4 ell - 1, 4 ell + 1}/Det[improvedMatrix[ell]],
    ell >= 1 && Element[ell, Integers]] &&
  Limit[improvedRow[ell] . Inverse[improvedMatrix[ell]], ell -> Infinity] == {1/2, 1/2} &&
  Limit[4 ell Inverse[improvedMatrix[ell]], ell -> Infinity] == {{3/2, 1/2}, {1/2, 3/2}} &&
  Limit[Det[improvedMatrix[ell]]/(8 ell^2), ell -> Infinity] == 1];

(* With kappa = 1, distance s, u = s/(2 Pi), and h = Pi/4,
   a collision requires u > 1/4. All endpoints below are exact rationals. *)
wrapCollisionQ[matrix_, waveError_, upper_] := Module[
  {waveNumbers, intervals, width, lower = 1/4},
  waveNumbers = Prepend[1 + Inverse[matrix] . {1, 1}, 1];
  width = 2 waveError upper;
  intervals = {{lower, upper}};
  Do[
    intervals = Flatten[Table[
      With[{left = interval[[1]], right = interval[[2]]},
        Table[{Max[left, (wrap - width)/(k - waveError)],
          Min[right, (wrap + width)/(k + waveError)]},
          {wrap, Ceiling[k left - width], Floor[k right + width]}]],
      {interval, intervals}], 1];
    intervals = Select[intervals, #[[1]] <= #[[2]] && #[[2]] > lower &];
    If[intervals == {}, Return[False]],
    {k, waveNumbers}];
  intervals != {}
];

test["exact finite positive-margin examples",
  And @@ Table[
    ! wrapCollisionQ[constructionMatrix[ell], 1/(15 ell^3), (9/4) ell^2] &&
    ! wrapCollisionQ[improvedMatrix[ell], 1/(64 ell^3), 6 ell^2],
    {ell, {4, 8, 16, 32}}]];

Print["All checks passed."];
