ClearAll[xx, yy, zz, ww, uu, vv];

directory = Directory[];
csv = FileNameJoin[{directory, "round2_orbits_U2.csv"}];
If[! FileExistsQ[csv], Print["Missing input: ", csv]; Exit[1]];
input = Import[csv, "CSV"];
facetColumns = Table[FirstPosition[input[[1]], "f" <> ToString[i]], {i, 6}];
If[MemberQ[facetColumns, _Missing], Print["Invalid input header: ", input[[1]]]; Exit[1]];
orbits = input[[2 ;;, Flatten[facetColumns]]];
If[Length[orbits] != 5186 || ! MatrixQ[orbits, IntegerQ] || Min[orbits] < 1 || Max[orbits] > 14 ||
   ! DuplicateFreeQ[orbits], Print["Invalid orbit rows"]; Exit[1]];

crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[n, s], {s, {1, -1}}, {n, crossNormals}], 1]];
support = Join[{1, 1}, ConstantArray[2, 12]];
contact = Join[IdentityMatrix[3], 1 - IdentityMatrix[3]];
coefficients = Table[Flatten[Outer[Times, c, n]], {c, contact}, {n, normals}];
sumCoefficients = (Join[#, #, #] &) /@ normals;
params = {xx, yy, zz, ww, uu, vv};

(* Variables are ordered by columns. *)
affine[faces_] := Module[{eq, rhs, reduced, active, pivots, free, x, rank},
  eq = MapThread[Part, {coefficients, faces}];
  rhs = support[[faces]];
  reduced = RowReduce[Join[eq, List /@ rhs, 2]];
  If[MemberQ[reduced, Join[ConstantArray[0, 9], {1}]], Return[$Failed]];
  active = Select[reduced, Most[#] =!= ConstantArray[0, 9] &];
  rank = Length[active];
  pivots = (First[FirstPosition[Most[#], v_ /; v != 0]] &) /@ active;
  free = Complement[Range[9], pivots];
  x = ConstantArray[0, 9];
  x[[free]] = Take[params, Length[free]];
  x[[pivots]] = active[[All, 10]] - active[[All, free]] . x[[free]];
  If[Expand[eq . x - rhs] =!= ConstantArray[0, 6],
    Print["Affine substitution failed: ", faces]; Exit[2]];
  {x, x[[free]], rank}
];

exists[variables_, constraints_] := With[{v = variables, c = constraints},
  If[TrueQ[c] || c === False, c, Resolve[Exists[v, c], Reals]]];

outcome[faces_] := Module[{aff, x, vars, rank, linear, outside, linResult, outResult},
  aff = affine[faces];
  If[aff === $Failed, Return[{"inconsistent_faces", 0, ""}]];
  {x, vars, rank} = aff;
  linear = And @@ DeleteDuplicates[Thread[Flatten[coefficients, 1] . x <= Flatten[ConstantArray[support, 6]]]];
  linResult = exists[vars, linear];
  If[linResult === False, Return[{"no_joint_contact", rank, ""}]];
  If[linResult =!= True, Return[{"unresolved_joint_contact", rank, linResult}]];
  outside = Or @@ DeleteDuplicates[Thread[sumCoefficients . x > support]];
  outResult = exists[vars, linear && outside];
  If[outResult === False, Return[{"full_sum_never_outside", rank, ""}]];
  If[outResult === True, Return[{"strict_outside_possible", rank, ""}]];
  {"unresolved_outside", rank, outResult}
];

selected = Range[Length[orbits]];
Print[$Version];
Print["Representative count: ", Length[orbits], "; interval tested: ", {First[selected], Last[selected]}];

counts = <||>;
details = OpenWrite[FileNameJoin[{directory, "round2_type2_1_5186.wlout"}]];
WriteString[details, "(* row, six facets, status, rank, exact auxiliary expression *)\n"];
Do[
  record = outcome[orbits[[row]]];
  counts[First[record]] = Lookup[counts, First[record], 0] + 1;
  Write[details, Join[{row, orbits[[row]]}, record]];
  If[Mod[row, 250] == 0, Print["Progress: ", row, " ", Normal[counts]]],
  {row, selected}];
Close[details];
Print["Final counts: ", InputForm[Normal[counts]]];
If[Total[Values[counts]] != Length[selected], Exit[3]];
If[! And @@ (MemberQ[{"inconsistent_faces", "no_joint_contact", "full_sum_never_outside"}, #] & /@
    Keys[counts]), Exit[4]];
