(* Exact algebra checks for correlation_notes.md. All lengths are real. *)
ClearAll[rr, gg, rho, zz, dd, ss, qq, ka, kb, ee, delta, tau];
checks = {};
check[label_, value_] := (
  AppendTo[checks, TrueQ[value]];
  Print[label, " = ", InputForm[value]]
);

rangeAssumptions = Element[{rr, gg, rho, zz, dd}, Reals] &&
  rr > gg > 0 && 0 <= rho < 1;
lower[d_] := (1 + rho) d - 2 rho rr;
upper[d_] := (1 - rho) d + 2 rho rr;
left = lower[gg];
right = upper[rr];
mid = upper[gg];
farGap = (zz - 2 rho rr)/(1 - rho);
nearGap = (gg + Min[rr, (zz + 2 rho rr)/(1 + rho)])/2;

check["Relative lower and upper endpoints", FullSimplify[
  {lower[dd], upper[dd], right} ==
    {dd - rho (2 rr - dd), dd + rho (2 rr - dd), (1 + rho) rr},
  rangeAssumptions]];
check["Relative necessity of effective interval", FullSimplify[
  left < lower[dd] && upper[dd] <= right,
  rangeAssumptions && gg < dd <= rr]];
check["Relative sufficiency in first branch", FullSimplify[
  gg < nearGap <= rr && lower[nearGap] <= zz <= upper[nearGap],
  rangeAssumptions && left < zz <= mid]];
check["Relative sufficiency in second branch", FullSimplify[
  gg < farGap <= rr && lower[farGap] <= zz == upper[farGap],
  rangeAssumptions && mid < zz <= right]];
check["Relative gap minimality in second branch", FullSimplify[
  farGap <= dd,
  rangeAssumptions && gg < dd <= rr && lower[dd] <= zz <= upper[dd]]];
largestGap = Min[rr, (zz + 2 rho rr)/(1 + rho)];
check["Largest gap at nonnegative effective separation is attainable", FullSimplify[
  0 <= largestGap <= rr && lower[largestGap] <= zz && zz <= upper[largestGap],
  rangeAssumptions && 0 <= zz <= right]];
check["Largest gap also upper-bounds negative effective separation", FullSimplify[
  dd <= rr && dd <= (Abs[zz] + 2 rho rr)/(1 + rho),
  rangeAssumptions && 0 <= dd <= rr && lower[dd] <= zz <= upper[dd]]];
check["Absolute effective separation lies in the same upper range", FullSimplify[
  -right <= lower[dd] && upper[dd] <= right,
  rangeAssumptions && 0 <= dd <= rr]];

symbolAssumptions = Element[{rr, gg, rho, kb, ee, delta}, Reals] &&
  rr > gg > 0 && 0 < rho < 1 && kb > 0 && ee >= 0 && delta > 0;
check["Relative central cutoff", FullSimplify[
  Equivalent[left < 2 ee/kb,
    rr > ((1 + rho) gg - 2 ee/kb)/(2 rho)], symbolAssumptions]];
check["Independent central cutoff", FullSimplify[
  Equivalent[kb gg < 2 ee + delta (2 rr - gg),
    rr > ((kb + delta) gg - 2 ee)/(2 delta)], symbolAssumptions]];
check["Matched independent and relative central cutoffs", FullSimplify[
  (((kb + delta) gg - 2 ee)/(2 delta) /. delta -> rho kb) -
    ((1 + rho) gg - 2 ee/kb)/(2 rho) == 0, symbolAssumptions]];

check["Convex endpoint replacement weights", FullSimplify[
  rr ((dd/rr) ka + ((rr - dd)/rr) kb) - (rr - dd) tau ==
    dd ka + (rr - dd) (kb - tau), rr >= dd > 0]];
check["Convex symmetric witness", FullSimplify[
  rr qq/(2 rr - dd) - (rr - dd) (-qq/(2 rr - dd)) == qq,
  rr >= dd > 0]];
check["Central gap reduction", FullSimplify[
  0 < gg (2 rr - dd)/dd < 2 rr - gg,
  Element[{rr, gg, dd}, Reals] && rr >= dd > gg > 0]];

additiveAssumptions = Element[{ss, gg, ka, kb, ee, delta}, Reals] &&
  ss >= gg > 0 && 0 < ka <= kb && ee >= 0 && delta >= 0;
check["Common additive central interval", FullSimplify[
  Equivalent[Max[gg kb - 2 ee, -delta ss] <=
    Min[gg ka + 2 ee, delta ss],
  gg (kb - ka) <= 4 ee && gg kb <= delta ss + 2 ee],
  additiveAssumptions]];

ratios = {1, Sqrt[2], 2};
check["Common additive exact counterexample irrational ratio",
  Not[Element[(ratios[[2]] - ratios[[1]])/(ratios[[3]] - ratios[[1]]), Rationals]]];
check["Independent exact counterexample central collision",
  Max[ratios] (11/10) <= (1/10) (2 12 - 11/10) && 11/10 > 1];

sampleK = 2 Pi {1, 1 + Sqrt[2]/20};
sampleParams = {gg -> 1/4, rr -> 6/5, rho -> 1/10};
check["Relative exact counterexample irrational ratio",
  Not[Element[sampleK[[2]]/sampleK[[1]], Rationals]]];
check["Relative exact counterexample effective interval",
  ({left, right} /. sampleParams) == {7/200, 33/25}];
check["Independent relative exact counterexample alias",
  FullSimplify[And @@ Thread[
    Abs[2 Pi {1, 1} - sampleK] <= (rho (2 rr - 1) /. sampleParams) sampleK]]];
check["Relative counterexample with positive phase noise", FullSimplify[
  (left /. sampleParams) > 1/100 && (right /. sampleParams) < 199/100 &&
  99/100 (1 + Sqrt[2]/20) > 101/100 &&
  101/100 (1 + Sqrt[2]/20) < 199/100]];

check["One-channel noiseless interval in example", FullSimplify[
  0 < (left /. sampleParams) sampleK[[1]] < 2 Pi &&
  (right /. sampleParams) sampleK[[1]] > 2 Pi]];

Print["Wolfram version: ", $Version];
If[And @@ checks, Print["ALL CHECKS PASSED"], Print["CHECKS FAILED"]; Exit[1]];
