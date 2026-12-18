(* Complete exact integer configuration check for a 3D centrally symmetric
   admissible body with distinct nonzero mod-2 contact classes.
   The dimension and determinant curvature checks use real variables. *)
ClearAll["Global`*"];

Print[$Version];
failures = 0;
check[label_, value_] := (
  Print[label, " = ", ToString[value, InputForm]];
  If[!TrueQ[value], failures++; Exit[1]]
);

entries = Array[m, {3, 3}];
series = Expand[Det[IdentityMatrix[3] + s entries]];
check["first determinant derivative at the identity",
  Expand[Coefficient[series, s] - Tr[entries]] === 0];
check["second determinant derivative at the identity",
  Expand[2 Coefficient[series, s, 2] - Tr[entries]^2 + Tr[entries . entries]] === 0];
sym = {{v1, v3, v4}, {v3, v2, v5}, {v4, v5, -v1 - v2}};
check["symmetric trace-free dimension and quadratic identity",
  MatrixRank[Normal[CoefficientArrays[Flatten[sym], {v1, v2, v3, v4, v5}][[2]]]] == 5 &&
  Expand[Tr[sym]] === 0 &&
  Expand[Tr[sym . sym] - (v1^2 + v2^2 + (v1 + v2)^2 + 2 (v3^2 + v4^2 + v5^2))] === 0];
check["nonzero symmetric trace-free direction has negative curvature",
  Resolve[ForAll[{v1, v2, v3, v4, v5},
    Implies[v1^2 + v2^2 + v3^2 + v4^2 + v5^2 > 0, Tr[sym . sym] > 0]], Reals]];

u = Array[uu, 3];
v = Array[vv, 3];
w = Array[ww, 3];
n = Array[nn, 3];
check["one support row is dependent at a centroid contact",
  Expand[n . entries . ((u + v + w)/3) -
    (n . entries . u + n . entries . v + n . entries . w)/3] === 0];

dualHexagon = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
exposing = {{2, 1}, {1, 2}, {-1, 1}, {-2, -1}, {-1, -2}, {1, -1}};
check["all six transverse dual vertices have exposing directions",
  And @@ MapIndexed[Function[{direction, index}, With[{dot = dualHexagon . direction, i = First[index]},
    dot[[i]] > Max[Delete[dot, i]]]], exposing]];
check["order-five centered residue obstruction",
  AllTrue[Range[-2, 2], Abs[#] + Min[Mod[2 #, 5], Mod[-2 #, 5]] <= 3 &]];
check["sum of the order-two and order-three residues is order six with small magnitude",
  And @@ (Min[Mod[#, 1], Mod[-#, 1]] == 1/6 & /@ {1/2 + 1/3, 1/2 - 1/3})];

units = IdentityMatrix[3];
parities = {{1, 1, 0}, {1, 0, 1}, {0, 1, 1}, {1, 1, 1}};
signs = Tuples[{{1}, {-1, 1}, {-1, 1}}];
canonical[point_] := If[SelectFirst[point, # != 0 &, 1] >= 0, point, -point];
pairAllowed[a_, b_] := GCD @@ Cross[a, b] == 1;

triangle[points_] := Module[{index, sums, center},
  index = Abs[Det[points]];
  Switch[index,
    0, If[MemberQ[canonical /@ {points[[1]] + points[[2]], points[[1]] - points[[2]]}, Last[points]], 0, $Failed],
    1 | 2, 0,
    3, sums = (# . points &) /@ signs;
       center = SelectFirst[sums, AllTrue[#, Mod[#, 3] == 0 &] &, $Failed];
       If[center === $Failed, $Failed, canonical[center/3]],
    _, $Failed
  ]
];

possibleExtra = Select[Tuples[Range[-3, 3], 3], Function[point,
  canonical[point] === point && MemberQ[parities, Mod[point, 2]] &&
  AllTrue[units, pairAllowed[point, #] &] &&
  AllTrue[Subsets[units, {2}], triangle[Prepend[#, point]] =!= $Failed &]
]];
options = (Select[possibleExtra, Function[point, Mod[point, 2] === #]] &) /@ parities;
check["candidate counts by unoccupied parity", (Length /@ options) === {14, 14, 14, 16}];

pool = Join[units, Flatten[options, 1]];
indexOptions = TakeList[Range[4, Length[pool]], Length /@ options];
pairTable = Table[pairAllowed[pool[[i]], pool[[j]]], {i, Length[pool]}, {j, Length[pool]}];
triangleInfo[ids_] := triangleInfo[ids] = triangle[pool[[ids]]];
valid[candidate_] := Module[{points = pool[[candidate]], pairs, triangles},
  pairs = Subsets[candidate, {2}];
  If[!AllTrue[pairs, Extract[pairTable, #] &], Return[False]];
  triangles = Subsets[candidate, {3}];
  AllTrue[triangles, Function[triple, With[{info = triangleInfo[triple]},
    info === 0 || (info =!= $Failed && MemberQ[points, info])]]]
];

testTypes[points_] := Module[{types = {}, choices, pairs},
  choices = Select[Subsets[points, {3}], Abs[Det[#]] == 1 &];
  Do[
    pairs = Subsets[MapThread[Times, {choice, orientation}], {2}];
    If[AllTrue[pairs, MemberQ[points, canonical[Subtract @@ #]] &], AppendTo[types, 1]];
    If[AllTrue[pairs, MemberQ[points, canonical[Plus @@ #]] &],
      AppendTo[types, If[MemberQ[points, canonical[orientation . choice]], 3, 2]]],
    {choice, choices}, {orientation, signs}];
  Union[types]
];

enumerate[count_] := Module[{result = {}, cases},
  Do[
    cases = (Join[{1, 2, 3}, #] &) /@ Tuples[indexOptions[[pick]]];
    result = Join[result, Select[cases, valid]],
    {pick, Subsets[Range[4], {count - 3}]}];
  pool[[#]] & /@ result
];

six = enumerate[6];
seven = enumerate[7];
sixTypes = testTypes /@ six;
sevenTypes = testTypes /@ seven;
Print["Six pairs: ", Counts[sixTypes]];
Print["Seven pairs: ", Counts[sevenTypes]];
check["counts of all configurations surviving exact arithmetic filters", {Length[six], Length[seven]} === {260, 236}];
check["every seven-pair configuration has a unimodular test basis", AllTrue[sevenTypes, # =!= {} &]];

untestedSix = Pick[six, (# === {} &) /@ sixTypes, True];
check["number of six-pair configurations without a test basis", Length[untestedSix] == 180];
check["each untested six-pair configuration has an index-three triangle and its centroid contact",
  AllTrue[untestedSix, Function[points, AnyTrue[Subsets[points, {3}], Function[triple,
    Abs[Det[triple]] == 3 && MemberQ[points, triangle[triple]]]]]]];
check["the centroid of an index-three triangle is distinct from all three pairs",
  AllTrue[untestedSix, Function[points, AllTrue[Select[Subsets[points, {3}], Abs[Det[#]] == 3 &],
    Function[triple, !MemberQ[triple, triangle[triple]]]]]]];
Print["All exact checks passed."];
