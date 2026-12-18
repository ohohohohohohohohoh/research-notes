Print["Wolfram Language ", $Version];
orbitRows = Rest[Import["mix_orbits_U3.csv", "CSV"]];
nonemptyRows = (#["faces"] &) /@ Import["mix_type3_cells.json", "RawJSON"];
crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[n, sign], {sign, {1, -1}}, {n, crossNormals}], 1]];
support = Join[{r, r}, ConstantArray[2, 12]];
contactRoots = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {0, 1, 1},
  {1, 0, 1}, {1, 1, 0}, {1, 1, 1}};
entries = Join[Array[z, 9], {r}];
basis = Partition[Most[entries], 3];
contactVectors = contactRoots . basis;
halfSpaces[vectors_] :=
  And @@ Flatten[(Thread[normals . # <= support] &) /@ vectors];
contacts[faces_, vectors_] :=
  And @@ Thread[MapThread[Dot, {normals[[faces]], vectors}] == support[[faces]]];
allHalfSpaces = halfSpaces[contactVectors];
target = r <= 1/2 && z[1] == r && z[4] == -r && z[7] == 0 &&
  z[8] == 2 && r <= z[9]/2 <= 1 - r && z[2] + z[5] == -z[9] &&
  z[3] + z[6] == 2 - z[9];

verifyOne[faces_] := Module[{expected, affine, coefficients, augmented, rref,
    pivots, free, rules, body, feasible, outside},
  expected = MemberQ[nonemptyRows, faces];
  affine = MapThread[Dot, {normals[[faces]], contactVectors}] - support[[faces]];
  coefficients = Normal[CoefficientArrays[affine, entries]];
  augmented = MapThread[Append, {coefficients[[2]], -coefficients[[1]]}];
  rref = Select[RowReduce[augmented], AnyTrue[#, # != 0 &] &];
  If[AnyTrue[rref, Most[#] == ConstantArray[0, 10] &], Return[! expected]];
  pivots = (First[FirstPosition[Most[#], 1]] &) /@ rref;
  free = Complement[Range[10], pivots];
  rules = MapThread[#1 -> (Last[#2] - #2[[free]] . entries[[free]]) &,
    {entries[[pivots]], rref}];
  body = (0 < r < 1 && allHalfSpaces) /. rules;
  feasible = With[{variables = entries[[free]], constraints = body},
    Resolve[Exists[variables, constraints], Reals]];
  If[feasible =!= expected, Return[False]];
  If[! expected, Return[True]];
  outside = With[{variables = entries[[free]],
      constraints = body && Not[target /. rules]},
    Resolve[Exists[variables, constraints], Reals]];
  outside === False
];

verdicts = verifyOne /@ orbitRows;
violations = Pick[orbitRows, verdicts, False];
Print["Orbit feasibility and all affine determinant conditions: ",
  Count[verdicts, True], "/", Length[orbitRows]];
Print["Feasible open-interval orbits: ", Length[nonemptyRows]];
If[violations =!= {}, Print["Failed rows: ", violations]];

determinant = FullSimplify[
  Det[{{1, x1, x2}, {-1, -2 a - x1, 2 - 2 a - x2}, {0, 2, 2 a}}]];
detCheck = FullSimplify[determinant == -3 - 4 (a - 1/2)^2, Element[a, Reals]];
Print["Physical determinant: ", determinant, " and completed square verified: ", detCheck];

witness = {{r, -1/2, 1/2}, {-r, -1/2, 1/2}, {0, 2, 1}};
witnessFaces = {1, 2, 3, 2, 1, 5, 4};
witnessVectors = contactRoots . witness;
witnessCheck = With[{constraints = halfSpaces[witnessVectors] &&
    contacts[witnessFaces, witnessVectors]},
  Resolve[ForAll[r, Implies[0 < r <= 1/2, constraints]], Reals]];
Print["One fixed physical basis witnesses determinant 3 for all 0<r<=1/2: ",
  witnessCheck];

q = 1 - r/6;
shearDet = Det[{{1, 0, 0}, {1/3, 2 q, q}, {2/3, q, 2 q}}];
height[n1_, n2_] := Max[Abs[2 n1 + n2], Abs[n1 + 2 n2], Abs[n1 - n2]];
shortSearchBoundCheck = Resolve[ForAll[{n1, n2}, Implies[
  Abs[2 n1 + n2] <= 2 && Abs[n1 + 2 n2] <= 2,
  Abs[n1] <= 2 && Abs[n2] <= 2]], Reals];
shortPairs = Select[Tuples[Range[-2, 2], 2], 0 < height @@ # <= 2 &];
shortPairCheck = And @@ ((height @@ # == 2 && Mod[# . {1, 2}, 3] != 0) & /@ shortPairs);
gapCheck = FullSimplify[shearDet == 3 q^2 && 0 < shearDet < 3 &&
  2 q + r/3 == 2 && 3 q > 2, 0 < r < 1];
Print["Shear comparator (finite search bound, short-vector residues, gap): ",
  {shortSearchBoundCheck, shortPairCheck, gapCheck}, "; short coefficient pairs: ", shortPairs];

If[Length[orbitRows] == 1517 && Length[nonemptyRows] == 21 &&
    And @@ verdicts && detCheck && witnessCheck &&
    shortSearchBoundCheck && shortPairCheck && gapCheck, Exit[0], Exit[1]];
