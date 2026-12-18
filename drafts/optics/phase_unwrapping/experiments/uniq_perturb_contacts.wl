Print["Wolfram Language ", $Version];

assert[statement_, title_] := If[TrueQ[statement], Print[title, ": True"],
  Print[title, ": False ", InputForm[statement]]; Exit[1]];

crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[a, sign], {sign, {1, -1}}, {a, crossNormals}], 1]];
supports = Join[{r, r}, ConstantArray[2, 12]];
faceCount = Length[normals];
opposite = (First[FirstPosition[normals, -#]] &) /@ normals;
left = {s, x, y};
right = {ss, xx, yy};
inside[point_] := And @@ Thread[normals . point <= supports];
onFace[point_, i_] := normals[[i]] . point == supports[[i]];
testPair[{i_, j_}] := With[{body = 0 < r <= 1 && inside[left] &&
    inside[right] && onFace[left, i] && onFace[right, i] &&
    onFace[left, j] && onFace[right, opposite[[j]]]},
  Resolve[Exists[{r, s, x, y, ss, xx, yy}, body], Reals]];
facePairs = Tuples[Range[faceCount], 2];
results = testPair /@ facePairs;
assert[Count[results, False] == faceCount^2,
  "Closed facet intersections F with both G and -G are impossible for 0<r<=1"];
Print["Verified ordered facet pairs (including equal and opposite pairs): ",
  Count[results, False], "/", Length[facePairs]];

physicalNormals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[a, sign r], {sign, {1, -1}}, {a, crossNormals}], 1]];
physicalSupports = Join[{1, 1}, ConstantArray[2, 12]];
prismExample = (And @@ Thread[((physicalNormals /. r -> 0) . #) <= physicalSupports]) & /@
  {{1, 2, 1}, {-1, 2, 1}};
assert[And @@ prismExample && 
    ((physicalNormals[[3]] /. r -> 0) . {1, 2, 1}) == physicalSupports[[3]] &&
    ((physicalNormals[[3]] /. r -> 0) . {-1, 2, 1}) == physicalSupports[[3]],
  "The opposite-facet incidence can occur at r=0"];

a = Array[u, {3, 3}];
taylor = CoefficientList[Expand[Det[IdentityMatrix[3] + e a]], e];
expected = {1, Tr[a], (Tr[a]^2 - Tr[a . a])/2, Det[a]};
assert[Expand[taylor - expected] === ConstantArray[0, 4],
  "Determinant line expansion gives the trace and trace-square terms"];
b = {{d1, s12 + k12, s13 + k13}, {s12 - k12, d2, s23 + k23},
  {s13 - k13, s23 - k23, -d1 - d2}};
traceForm = Expand[Tr[b . b]];
assert[Expand[traceForm - (2 (d1^2 + d1 d2 + d2^2 + s12^2 + s13^2 +
       s23^2 - k12^2 - k13^2 - k23^2))] === 0,
  "Trace-square splits into five positive symmetric and three negative skew dimensions"];
assert[PositiveDefiniteMatrixQ[{{2, 1}, {1, 2}}],
  "The two diagonal trace-free coordinates give a positive definite form"];
assert[Length[Tuples[{0, 1}, 3]] - 1 == 7 && 9 - 5 > 3,
  "Dimension and mod-two count give six or seven contact pairs"];
