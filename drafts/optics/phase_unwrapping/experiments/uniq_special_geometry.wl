ClearAll[r, d, x, y, z, tau];
Print[$Version];
check[label_, condition_] := If[! TrueQ[condition], Print["FAIL: ", label]; Exit[1]];

crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
faceNormals[rr_] := Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[n, rr sign]/2, {sign, {1, -1}}, {n, crossNormals}], 1]];
rotation = {{0, 1}, {-1, 1}};
reflection = {{0, 1}, {1, 0}};
symmetries = Flatten[Table[
  ArrayFlatten[{{{{sgn}}, {{0, 0}}}, {{{0}, {0}}, MatrixPower[rotation, j] . MatrixPower[reflection, k]}}],
  {sgn, {-1, 1}}, {j, 0, 5}, {k, 0, 1}], 2];
check["body-group count", Length[DeleteDuplicates[symmetries]] == 24];

root[rr_] := 2 (2 - rr)/(12 - 5 rr + Sqrt[144 - 96 rr + 13 rr^2]);
candidate[rr_, dd_] := {{1, (1 + dd)/2, (1 - dd)/2},
  {-rr dd, 2 - rr (1 + dd)/2, 1 - rr/2},
  {rr dd, 1 - rr/2 + rr dd, 2 - rr (1 - dd)/2}};
timeChart[rr_, a_, b_, c_] := {{1, a, b}, {rr (1 - 2 a), 2 - rr a, c},
  {rr (1 - 2 b), 2 - c - 2 rr b, 2 - rr b}};
slackChart[rr_, a_, b_, c_, {q1_, q2_, q3_, q4_, q5_, q6_}] :=
  {{1 + q1, a, b},
   {rr (1 + q1 - 2 a) + q2 - q6, 2 - rr a + q2, c},
   {rr (1 + q1 - 2 b) + q3 - q5, 2 - c - 2 rr b + q2 + q3 - q4, 2 - rr b + q3}};
f[rr_, u_] := (6 - 2 rr + rr u) (2 - rr u + 2 rr u^2)/4;

triads = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {0, 1, -1}, {-1, 0, 1}, {1, -1, 0}};
types3 = Join[IdentityMatrix[3], 1 - IdentityMatrix[3], {{1, 1, 1}}];
twoSided = Sort[Join[triads, -triads]];
crossVertices = {{1, 0}, {1, 1}, {0, 1}, {-1, 0}, {-1, -1}, {0, -1}};

traceMatrix = Array[m, {3, 3}];
tracePolynomial = Expand[Det[IdentityMatrix[3] + tau traceMatrix]];
check["linear determinant coefficient", Expand[Coefficient[tracePolynomial, tau] - Tr[traceMatrix]] == 0];
check["quadratic determinant coefficient", Expand[Coefficient[tracePolynomial, tau, 2] -
  (Tr[traceMatrix]^2 - Tr[traceMatrix . traceMatrix])/2] == 0];
symmetricMatrix = traceMatrix + Transpose[traceMatrix];
check["trace square of a symmetric matrix is the entrywise sum of squares",
  Expand[Tr[symmetricMatrix . symmetricMatrix] - Total[Flatten[symmetricMatrix]^2]] == 0];

