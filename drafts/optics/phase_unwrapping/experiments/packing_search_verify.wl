ClearAll[basis, gauge, certificate, pp];

basis[p_] := {
  {1, 1/2 + p, 1/2 - p},
  {-2 p, 3/2 - p, 1/2},
  {2 p, 1/2 + 2 p, 3/2 + p}
};

gauge[{t_, z1_, z2_}] := Max[Abs[t], (Abs[t] + Max[Abs[z1], Abs[z2], Abs[z1-z2]])/2];

certificate[matrix_] := Module[{det, bounds, candidates, levels},
  det = Det[matrix];
  If[det == 0, Return[$Failed]];
  bounds = Floor[Abs[Inverse[matrix]] . {1, 2, 2}];
  candidates = DeleteCases[Tuples[Range[-#, #] & /@ bounds], {0, 0, 0}];
  levels = gauge[matrix . #] & /@ candidates;
  <|"determinant" -> det, "coefficient bounds" -> bounds,
    "candidate count" -> Length[candidates], "minimum gauge" -> Min[levels],
    "contacts" -> Pick[candidates, levels, 1]|>
];

Print[$Version];
Print["family determinant: ", Factor[Det[basis[pp]]]];
Print["rational examples:"];
rational = AssociationMap[certificate[basis[#]] &, {0, 1/16, 1/15}];
KeyValueMap[Print[#1, " -> ", #2] &, rational];
If[!AllTrue[Values[rational], #["minimum gauge"] >= 1 &] ||
    rational[1/15]["determinant"] >= 2, Exit[1]];

familyInterval = 0 <= pp <= 1/8;
inverseBoxBound = FullSimplify[Abs[Inverse[basis[pp]]] . {1, 2, 2}, familyInterval];
familyBounds = Resolve[ForAll[pp,
  Implies[familyInterval, And @@ Thread[inverseBoxBound < 3]]], Reals];
familyCandidates = DeleteCases[Tuples[Range[-2, 2], 3], {0, 0, 0}];
familyAdmissible = AllTrue[familyCandidates,
  Function[vector, Reduce[familyInterval && gauge[basis[pp] . vector] < 1, pp, Reals] === False]];
familyMinimum = FullSimplify[Minimize[{Det[basis[pp]], familyInterval}, pp, Reals]];
Print["uniform basis coefficient bounds: ", familyBounds];
Print["uniform admissibility on 0 <= p <= 1/8: ", familyAdmissible];
Print["minimum in this one-parameter family: ", familyMinimum];
Print["decimal approximation: ", N[familyMinimum]];
If[!TrueQ[familyBounds && familyAdmissible], Exit[1]];
