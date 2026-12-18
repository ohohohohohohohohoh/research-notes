ClearAll["Global`*"];

failureCount = 0;
check[label_, statement_] := Module[{result = statement},
  Print[label, ": ", ToString[result, InputForm]];
  If[result =!= True, failureCount++];
];

(* Dimensionless real parameters 0 <= lo <= hi <= 1/2.
   The axial and horizontal multipliers s,r are strictly positive. *)
scaleDomain = 0 <= lo <= hi <= 1/2 && 0 < s <= 1 && 0 < r <= 1 &&
  r (1 - lo) <= 1 - hi s;
check["Scaled section inclusion", Resolve[ForAll[{lo, hi, s, r, u},
  Implies[scaleDomain && 0 <= u <= 1, r (1 - lo u) <= 1 - hi s u]], Reals]];
check["Volume derivative along the active side", FullSimplify[
  D[s (1 - hi s)^2/(1 - lo)^2, s] == (1 - hi s) (1 - 3 hi s)/(1 - lo)^2,
  0 <= lo <= hi <= 1/2 && 0 <= s <= 1]];

(* When checking optimality, combine with lo,hi>0 only for branches that divide by them. *)
regions = {hi <= 1/3, lo >= 1/3, lo <= 1/3 <= hi};
witness = {{1, (1 - hi)/(1 - lo)}, {lo/hi, 1}, {1/(3 hi), 2/(3 (1 - lo))}};
maxVolume = {((1 - hi)/(1 - lo))^2, lo/hi, 4/(27 hi (1 - lo)^2)};
Do[
  With[{bounds = 0 <= lo <= hi <= 1/2 && regions[[i]],
      target = maxVolume[[i]], attain = Thread[{s, r} -> witness[[i]]]},
    check["Attainment, region " <> ToString[i], Resolve[ForAll[{lo, hi},
      Implies[bounds, (scaleDomain && s r^2 == target) /. attain]], Reals]];
    check["Maximum, region " <> ToString[i], Resolve[ForAll[{lo, hi, s, r},
      Implies[bounds && scaleDomain, s r^2 <= target]], Reals]];
  ], {i, Length[regions]}];
check["Lipschitz constant 9 from scale comparison", Resolve[ForAll[{lo, hi},
  Implies[0 <= lo <= hi <= 1/2, And @@ MapThread[
    Implies[#1, 1 - #2 <= 3 (hi - lo)] &, {regions, maxVolume}]]], Reals]];

gHalf = (901 - 61 Sqrt[61])/216;
volumeBound = 3 Integrate[(1 - lo u)^2, {u, 0, 1}];
check["Volume lower bound expression", Expand[volumeBound] == 3 - 3 lo + lo^2];
layerBasis = {{1, 1/3, 2/3}, {0, 2 (1 - lo/3), 1 - lo/3},
  {0, 1 - lo/3, 2 (1 - lo/3)}};
layerBound = Factor[Det[layerBasis]];
check["Shifted-layer covolume", Expand[layerBound - 3 (1 - lo/3)^2] == 0];
firstShell = Reduce[Element[{n, m}, Integers] &&
  Max[Abs[2 n + m], Abs[n + 2 m], Abs[n - m]] < 3, {n, m}];
expectedShell = LogicalExpand[(n == -1 && (m == 0 || m == 1)) ||
  (n == 0 && (m == -1 || m == 0 || m == 1)) || (n == 1 && (m == -1 || m == 0))];
check["All planar points with gauge below 3/2", Resolve[ForAll[{n, m},
  Equivalent[firstShell, expectedShell]], Reals]];
check["Nonzero first-shell points have nonzero axial residue", Resolve[ForAll[{n, m},
  Implies[firstShell && (n != 0 || m != 0), Max[Abs[2 n + m], Abs[n + 2 m], Abs[n - m]] == 2 &&
    (n + 2 m == -2 || n + 2 m == -1 || n + 2 m == 1 || n + 2 m == 2)]], Reals]];
check["Second planar shell remains outside the shrunken section", Resolve[
  ForAll[lo, Implies[0 <= lo <= 1/2, (1 - lo/3) 3/2 > 1]], Reals]];
check["Prism and pure-drift comparison slopes", {D[volumeBound, lo] /. lo -> 0,
    D[layerBound, lo] /. lo -> 0, D[gHalf/(2 lo), lo] /. lo -> 1/2} == {-3, -2, -2 gHalf}];

(* Test the previously derived U1 candidate without enumerating any contact sets. *)
q[c_] := (-12 + 5 c + Sqrt[144 - 96 c + 13 c^2])/(6 c);
candidate[c_, d_] := (6 - 2 c + c d) (2 - c d + 2 c d^2)/4;
check["Interior algebraic candidate matches both endpoint values", {
  Limit[candidate[c, q[c]], c -> 0, Direction -> "FromAbove"],
  FullSimplify[candidate[1, q[1]]]} == {3, gHalf}];
endpointDerivatives = FullSimplify[{
  2 Limit[D[candidate[c, q[c]], c], c -> 0, Direction -> "FromAbove"],
  2 (D[candidate[c, q[c]], c] /. c -> 1)}];
Print["U1 candidate one-sided derivatives (lambda): ", ToString[endpointDerivatives, InputForm]];
check["Endpoint derivative intervals are disjoint", FullSimplify[
  -3 < endpointDerivatives[[1]] < endpointDerivatives[[2]] < 0]];
check["U1 candidate strict convexity proved exactly", FullSimplify[
  D[candidate[c, q[c]], {c, 2}] > 0, 0 < c < 1]];
check["U1 candidate obeys the universal local comparison", FullSimplify[
  D[candidate[c, q[c]], c] <= 0 &&
  D[candidate[c, q[c]], c] >= -candidate[c, q[c]]/(1 - c/2) &&
  D[candidate[c, q[c]], c] >= -candidate[c, q[c]]/c, 0 < c < 1]];

Exit[If[failureCount == 0, 0, 1]];
