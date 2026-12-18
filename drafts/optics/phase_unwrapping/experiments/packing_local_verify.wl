ClearAll[p, uu, vv, ww, ss1, ss2, ss3, ss4, ss5, ss6, rectangularBasis];

pStar = (Sqrt[61]-7)/12;
slacks = {ss1, ss2, ss3, ss4, ss5, ss6};
tangents = {uu, vv, ww};
zeroSlacks = Thread[slacks -> 0];
point = Join[Thread[tangents -> {pStar, pStar, 0}], zeroSlacks];

rectangularBasis = {
  {1+ss1, 1/2+uu, 1/2-vv},
  {ss1+ss2-ss4-2 uu, 3/2-uu+ss2, 1/2+ww},
  {ss1+ss3-ss5+2 vv, 1/2+2 vv+ss2+ss3-ww-ss6, 3/2+vv+ss3}
};
bStar = rectangularBasis /. point;
determinant = Expand[Det[rectangularBasis]];

normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[z r,s]/2, {s, {-1, 1}}, {z, {-1, 1}},
    {r, {{1,0},{0,1},{1,-1}}}], 2]];
(* Include one representative for each opposite pair. *)
contactVectors = {{1,0,0},{0,1,0},{0,0,1},{1,-1,0},{1,0,-1},{0,1,-1}};
contactNormals = {{1,0,0},{1,1,0}/2,{1,0,1}/2,{1,-1,0}/2,{1,0,-1}/2,{1,1,-1}/2};
coordinatesCheck = FullSimplify[
  MapThread[#1 . rectangularBasis . #2 &, {contactNormals, contactVectors}] ==
    1 + slacks/{1,2,2,2,2,2}];
coordinatesRank = MatrixRank[Outer[D, Flatten[rectangularBasis], Join[tangents, slacks]]];
coefficientBox = RootReduce[Abs[Inverse[bStar]] . {1,2,2}];
boxCheck = AllTrue[coefficientBox, TrueQ[FullSimplify[# < 3]] &];
candidates = DeleteCases[Tuples[Range[-2,2],3], {0,0,0}];
otherVectors = Complement[candidates, contactVectors, -contactVectors];
otherMinimum = Min[Map[Max[RootReduce[normals . bStar . #]] &, otherVectors]];
contactGauge = MapThread[FullSimplify[#1 . bStar . #2] &, {contactNormals, contactVectors}];
individualGaps = MapThread[
  1 - Max[RootReduce[DeleteCases[normals, #1] . bStar . #2]] &,
  {contactNormals, contactVectors}];

stationary = RootReduce[(D[determinant, #] & /@ tangents) /. point];
multiplier = RootReduce[(D[determinant, #] & /@ slacks) /. point];
hessian = RootReduce[Table[D[determinant, x, y], {x,tangents}, {y,tangents}] /. point];
minors = RootReduce[Table[Det[hessian[[1;;i,1;;i]]], {i,Length[tangents]}]];

Print[$Version];
Print["active affine coordinate check: ", coordinatesCheck];
Print["full coordinate rank: ", coordinatesRank];
Print["coefficient bound strictly below 3: ", boxCheck, " ", N[coefficientBox]];
Print["finite vectors outside the contact set: ", Length[otherVectors]];
Print["minimum gauge among other vectors: ", FullSimplify[otherMinimum], " = ", N[otherMinimum]];
Print["contact gauge values: ", contactGauge];
Print["gaps to next support normals: ", FullSimplify[individualGaps], " = ", N[individualGaps]];
Print["tangent gradient: ", stationary];
Print["slack derivatives: ", FullSimplify[multiplier], " = ", N[multiplier]];
Print["tangent Hessian: ", FullSimplify[hessian]];
Print["tangent Hessian leading principal minors: ", FullSimplify[minors], " = ", N[minors]];

strict = TrueQ[coordinatesCheck && coordinatesRank == 9 && boxCheck &&
  otherMinimum > 1 && contactGauge == ConstantArray[1,6] &&
  Min[individualGaps] > 0 && stationary == {0,0,0} &&
  Min[multiplier] > 0 && Min[minors] > 0];
Print["strict local minimum certificate: ", strict];
If[!strict, Exit[1]];
