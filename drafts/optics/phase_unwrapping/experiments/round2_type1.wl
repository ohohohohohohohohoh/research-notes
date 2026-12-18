(* Exact exclusion of sub-G0 Type I critical determinants. *)

directory = DirectoryName[$InputFileName];
argumentList = Rest[$ScriptCommandLine];
inputFile = If[Length[argumentList] >= 1, First[argumentList],
  SelectFirst[{"round2_orbits_U1.csv", "phase_unwrapping/experiments/round2_orbits_U1.csv",
    FileNameJoin[{directory, "round2_orbits_U1.csv"}]}, FileExistsQ, "round2_orbits_U1.csv"]];

normals = Join[{{1, 0, 0}, {-1, 0, 0}}, Flatten[
  Table[Prepend[z, s], {s, {1, -1}}, {z, {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}}}], 1]];
supports = Join[{1, 1}, ConstantArray[2, 12]];
contacts = Join[IdentityMatrix[3], {{0, 1, -1}, {-1, 0, 1}, {1, -1, 0}}];
extraContacts = {{-1, 1, 1}, {1, -1, 1}, {1, 1, -1}};
target = (901 - 61 Sqrt[61])/216;

check[condition_, message_] := If[! TrueQ[condition], Print["ERROR: ", message]; Exit[1]];
check[7/4 < target < 2, "incorrect determinant corridor"];
sectionArea = Area[Polygon[{{-2, -2}, {0, -2}, {2, 0}, {2, 2}, {0, 2}, {-2, 0}}]];
volume = 2 sectionArea Integrate[(1 - tau/2)^2, {tau, 0, 1}];
check[sectionArea === 12 && volume === 14, "incorrect Minkowski volume bound"];
rankOneDeterminant = Expand[Det[Array[entry, {3, 3}] +
  tau Outer[Times, Array[left, 3], Array[right, 3]]]];
check[Exponent[rankOneDeterminant, tau] === 1, "rank-one determinant restriction is not affine"];
form[normal_, coef_] := Flatten[Outer[Times, normal, coef]];

