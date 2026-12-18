(* All coordinates and centers are real. Distances use a common length unit
   within each problem. Coverage is a closed Euclidean disk, centers are free.
   The line theorem allows coinciding endpoints. The oracle takes integer
   point coordinates and a positive rational target radius. *)
ClearAll["Global`*"];
args = Rest[$ScriptCommandLine];
mode = First[args];
exact[value_] := ToString[value, InputForm];
integer[s_] := If[StringStartsQ[s, "-"], -FromDigits[StringDrop[s, 1]], FromDigits[s]];
dist2[p_, q_] := Total[(p - q)^2];
feasible[sites_, r2_] := Resolve[
  Exists[{u, v}, And @@ (dist2[{u, v}, #] <= r2 & /@ sites)], Reals];

result = Switch[mode,
  "line",
    (* The extremes belong to the compact feasible set. Bounding the
       intervening interval suffices, even for a disconnected feasible set. *)
    mid = (l + r)/2;
    rad = (r - l)/2;
    <|"covers_interval" -> Resolve[ForAll[{l, r, x},
         Implies[l <= x <= r, Abs[x - mid] <= rad]], Reals],
      "endpoint_lower_bound" -> Resolve[ForAll[{l, r, c},
         Implies[l <= r, Max[Abs[c-l], Abs[c-r]] >= rad]], Reals]|>,
  "probe" | "minimax" | "site",
    (* Arguments are integers written by the Python adapter. *)
    If[Length[args] != 2 || !StringStartsQ[args[[2]], "values="], Exit[2]];
    raw = StringSplit[StringDrop[args[[2]], 7], ","];
    If[!AllTrue[raw, StringMatchQ[#, RegularExpression["-?[0-9]+"]] &], Exit[2]];
    coords = integer /@ raw;
    If[mode == "site",
      If[Length[coords] < 6 || Min[Take[coords, 2]] <= 0, Exit[2]];
      targetRadius = coords[[1]]/coords[[2]];
      coords = Drop[coords, 2]];
    If[Length[coords] < 4 || OddQ[Length[coords]], Exit[2]];
    pts = Partition[coords, 2];
    pairs = Subsets[pts, {2}];
    longest = First[MaximalBy[pairs, dist2 @@ # &]];
    bound2 = (dist2 @@ longest)/4;
    Switch[mode,
      "probe",
        (* At half the diameter a covering center must equal the midpoint
           of any diameter pair. Check this shortcut against real elimination. *)
        center = Mean[longest];
        residual = Max[dist2[center, #] & /@ pts] - bound2;
        direct = feasible[pts, bound2];
        If[!MemberQ[{True, False}, direct] || (residual <= 0) =!= direct, Exit[3]];
        <|"points" -> pts, "diameter_pair" -> longest,
          "radius" -> exact[Sqrt[bound2]], "midpoint_excess_squared" -> exact[residual],
          "covered" -> direct|>,
      "minimax",
        optimum = Minimize[{t, And @@ (dist2[{u, v}, #] <= t & /@ pts)},
                            {t, u, v}, Reals];
        center = {u, v} /. Last[optimum];
        radius2 = First[optimum];
        lower = Resolve[ForAll[{u, v}, Max[dist2[{u, v}, #] & /@ pts] >= radius2], Reals];
        attained = (Max[dist2[center, #] & /@ pts] == radius2);
        If[!TrueQ[lower && attained], Exit[3]];
        <|"center" -> (exact /@ center), "radius" -> exact[Sqrt[radius2]],
          "lower_bound_and_attainment" -> True|>,
      "site",
        If[bound2 == 0, Exit[2]];
        sites = pts targetRadius/Sqrt[bound2];
        pairChecks = feasible[#, targetRadius^2] & /@ Subsets[sites, {2}];
        allCheck = feasible[sites, targetRadius^2];
        If[!AllTrue[Append[pairChecks, allCheck], MemberQ[{True, False}, #] &], Exit[3]];
        <|"sites" -> Map[exact, sites, {2}], "radius" -> exact[targetRadius],
          "each_pair" -> pairChecks, "all_together" -> allCheck|>
    ],
  _, Exit[2]];
Print[ExportString[result, "RawJSON", "Compact" -> True]];
