(* Exact exclusion of Type I local minima below r (3-r) in scaled coordinates.
   r=2 lambda is real and 0<r<=1. The three columns are real. The
   excluded tuple is the endpoint winning contact orbit. *)
ClearAll["Global`*"];

directory = DirectoryName[$InputFileName];
arguments = Rest[$ScriptCommandLine];
inputFile = If[arguments === {}, FileNameJoin[{directory, "round2_orbits_U1.csv"}], First[arguments]];
winning = {1, 3, 4, 8, 10, 6};
normals = Join[{{1, 0, 0}, {-1, 0, 0}}, Flatten[
  Table[Prepend[z, s], {s, {1, -1}}, {z, {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}}}], 1]];
supports = Join[{r, r}, ConstantArray[2, 12]];
contacts = Join[IdentityMatrix[3], {{0, 1, -1}, {-1, 0, 1}, {1, -1, 0}}];
extra = {{-1, 1, 1}, {1, -1, 1}, {1, 1, -1}};
variables = Array[x, 9];
domain = 0 < r <= 1;
volumeBound = r (3 - 3 r/2 + r^2/4);
threshold = r (3 - r);

check[condition_, message_] := If[! TrueQ[condition], Print["ERROR: ", message]; Exit[1]];
nonzero[p_] := p =!= 0;
eqs[ps_] := And @@ (# == 0 & /@ ps);
form[n_, c_] := Flatten[Outer[Times, n, c]];
quant[vs_, condition_] := If[vs === {}, Resolve[condition, Reals],
  With[{xx = vs, cc = condition}, Resolve[Exists[xx, cc], Reals]]];
corridor[d_] := domain && (volumeBound <= d < threshold || -threshold < d <= -volumeBound);
inside[b_, c_] := And @@ Thread[normals . b . c <= supports];
outside[b_, c_] := Or @@ Thread[normals . b . c >= supports];

(* Eliminate x using rational row operations on [A | b_0 ... b_d].
   Zero x-rows become polynomial restrictions on r rather than being
   inverted over a rational-function field. *)
affine[rows_, rhs_, vs_] := Module[
  {n = Length[vs], k, coefficients, reduced, good, constraints, pivots, free, values},
  If[rows === {}, Return[{{}, vs, {}}]];
  k = Max[1, Sequence @@ (Length[CoefficientList[#, r]] & /@ rhs)];
  coefficients = PadRight[CoefficientList[#, r], k] & /@ rhs;
  reduced = RowReduce[Join[rows, coefficients, 2]];
  good = Select[reduced, AnyTrue[Take[#, n], nonzero] &];
  constraints = Select[reduced, ! AnyTrue[Take[#, n], nonzero] &];
  constraints = DeleteDuplicates[Select[Expand[(Take[#, -k] . Table[r^j, {j, 0, k - 1}]) & /@ constraints], nonzero]];
  pivots = (First@FirstPosition[Take[#, n], _?nonzero, Missing[], {1}, Heads -> False] &) /@ good;
  free = Complement[Range[n], pivots];
  values = (Take[#, -k] . Table[r^j, {j, 0, k - 1}] -
    If[free === {}, 0, #[[free]] . vs[[free]]]) & /@ good;
  {Thread[vs[[pivots]] -> values], vs[[free]], constraints}
];

linearQ[p_, vs_] := If[vs === {}, True,
  With[{aa = Normal /@ CoefficientArrays[{p}, vs]}, Length[aa] <= 1 ||
    Length[aa] == 2 && FreeQ[aa[[2]], r]]];

eliminate[polys_, vs_] := Module[{arrays},
  If[polys === {}, Return[{{}, vs, {}}]];
  If[vs === {}, Return[{{}, {}, polys}]];
  arrays = Normal /@ CoefficientArrays[polys, vs];
  check[Length[arrays] <= 2, "nonlinear input to rational elimination"];
  affine[If[Length[arrays] == 1, ConstantArray[0, {Length[polys], Length[vs]}], arrays[[2]]],
    -First[arrays], vs]
];

rightSpaces = DeleteDuplicates[(If[# === {}, IdentityMatrix[3],
  With[{space = NullSpace[contacts[[#]]]}, If[space === {}, {}, RowReduce[space]]]] &) /@ Subsets[Range[6]]];
rightSpaces = DeleteCases[rightSpaces, {}];
sources = ({#, Select[Range[6], Function[i, AnyTrue[# . contacts[[i]], nonzero]]]} &) /@ rightSpaces;
normalNull[ids_] := normalNull[ids] = If[ids === {}, IdentityMatrix[3], NullSpace[normals[[ids]]]];
rankOneSpan[facets_, free_] := Module[{positions, rows, vv},
  positions = Flatten[FirstPosition[variables, #] & /@ free];
  rows = Flatten[Table[
    vv = normalNull[Sort[DeleteDuplicates[facets[[right[[2]]]]]]];
    Flatten[Table[form[v, w][[positions]], {v, vv}, {w, right[[1]]}], 1],
    {right, sources}], 1];
  If[rows === {}, {}, Select[RowReduce[rows], AnyTrue[#, nonzero] &]]
];

psd[h_] := And @@ (Det[h[[#, #]]] >= 0 & /@ Rest[Subsets[Range[Length[h]]]]);
parameterPossible[restrictions_] := If[restrictions === {}, True, quant[{r}, domain && eqs[restrictions]]];

doCase[facets_] := Module[
  {aa, rows, basis, free, restrictions, pol, grad, hess, sp, projected,
   forced, linear, vals, gp, keep, cond, res, unresolved = {}, dv, contactCond, diagonalCond},
  If[facets === winning, Return[{"winning-orbit"}]];
  rows = MapThread[form, {normals[[facets]], contacts}];
  aa = affine[rows, supports[[facets]], variables];
  {free, restrictions} = aa[[{2, 3}]];
  If[parameterPossible[restrictions] === False, Return[{"inconsistent-affine"}]];
  basis = Partition[variables /. aa[[1]], 3];
  check[Dimensions[basis] === {3, 3}, {"invalid matrix parametrization", facets}];
  check[
    If[restrictions === {}, Expand[rows . Flatten[basis] - supports[[facets]]] === ConstantArray[0, 6],
      TrueQ[quant[{r}, domain && eqs[restrictions] && ! eqs[Expand[rows . Flatten[basis] - supports[[facets]]]]] === False]],
    {"contact parametrization verification failed", facets}];
  pol = Expand[Det[basis]];
  grad = Select[D[pol, {free}], nonzero];
  hess = D[pol, {free, 2}];
  sp = rankOneSpan[facets, free];
  If[sp =!= {},
    projected = Expand[sp . hess . Transpose[sp]];
    If[!FreeQ[projected, Alternatives @@ free], Return[{"cubic-on-flat-directions"}]];
    forced = DeleteDuplicates[Select[Flatten[Expand[hess . Transpose[sp]]], nonzero]];
    aa = eliminate[forced, free];
    restrictions = Union[restrictions, aa[[3]]];
    If[parameterPossible[restrictions] === False, Return[{"inconsistent-curvature"}]];
    {basis, pol, grad, hess} = Expand[{basis, pol, grad, hess} /. aa[[1]]];
    grad = DeleteDuplicates[Select[grad, nonzero]];
    free = aa[[2]];
  ];
  While[True,
    linear = Select[grad, linearQ[#, free] &];
    If[linear === {}, Break[]];
    aa = eliminate[linear, free];
    restrictions = Union[restrictions, aa[[3]]];
    If[parameterPossible[restrictions] === False, Return[{"inconsistent-linear-gradient"}]];
    {basis, pol, grad, hess} = Expand[{basis, pol, Complement[grad, linear], hess} /. aa[[1]]];
    grad = DeleteDuplicates[Select[grad, nonzero]];
    free = aa[[2]];
  ];
  If[FreeQ[pol, Alternatives @@ free],
    keep = quant[{r}, eqs[restrictions] && corridor[pol]];
    If[keep === False, Return[{"critical-polynomial-outside"}]],
    gp = TimeConstrained[GroebnerBasis[Join[grad, restrictions, {pol - dv}], Join[free, {r, dv}],
      MonomialOrder -> Lexicographic], 8, $Aborted];
    If[gp =!= $Aborted,
      vals = Select[gp, FreeQ[#, Alternatives @@ free] &];
      If[vals =!= {},
        keep = TimeConstrained[quant[{r, dv}, eqs[vals] && corridor[dv]], 8, $Aborted];
        If[keep === False, Return[{"eliminated-critical-values"}]];
      ];
    ];
  ];
  contactCond = eqs[restrictions] && And @@ (inside[basis, #] & /@ contacts);
  cond = eqs[grad] && contactCond && And @@ (outside[basis, #] & /@ extra);
  If[cond === False, Return[{"inconsistent-contact-or-admissibility"}]];
  Do[
    diagonalCond = domain && contactCond && And @@ Thread[Diagonal[s hess] >= 0];
    res = TimeConstrained[quant[Append[free, r], diagonalCond], 3, $Aborted];
    If[res =!= False,
      res = TimeConstrained[quant[Append[free, r], diagonalCond && cond &&
        volumeBound <= s pol < threshold], 10, $Aborted]];
    If[res =!= False,
      res = TimeConstrained[quant[Append[free, r], cond && domain && volumeBound <= s pol < threshold &&
        psd[s hess]], 15, $Aborted]];
    If[res =!= False, AppendTo[unresolved, {s, res}]],
    {s, {1, -1}}];
  If[unresolved === {}, {"eliminated-real-feasibility"}, {"UNRESOLVED", unresolved,
    {free, pol, grad, restrictions, basis}}]
];

Print[$Version];
check[TrueQ[FullSimplify[12 2 Integrate[(1 - t/2)^2, {t, 0, r}] == 8 volumeBound, domain]],
  "volume check failed"];
Print["Scaled Minkowski bound and test ceiling: ", {volumeBound, threshold}];
check[FileExistsQ[inputFile], {"input CSV missing", inputFile}];
table = Import[inputFile, "CSV"];
check[First[table] === {"f1", "f2", "f3", "f4", "f5", "f6"}, "bad CSV schema"];
cases = Rest[table];
check[Length[cases] == Length[DeleteDuplicates[cases]], "duplicate orbit"];
check[AllTrue[Flatten[cases], IntegerQ[#] && 1 <= # <= 14 &], "bad facet label"];
If[Length[arguments] >= 2,
  If[FileExistsQ[arguments[[2]]],
    records = ImportString[#, "RawJSON"] & /@ Import[arguments[[2]], "Lines"];
    check[Lookup[records, "labels"] === cases, "selection labels do not match the main CSV"];
    cases = Lookup[Select[records, Lookup[#, "pending"] =!= {} &], "labels"],
    cases = Take[cases, UpTo[ToExpression[arguments[[2]]]]]]];
Print["Cases: ", Length[cases], " from ", inputFile];
counts = Association[];
pending = {};
Do[
  result = doCase[cases[[i]]];
  label = First[result];
  AssociateTo[counts, label -> Lookup[counts, label, 0] + 1];
  If[label === "UNRESOLVED", AppendTo[pending, cases[[i]]];
    Print["UNRESOLVED ", i, " ", cases[[i]], " ", InputForm[Rest[result]]]];
  If[Mod[i, 100] == 0, Print[i, " ", counts]],
  {i, Length[cases]}];
Print["Counts: ", counts];
Print["Pending: ", pending];
If[pending =!= {}, Exit[2]];