Do[
  normals = faceNormals[rr];
  check["symmetries preserve normals",
    And @@ ((Sort[normals . #] == Sort[normals]) & /@ symmetries)];
  dd = FullSimplify[root[rr]];
  B = FullSimplify[candidate[rr, dd]];
  value = FullSimplify[f[rr, dd]];
  check["determinant and positive root", FullSimplify[Det[B] == value &&
    1/8 < dd < 1/6 && 3 rr dd^2 + (12 - 5 rr) dd + rr - 2 == 0]];
  check["strict comparison gaps", FullSimplify[value < f[rr, 1/6] < 3 - rr]];
  Print["r, d, candidate determinant: ", InputForm[{rr, dd, value}]];
  Print["Gap below f(r,1/6) and 3-r: ", InputForm[FullSimplify[{f[rr, 1/6] - value, 3 - rr - value}]]];

  assign = Flatten[Position[RootReduce[normals . B . #], 1, {1}] & /@ triads];
  check["unique active facet on all six signed points", assign == {1, 3, 4, 8, 10, 6}];
  selected = {1, 3, 4, 8, 10, 6};
  secondary = FullSimplify[Min[MapThread[
    1 - Max[Delete[RootReduce[normals . B . #1], #2]] &, {triads, selected}]]];
  check["positive secondary facet gap", FullSimplify[secondary > 0]];
  Print["Smallest alternative-facet deficit: ", InputForm[secondary]];

  cap = 5/4;
  coefficientBox = Floor[RootReduce[cap (Abs[Inverse[B]] . {1, 2, 2})]];
  integers = DeleteCases[Tuples[Range[-#, #] & /@ coefficientBox], {0, 0, 0}];
  values = {#, RootReduce[Max[RootReduce[normals . B . #]]]} & /@ integers;
  check["global admissibility and contact pairs", Min[values[[All, 2]]] == 1 &&
    Sort[Cases[values, {n_, 1} :> n]] == twoSided];
  nextValue = FullSimplify[Min[Last /@ Select[values, Last[#] > 1 &]]];
  check["next shell certified globally", FullSimplify[1 < nextValue < cap]];
  nextVectors = Cases[values, {n_, g_} /; RootReduce[g - nextValue] === 0 :> n];
  Print["Global integer box, first noncontact norm, vectors: ",
    InputForm[{coefficientBox, nextValue, nextVectors}]];
  supportRadius = FullSimplify[Min[1 - 1/nextValue, secondary/2]];
  check["strictly positive structural radius", FullSimplify[supportRadius > 0]];
  Print["Radius excluding new contacts or secondary facets in gauge operator norm: ",
    InputForm[supportRadius]];

  slacks = Array[q, 6];
  slackMatrix = slackChart[rr, x, y, z, slacks];
  param = Join[{x, y, z}, slacks];
  jacobian = Outer[D, Flatten[slackMatrix], param];
  check["nine local coordinates are invertible with unit Jacobian", Abs[Det[jacobian]] == 1];
  contactPoint = Thread[param -> Join[{B[[1, 2]], B[[1, 3]], B[[2, 3]]}, ConstantArray[0, 6]]];
  slackGradient = FullSimplify[(D[Det[slackMatrix], #] & /@ slacks) /. contactPoint];
  check["positive all six slack derivatives", FullSimplify[Min[slackGradient] > 0]];
  localVariables = {ss, uu, ww};
  localX = (1 + ss + uu)/2;
  localY = (1 + ss - uu)/2;
  localZ = ww + 1 - rr (1 + ss)/2;
  tangentDet = Expand[Det[timeChart[rr, localX, localY, localZ]]];
  tangentPoint = Thread[localVariables -> {0, dd, 0}];
  check["zero tangent gradient", FullSimplify[(D[tangentDet, #] & /@ localVariables) /.
      tangentPoint] == {0, 0, 0}];
  tangentHessian = FullSimplify[Outer[D[tangentDet, #1, #2] &, localVariables, localVariables] /.
    tangentPoint];
  check["positive diagonal tangent Hessian", tangentHessian == DiagonalMatrix[Diagonal[tangentHessian]] &&
    FullSimplify[Min[Diagonal[tangentHessian]] > 0]];
  Print["Smallest slack derivative and tangent Hessian diagonal: ",
    InputForm[{FullSimplify[Min[slackGradient]], Diagonal[tangentHessian]}]];

  stabilizer = Select[({#, RootReduce[Inverse[B] . # . B]} &) /@ symmetries,
    MatrixQ[#[[2]], IntegerQ] && Abs[Det[#[[2]]]] == 1 &];
  Print["Stabilizer and integral basis actions: ", InputForm[stabilizer]];
  Print["Stabilizer order and orbit size: ", InputForm[{Length[stabilizer], 24/Length[stabilizer]}]];

  vertices = Flatten[Table[Prepend[(2 - rr Abs[t]) z, t],
    {t, {-1, 0, 1}}, {z, crossVertices}], 1];
  check["The caps are the sole six-vertex facets",
    (Count[vertices . #, 1] & /@ normals) == Join[{6, 6}, ConstantArray[4, 12]]];
  maxTriple = Max[Abs[Det[#]] & /@ Subsets[vertices, {3}]];
  check["triple determinant cap", maxTriple == If[rr == 1, 4, 27/4] &&
    FullSimplify[2 value < maxTriple < 3 value]];
  Print["Maximum triple determinant; cap below three times critical determinant: ",
    InputForm[{maxTriple, FullSimplify[3 value - maxTriple]}]];

  extra = If[rr == 1, Transpose[{{1, 3, 1}, {1, -3, -1}, {-1, 1, 3}}]/2,
    Transpose[{{1, -1/2, 1/2}, {-1, -1/2, 1/2}, {0, 2, 1}}]];
  check["special seven-contact candidate has all seven contacts", And @@
    ((Max[normals . extra . #] == 1) & /@ types3)];
  extraDet = Abs[Det[extra]];
  check["special seven-contact candidate has positive strict determinant gap",
    extraDet == If[rr == 1, 2, 3] && FullSimplify[extraDet > value]];
  Print["Seven-contact det and strict gap: ", InputForm[{extraDet, FullSimplify[extraDet - value]}]];
  ,
  {rr, {1, 1/2}}];
Print["All algebraic, norm and symmetry checks passed."];
