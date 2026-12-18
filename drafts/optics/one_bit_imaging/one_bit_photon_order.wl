(* Reproduce with: wolframscript -file one_bit_photon_order.wl
   Fixed finite pixel array, one exposure, equally likely normalized templates.
   Lambda is the expected number of detected photons in the entire array.
   Counts are independent Poisson, and each bit is 1{count > 0}.
   The excess Bayes risk uses equal costs for the two errors. *)
ClearAll["Global`*"];
check[label_, result_] := If[TrueQ[result], Print["PASS  ", label],
  Print["FAIL  ", label, "  ", InputForm[result]]; Exit[1]];
Print["Wolfram kernel: ", $Version];

(* Under equal total flux the common Poisson exponential cancels. *)
mass[x_, n_] := Exp[-x] x^n/Factorial[n];
assumptions = t > 0 && 0 < p < 1 && 0 < q < 1 &&
  Element[{u, v}, Integers] && u >= 0 && v >= 0;
ratio = mass[t p, u] mass[t (1-p), v]/
  (mass[t q, u] mass[t (1-q), v]);
check["count likelihood ratio", FullSimplify[
  ratio == (p/q)^u ((1-p)/(1-q))^v, assumptions]];
check["signed mass cancellation in one bit pattern",
  FullSimplify[(splus+sminus-Abs[splus-sminus])/4 ==
    Min[splus,sminus]/2, splus >= 0 && sminus >= 0]];

(* a >= b > 0 are opposing log-evidence magnitudes. k = Floor[a/b].
   At most k opposing photons cannot outweigh one vote of size a. *)
orderAssumptions = a >= b > 0 && k >= 1 && k b <= a < (k+1)b;
check["strict opposite witnesses with equal photon total, including an integer ratio", FullSimplify[
  (k+1)a - b > 0 && a - (k+1)b < 0 && a - j b >= 0,
  orderAssumptions && 0 <= j <= k]];
check["tail begins at degree m", FullSimplify[
  D[1-Exp[-t] Sum[t^j/Factorial[j],{j,0,m-1}],t] ==
    Exp[-t] t^(m-1)/Factorial[m-1],
  t > 0 && Element[m,Integers] && m >= 1]];

(* Generate all records of total <= cutoff without presupposing which pairs
   of records make the binary rule lose. Work with coefficients after taking
   out the common Exp[-t]. The first nonzero Taylor coefficient is unchanged. *)
records[1, cutoff_] := List /@ Range[0,cutoff];
records[d_, cutoff_] := Flatten[
  Table[Prepend[#,i]& /@ records[d-1,cutoff-i],{i,0,cutoff}],1];
weight[template_, counts_] := Times @@ MapThread[
  If[#2 == 0, 1, #1^#2/Factorial[#2]]&, {template,counts}];
leadingRisk[pt_, qt_, cutoff_] := Module[
  {groups, pos, neg, diff, degree, smaller, total, first},
  groups = GatherBy[records[Length[pt],cutoff],Unitize];
  total = ConstantArray[0,cutoff+1];
  Do[
    pos = neg = ConstantArray[0,cutoff+1];
    Do[
      diff = weight[pt,c]-weight[qt,c];
      degree = 1+Total[c];
      pos[[degree]] += Max[diff,0];
      neg[[degree]] += Max[-diff,0],
      {c,group}];
    (* Select the smaller positive/negative mass near t = 0.
       An omitted tail has degree > cutoff and cannot alter these terms. *)
    smaller = First[Sort[{pos,neg}]];
    total += smaller/2,
    {group,groups}];
  first = FirstPosition[total, _?(# != 0&), Missing["AboveCutoff"]];
  If[MissingQ[first], first, {First[first]-1, Extract[total,first]}]
];

mirror = leadingRisk[{3/4,1/4},{1/4,3/4},5];
Print["Mirrored templates: ", InputForm[mirror]];
check["cubic coefficient from exact risk enumeration", mirror == {3,3/128}];
mirrorCoeff = FullSimplify[(p^2(1-p)-p(1-p)^2)/4, 1/2 < p < 1];
check["general mirrored coefficient", FullSimplify[
  mirrorCoeff == p (1-p) (2p-1)/4, 1/2 < p < 1]];
(* K equal exposures, each with 1/K of the original mean. Conditional on
   total pixel counts the allocation to the K frames is template-independent. *)
check["mirrored coefficient for K equal frames", FullSimplify[
  frames^2 ((p/frames)^2 ((1-p)/frames) -
  ((1-p)/frames)^2 (p/frames))/4 == mirrorCoeff/frames,
  1/2 < p < 1 && Element[frames,Integers] && frames >= 1]];
Do[
  splitP = Flatten[ConstantArray[{3/4,1/4}/frames, frames]];
  check["enumerated split-frame coefficient for K = " <> ToString[frames],
    leadingRisk[splitP,Reverse[splitP],3] == {3,3/(128 frames)}],
  {frames,{2,3}}];

familyP[h_] := {2^h, 2^h-1}/(2^(h+1)-1);
familyQ[h_] := {1, 2^(h+1)-2}/(2^(h+1)-1);
check["normalized arbitrary-order family", FullSimplify[
  Total[familyP[h]] == 1 && Total[familyQ[h]] == 1 &&
  familyP[h]/familyQ[h] == {2^h,1/2},
  Element[h,Integers] && h >= 1]];
familyResults = Table[
  out = leadingRisk[familyP[h],familyQ[h],h+3];
  coeff = (weight[familyQ[h],{1,h+1}]-weight[familyP[h],{1,h+1}])/2;
  check["family order and coefficient at h = " <> ToString[h],
    out == {h+2,coeff} && coeff > 0]; out,
  {h,1,6}];
Print["Six-photon example (order, coefficient): ", InputForm[familyResults[[4]]]];

check["noninteger log-weight ratio gives fourth order",
  2 < Log[4]/Log[7/4] < 3 &&
  First[leadingRisk[{1/2,1/2},{1/8,7/8},5]] == 4];
check["neutral and exclusive pixels preserve the example order",
  First[leadingRisk[{8,24,15,15,0}/62,{8,9,30,0,15}/62,4]] == 3];
check["no opposite common weights gives exact zero through enumeration cutoff",
  MissingQ[leadingRisk[{2,1,0}/3,{1,0,2}/3,8]]];
Print["P(N >= 3) at t=0.1: ", N[1-Exp[-1/10](1+1/10+1/200),12]];
