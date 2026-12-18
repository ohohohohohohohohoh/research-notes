ClearAll["Global`*"];
Print["Wolfram Language ", $Version];
workDirectory = DirectoryName[ExpandFileName[$InputFileName]];
inputFile = SelectFirst[{"round2_type3_cases.csv", "phase_unwrapping/experiments/round2_type3_cases.csv", FileNameJoin[{workDirectory, "round2_type3_cases.csv"}]}, FileExistsQ];
If[! StringQ[inputFile], Print["Audit CSV not found."]; Exit[1]];
caseRows = Rest[Import[inputFile, "CSV"]];
allCases = MemberQ[Rest[$ScriptCommandLine], "all"];
If[allCases,
  orbitFile = StringReplace[inputFile, "round2_type3_cases.csv" -> "round2_orbits_U3.csv"];
  If[! FileExistsQ[orbitFile], Print["Orbit CSV not found."]; Exit[1]];
  singletonFaces = Most /@ Select[caseRows, Last[#] == "singleton" &];
  caseRows = Append[#, If[MemberQ[singletonFaces, #], "singleton", "empty"]] & /@
    Rest[Import[orbitFile, "CSV"]];
];

crossNormals = {{1, 0}, {0, 1}, {-1, 1}, {-1, 0}, {0, -1}, {1, -1}};
normals = Join[{{1, 0, 0}, {-1, 0, 0}},
  Flatten[Table[Prepend[n, sign], {sign, {1, -1}}, {n, crossNormals}], 1]];
support = Join[{1, 1}, ConstantArray[2, 12]];
contactRoots = {{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {0, 1, 1},
  {1, 0, 1}, {1, 1, 0}, {1, 1, 1}};
entries = Array[z, 9];
basis = Partition[entries, 3];
contactVectors = contactRoots . basis;
allHalfSpaces = And @@ Flatten[(Thread[normals . # <= support] &) /@ contactVectors];

verifyOne[row_] := Module[{faces, status, affineEquations, augmented, rref,
    pivots, free, rules, body, reduced, solutions, determinant},
  faces = Most[row];
  status = Last[row];
  affineEquations = MapThread[Dot, {normals[[faces]], contactVectors}];
  augmented = MapThread[Append, {Normal[CoefficientArrays[affineEquations, entries][[2]]],
    support[[faces]]}];
  rref = Select[RowReduce[augmented], AnyTrue[#, # != 0 &] &];
  If[AnyTrue[rref, Most[#] == ConstantArray[0, 9] &], Return[status != "singleton"]];
  pivots = (First[FirstPosition[Most[#], 1]] &) /@ rref;
  free = Complement[Range[9], pivots];
  rules = MapThread[#1 -> (Last[#2] - #2[[free]] . entries[[free]]) &,
    {entries[[pivots]], rref}];
  body = allHalfSpaces /. rules;
  If[status != "singleton",
    Return[With[{values = entries[[free]], constraints = body},
      Resolve[Exists[values, constraints], Reals] === False]]];
  reduced = Reduce[body, entries[[free]], Reals];
  solutions = Solve[reduced, entries[[free]], Reals];
  If[Length[solutions] != 1 || Length[First[solutions]] != Length[free],
    Return[False]];
  determinant = Det[(basis /. rules) /. First[solutions]];
  Print["Unique full basis ", faces, " ", (basis /. rules) /. First[solutions],
    " determinant = ", determinant];
  Abs[determinant] === 2
];

verdicts = verifyOne /@ caseRows;
Print["Exact emptiness and singleton checks: ",
  Count[verdicts, True], "/", Length[caseRows]];
gapCheck = FullSimplify[(901 - 61 Sqrt[61])/216 < 2];
Print["Candidate determinant is strictly smaller than 2: ", gapCheck];
If[Length[caseRows] == If[allCases, 3612, 25] && And @@ verdicts && gapCheck, Exit[0], Exit[1]];
