ClearAll["Global`*"];
f[c_,d_] := (6-2 c+c d) (2-c d+2 c d^2)/4;
branch[c_] := 2(2-c)/(12-5 c+Sqrt[144-96 c+13 c^2]);
assert[condition_, label_] := If[!TrueQ[condition],Print["FAILED: ",label];Exit[1]];
assert[FullSimplify[f[c,branch[c]] <= f[c,1/6] < 3-c,0<c<1],
  "comparison with both rational Bernstein bounds"];
tests = {};
decide[id_, c_, vars_, domain_, determinant_] := Module[{boundary, below, target, result},
  boundary = c f[c,1/6];
  target = c f[c,branch[c]];
  below = TimeConstrained[Resolve[Exists[Evaluate[vars],
    Evaluate[domain && determinant < boundary]],Reals],20,$Aborted];
  result = If[below === False,False,
    TimeConstrained[Resolve[Exists[Evaluate[vars],
      Evaluate[domain && determinant < target]],Reals],35,$Aborted]];
  If[result =!= False, Print["unresolved or possible improvement: ",{c,id,result}]];
  AppendTo[tests,{c,id,result}];
];
Print[$Version];
Get["experiments/mix_counter_fixed_cells.wl"];
Print["exact decisions by slope: ",Map[{#[[1,1]],Tally[#[[All,3]]]} &, GatherBy[tests,First]]];
assert[AllTrue[tests,Last[#] === False &],"all slices exclude a stricter determinant"];
Print["all fixed rational checks pass: True"];
