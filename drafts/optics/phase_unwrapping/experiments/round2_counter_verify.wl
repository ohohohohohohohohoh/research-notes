ClearAll[gauge];
gauge[{t_, z1_, z2_}] := Max[Abs[t], (Abs[t] + Max[Abs[z1], Abs[z2], Abs[z1-z2]])/2];

normals = Join[{{1,0,0},{-1,0,0}},
  Flatten[Table[Prepend[z r,s]/2, {s,{-1,1}}, {z,{-1,1}},
    {r,{{1,0},{0,1},{1,-1}}}], 2]];
p = (Sqrt[61]-7)/12;
reference = {{1,1/2+p,1/2-p},{-2 p,3/2-p,1/2},{2 p,1/2+2 p,3/2+p}};
target = (901-61 Sqrt[61])/216;
symmetry = {{-1,0,0},{0,1,-1},{0,0,-1}};
integerChange = {{0,1,0},{0,0,1},{1,-1,0}};
exactCandidate = RootReduce[symmetry . reference . integerChange];
sampledBasis = {
  {-0.43247905380564006,-0.5675209461943617,-0.567520757062645},
  {-1.067520833980917,0.7974374274669048,0.7974374627620785},
  {-1.56752094619436,1.4324790538056429,-0.6350417801752787}
};
gap = Max[Abs[Flatten[N[exactCandidate]-sampledBasis]]];
box = Floor[RootReduce[Abs[Inverse[exactCandidate]] . {1,2,2}]];
vectors = DeleteCases[Tuples[Range[-#, #] & /@ box], {0,0,0}];
minimumGauge = Min[Map[RootReduce[gauge[exactCandidate . #]] &, vectors]];
determinant = FullSimplify[Det[exactCandidate]];

Print[$Version];
Print["symmetry permutes support normals: ", Sort[normals . symmetry] === Sort[normals]];
Print["integer basis change determinant: ", Det[integerChange]];
Print["reconstructed basis within numeric residual: ", gap];
Print["integer coefficient bounds: ", box, "; number: ", Length[vectors]];
Print["exact shortest gauge: ", minimumGauge];
Print["exact determinant: ", determinant];
passed = TrueQ[minimumGauge == 1 && determinant == target &&
  Sort[normals . symmetry] === Sort[normals] && Det[integerChange] == 1 && gap < 2 10^-7];
Print["exact reconstruction matches reference determinant and validates admissibility: ", passed];
If[!passed, Exit[1]];
