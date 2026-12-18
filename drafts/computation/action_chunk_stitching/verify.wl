(* Finite binary-mode example. All variables and probabilities are real and
   dimensionless. Every ordering is covered by permuting the three time indices.
   Equality and probabilities 0 and 1 are included. *)
ClearAll["Global`*"];
states = Tuples[{0, 1}, 3];
mass = Array[x, 8];
leftProb = Transpose[states].mass;
good = First[mass] + Last[mass];
ordered = 0 <= r <= q <= p <= 1;
constraints = Total[mass] == 1 && And @@ Thread[mass >= 0] &&
    And @@ Thread[leftProb == {p, q, r}];

(* Check if any joint distribution can exceed the claimed optimum. *)
violation = Resolve[Exists[Evaluate[Join[mass, {p, q, r}]],
    ordered && constraints && good > 1 - p + r], Reals];
(* A common U ~ Uniform[0,1] yields 000, 100, 110, 111 in this order. *)
witness = {1 - p, 0, 0, 0, p - q, 0, q - r, r};
witnessOK = FullSimplify[(constraints && good == 1 - p + r) /.
    Thread[mass -> witness], Assumptions -> ordered];
pairAgreement = Table[
    Total[Pick[witness, (#[[t]] == #[[t + 1]]) & /@ states, True]],
    {t, 1, 2}];
results = FullSimplify[Append[pairAgreement, good /. Thread[mass -> witness]] /.
    {p -> 4/5, q -> 1/2, r -> 1/5}];
(* Verify the common-uniform construction on a 101-chunk monotone sequence. *)
drift = Table[1 - t/100, {t, 0, 100}];
stepAgree = Union[1 - Abs[Differences[drift]]];
totalAgree = 1 - Max[drift] + Min[drift];
Print["Wolfram ", $Version];
Print["Better joint law exists: ", violation];
Print["Witness feasible and attaining bound: ", witnessOK];
Print["Adjacent and whole (3 chunks): ", results];
Print["Adjacent and whole (101 chunks): ", {stepAgree, totalAgree}];
If[! TrueQ[violation === False && witnessOK && results === {7/10, 7/10, 2/5} &&
    stepAgree === {99/100} && totalAgree === 0], Exit[1]];

(* Because both marginals sum to one, summing this scalar identity gives TV. *)
tvOK = FullSimplify[Max[0, new - old] == (Abs[new - old] + new - old)/2,
    Assumptions -> 0 <= old <= 1 && 0 <= new <= 1];
Print["Overflow identity for total variation: ", tvOK];
If[! TrueQ[tvOK], Exit[1]];

(* Independent exact LP in triple masses, not the flow graph used in Python.
   Each layer has n candidates, with one mass unit per candidate (1/n probability).
   Pack triples subject to vertex capacities, or lift these capacities at unit cost. *)
certificatePath = FileNameJoin[{DirectoryName[$InputFileName], "certificate.json"}];
If[! FileExistsQ[certificatePath], certificatePath = "certificate.json"];
data = Import[certificatePath, "RawJSON"];
If[! AssociationQ[data], Exit[1]];
n = Length[First[data["pools"]]];
checkData[rec_] := Module[{rel, paths, k, incidence, counts, pack, augmented,
    cost, solution, spend, agrees},
  rel = rec["successors_by_pool_index_0based"] + 1;
  paths = Join @@ Table[
      Flatten[Table[Table[{i, j, l}, {l, rel[[2, j]]}], {j, rel[[1, i]]}], 1],
      {i, n}];
  k = Length[paths];
  If[k == 0, Return[{0, "infeasible", rec["whole_best_count"] === 0 &&
      rec["minimum_reweighting"] === Null}]];
  counts = Range[0, 2] n;
  incidence = Normal[SparseArray[Flatten[MapIndexed[
      Function[{path, index}, ({#, First[index]} -> 1) & /@ (path + counts)], paths], 1],
      {3 n, k}]];
  pack = Total[LinearProgramming[ConstantArray[-1, k], incidence,
      ConstantArray[{1, -1}, 3 n], Method -> "Simplex"]];
  augmented = Append[Join[incidence, -IdentityMatrix[3 n], 2],
      Join[ConstantArray[1, k], ConstantArray[0, 3 n]]];
  cost = Join[ConstantArray[0, k], ConstantArray[1, 3 n]];
  solution = LinearProgramming[cost, augmented, Append[ConstantArray[{1, -1}, 3 n], {n, 0}],
      Method -> "Simplex"];
  spend = cost.solution;
  agrees = pack === rec["whole_best_count"] &&
      spend === rec["minimum_reweighting"]["total_shift_units"];
  {pack, spend, agrees}
];
dataChecks = checkData /@ data["results_by_tolerance_cm"];
Print["D3IL exact LP by cm, {max good slots, min shift units, verified}: ", dataChecks];
If[! And @@ (TrueQ[Last[#]] & /@ Values[dataChecks]), Exit[1]];
