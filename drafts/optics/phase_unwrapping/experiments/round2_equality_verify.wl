Clear["Global`*"];
threshold = (901-61 Sqrt[61])/216;
pStar = (Sqrt[61]-7)/12;
reference = {{1,1/2+pStar,1/2-pStar},{-2 pStar,3/2-pStar,1/2},
  {2 pStar,1/2+2 pStar,3/2+pStar}};

normals = Join[{{1,0,0},{-1,0,0}},
  Flatten[Table[Prepend[z v,s]/2, {s,{-1,1}}, {z,{-1,1}},
    {v,{{1,0},{0,1},{1,-1}}}], 2]];
transformations = Flatten[Table[
  {{sign,0,0},{0,entries[[1]],entries[[2]]},{0,entries[[3]],entries[[4]]}},
  {sign,{-1,1}}, {entries,Tuples[Range[-1,1],4]}], 1];
symmetries = Select[transformations,
  Abs[Det[#]] == 1 && Sort[normals . #] === Sort[normals] &];

failed = False;
singletons = {};
empty = {};
check[claim_, description_] := If[!TrueQ[claim],
  Print["FAILED: ",description]; failed = True];

reconstruct[basis_] := Module[{moves, vectors, bounds, gauge},
  moves = Select[
    Table[{s,RootReduce[Inverse[s . reference] . basis]}, {s,symmetries}],
    MatrixQ[#[[2]],IntegerQ] && Abs[Det[#[[2]]]] == 1 &];
  check[Length[moves]>0,"no equivalent lattice found"];
  check[Abs[Det[basis]] == threshold // FullSimplify,"equality basis determinant"];
  bounds = Floor[RootReduce[Abs[Inverse[basis]] . {1,2,2}]];
  vectors = DeleteCases[Tuples[Range[-#, #] & /@ bounds], {0,0,0}];
  gauge = Min[Map[Max[RootReduce[normals . basis . #]] &, vectors]];
  check[gauge == 1,"equality basis admissibility"];
  Print["  full lattice coefficient box: ",bounds,
    "; nonzero vectors: ",Length[vectors],"; exact min gauge: ",gauge];
  Print["  symmetry and integer change: ",If[moves === {},{},First[moves]]];
];

extractPoint[branch_,vars_] := Module[{relations, substitutions = {}, right, value},
  relations = If[Head[branch] === And,List @@ branch,{branch}];
  Do[
    right = Cases[relations, rel_Equal /; First[rel] === variable :> Last[rel]];
    If[Length[right] != 1,Return[$Failed]];
    value = RootReduce[First[right] /. substitutions];
    If[!TrueQ[Element[value,Algebraics] && Element[value,Reals]],Return[$Failed]];
    AppendTo[substitutions,variable -> value],
    {variable,vars}];
  vars /. substitutions
];

equality[id_,vars_,domain_,det_,basis_] := Module[{locus,points,pointConditions,branches,reconstructed},
  Print["checking ",id];
  locus = Reduce[domain && det == threshold, vars, Reals];
  If[locus === False, Print["  Reduce: False"]; AppendTo[empty,id]; Return[]];
  branches = If[Head[locus] === Or,List @@ locus,{locus}];
  points = DeleteDuplicates[extractPoint[#,vars] & /@ branches];
  If[MemberQ[points,$Failed] || Length[points] != 1,
    check[False,"not a unique real algebraic point in " <> id]; Return[]];
  pointConditions = Or @@ ((And @@ Thread[vars == #]) & /@ points);
  check[Resolve[ForAll[Evaluate[vars],Equivalent[locus,pointConditions]],Reals],
    "point reconstruction equivalence in " <> id];
  AppendTo[singletons,id];
  Do[
    Print["  exact point: ",FullSimplify[point]];
    reconstructed = RootReduce[basis /. Thread[vars -> point]];
    Print["  exact basis: ",FullSimplify[reconstructed]];
    reconstruct[reconstructed],
    {point,points}];
];

Print[$Version];
Print["number of tested body symmetries: ",Length[symmetries]];
check[Length[symmetries] == 24,"unexpected number of body symmetries"];
Get["experiments/round2_equality_cells.wl"];
Print["empty equality loci: ",empty];
Print["singleton equality loci: ",singletons];
check[Length[empty] + Length[singletons] == 7,"unexpected number of cells"];
Print["all equality checks pass: ",!failed];
If[failed,Exit[1]];