affineEliminate[rows_, rhs_, variables_] := Module[
  {n = Length[variables], reduced, pivots, free, values},
  If[rows === {}, Return[{{}, variables}]];
  If[n == 0, Return[If[AllTrue[rhs, # == 0 &], {{}, {}}, $Failed]]];
  reduced = RowReduce[Join[rows, List /@ rhs, 2]];
  If[MemberQ[reduced, Join[ConstantArray[0, n], {1}]], Return[$Failed]];
  reduced = Select[reduced, AnyTrue[Most[#], # != 0 &] &];
  pivots = (First@FirstPosition[Most[#], _?(# != 0 &)] &) /@ reduced;
  free = Complement[Range[n], pivots];
  values = (#1[[-1]] - If[free == {}, 0, #1[[free]] . variables[[free]]] &) /@ reduced;
  {Thread[variables[[pivots]] -> values], variables[[free]]}
];

coefficientEliminate[polys_, variables_] := Module[{arrays, constant},
  If[polys === {}, Return[{{}, variables}]];
  If[variables === {},
    Return[If[AllTrue[polys, # == 0 &], {{}, {}}, $Failed]]];
  arrays = Normal /@ CoefficientArrays[polys, variables];
  check[Length[arrays] <= 2, "attempt to eliminate nonlinear equalities"];
  constant = First[arrays];
  affineEliminate[If[Length[arrays] == 1, ConstantArray[0, {Length[polys], Length[variables]}], arrays[[2]]],
    -constant, variables]
];

(* For D = v w^T, D is tangent iff (n_i.v)(w.c_i) = 0 for all i.
   Enumerate w spaces defined by all subsets of the six coefficients. *)
rightSpaces = DeleteDuplicates[
  (If[# === {}, IdentityMatrix[3],
    With[{space = NullSpace[contacts[[#]]]}, If[space === {}, {}, RowReduce[space]]]] &) /@ Subsets[Range[6]]];
rightSpaces = DeleteCases[rightSpaces, {}];
rankOneSources = ({#, Select[Range[6], Function[i, AnyTrue[# . contacts[[i]], # != 0 &]]]} &) /@ rightSpaces;
normalNull[ids_] := normalNull[ids] = If[ids === {}, IdentityMatrix[3], NullSpace[normals[[ids]]]];

rankOneSpan[facets_, freePositions_] := Module[{rows, v},
  rows = Flatten[
    Table[
      v = normalNull[Sort[DeleteDuplicates[facets[[right[[2]]]]]]];
      Flatten[Table[form[vi, wi][[freePositions]], {vi, v}, {wi, right[[1]]}], 1],
      {right, rankOneSources}], 1];
  If[rows == {}, {}, Select[RowReduce[rows], AnyTrue[#, # != 0 &] &]]
];

interval[p_] := (7/4 <= p < target || -target < p <= -7/4);
nonZero[p_] := p =!= 0;
equalities[polys_] := And @@ (# == 0 & /@ polys);
isLinear[p_, vars_] := vars === {} || Length[CoefficientArrays[{p}, vars]] <= 2;

(* A real symmetric matrix is PSD iff every principal minor is nonnegative. *)
psdConstraints[h_] := And @@ ((Det[h[[#, #]]] >= 0 &) /@ Rest[Subsets[Range[Length[h]]]]);

onBody[basis_, coefficient_] := And @@ Thread[normals . basis . coefficient <= supports];
outsideInterior[basis_, coefficient_] := Or @@ Thread[normals . basis . coefficient >= supports];
resolveExists[vars_, condition_] := If[vars === {}, Resolve[condition, Reals],
  With[{x = vars, c = condition}, Resolve[Exists[x, c], Reals]]];

doCase[facets_] := Module[
  {eq, variables, affine, free, basis, poly, gradient, hessian, span, projected, condition,
    linear, forced, values, valuePolys, keep, result, determinantValue, c, rejected = {}, firstDim},
  variables = Array[x, 9];
  eq = MapThread[form, {normals[[facets]], contacts}];
  affine = affineEliminate[eq, supports[[facets]], variables];
  If[affine === $Failed, Return[{"inconsistent-affine"}]];
  free = affine[[2]];
  firstDim = Length[free];
  basis = Partition[variables /. affine[[1]], 3];
  check[Expand[eq . Flatten[basis]] === supports[[facets]], {"bad contact parametrization", facets}];
  poly = Expand[Det[basis]];
  gradient = Select[D[poly, {free}], nonZero];
  hessian = D[poly, {free, 2}];
  span = rankOneSpan[facets, Flatten[FirstPosition[variables, #] & /@ free]];
  If[span =!= {},
    projected = Expand[span . hessian . Transpose[span]];
    If[! FreeQ[projected, Alternatives @@ free], Return[{"cubic-on-flat-directions", firstDim}]];
    forced = DeleteDuplicates[Select[Flatten[Expand[hessian . Transpose[span]]], nonZero]];
    affine = coefficientEliminate[forced, free];
    If[affine === $Failed, Return[{"inconsistent-curvature", firstDim}]];
    basis = basis /. affine[[1]];
    poly = Expand[poly /. affine[[1]]];
    gradient = DeleteDuplicates[Select[Expand[gradient /. affine[[1]]], nonZero]];
    hessian = Expand[hessian /. affine[[1]]];
    free = affine[[2]];
  ];
  While[True,
    linear = Select[gradient, isLinear[#, free] &];
    If[linear === {}, Break[]];
    affine = coefficientEliminate[linear, free];
    If[affine === $Failed, Return[{"inconsistent-linear-gradient", firstDim}]];
    basis = basis /. affine[[1]];
    poly = Expand[poly /. affine[[1]]];
    gradient = DeleteDuplicates[Select[Expand[gradient /. affine[[1]]], nonZero]];
    hessian = Expand[hessian /. affine[[1]]];
    free = affine[[2]];
  ];
  If[FreeQ[poly, Alternatives @@ free],
    values = {poly};
    If[resolveExists[{}, interval[poly]] === False, Return[{"constant-outside", firstDim}]],
    valuePolys = TimeConstrained[GroebnerBasis[Append[gradient, poly - determinantValue],
      Join[free, {determinantValue}], MonomialOrder -> Lexicographic], 10, $Aborted];
    If[valuePolys =!= $Aborted,
      valuePolys = Select[valuePolys, FreeQ[#, Alternatives @@ free] &];
      keep = resolveExists[{determinantValue}, equalities[valuePolys] && interval[determinantValue]];
      If[keep === False,
        Return[{"eliminated-critical-values", firstDim, AnyTrue[{target, -target},
          Function[endpoint, AllTrue[valuePolys, RootReduce[# /. determinantValue -> endpoint] === 0 &]]]}]];
    ];
    values = valuePolys;
  ];
  condition = equalities[gradient] &&
    And @@ (onBody[basis, #] & /@ contacts) &&
    And @@ (outsideInterior[basis, #] & /@ extraContacts);
  If[condition === False, Return[{"inconsistent-contact-or-admissibility", firstDim}]];
  Do[
    c = condition && 7/4 <= s poly < target;
    result = TimeConstrained[resolveExists[free, c], 15, $Aborted];
    If[result =!= False,
      c = c && psdConstraints[s hessian];
      result = TimeConstrained[resolveExists[free, c], 40, $Aborted];
      If[result =!= False, AppendTo[rejected, {s, result}]];
    ],
    {s, {1, -1}}];
  If[rejected === {}, {"eliminated-real-feasibility", firstDim, Length[free]},
    {"UNRESOLVED", firstDim, Length[free], rejected, values,
      InputForm[{basis, poly, gradient, hessian, free}]}]
];

(* Independent endpoint control for the known attaining Type I basis. *)
pStar = (Sqrt[61] - 7)/12;
knownBasis = {{1, 1/2 + pStar, 1/2 - pStar}, {-2 pStar, 3/2 - pStar, 1/2},
  {2 pStar, 1/2 + 2 pStar, 3/2 + pStar}};
knownFacets = {1, 3, 4, 8, 10, 6};
knownRows = MapThread[form, {normals[[knownFacets]], contacts}];
knownTangents = Partition[#, 3] & /@ NullSpace[knownRows];
check[RootReduce[Det[knownBasis] - target] === 0, "known Type I determinant"];
check[RootReduce[knownRows . Flatten[knownBasis] - supports[[knownFacets]]] === ConstantArray[0, 6],
  "known Type I contact labels"];
check[AllTrue[contacts, resolveExists[{}, onBody[knownBasis, #]] === True &] &&
  AllTrue[extraContacts, resolveExists[{}, outsideInterior[knownBasis, #]] === True &], "known Type I admissibility"];
check[AllTrue[knownTangents, RootReduce[Coefficient[Expand[Det[knownBasis + tau #]], tau]] === 0 &],
  "known Type I tangent stationarity"];
Print["Exact endpoint control: known Type I basis has six contacts, admissible test vectors, and stationary determinant G0."];

check[FileExistsQ[inputFile], {"input CSV not found", inputFile}];
table = Import[inputFile, "CSV"];
check[First[table] == {"f1", "f2", "f3", "f4", "f5", "f6"}, "unexpected U1 columns"];
cases = Rest[table];
check[AllTrue[cases, Length[#] == 6 && AllTrue[#, IntegerQ[#] && 1 <= # <= 14 &] &], "unexpected face labels"];
check[Length[cases] == Length[DeleteDuplicates[cases]], "duplicate U1 orbit representatives"];
Print["Input U1 orbits: ", Length[cases], "; ", $Version];
summary = Association[];
unresolved = {};
endpoints = {};
Do[
  result = doCase[cases[[i]]];
  AssociateTo[summary, First[result] -> Lookup[summary, First[result], 0] + 1];
  If[First[result] == "UNRESOLVED",
    Print["UNRESOLVED ", i, " ", cases[[i]], ": ", result]; AppendTo[unresolved, cases[[i]]]];
  If[First[result] == "eliminated-critical-values" && TrueQ[result[[3]]], AppendTo[endpoints, cases[[i]]]];
  If[Mod[i, 100] == 0, Print["Progress ", i, "/", Length[cases], " ", summary]],
  {i, Length[cases]}];
Print["Exact outcomes: ", summary];
Print["Orbits with G0 or -G0 among algebraic critical values: ", endpoints];
Print["Unresolved cases: ", unresolved];
If[unresolved != {}, Exit[2]];
Print["All supplied Type I assignments exclude admissible local minima with determinant below G0."];
