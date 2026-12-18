ClearAll[check];
checks = {};
check[label_, result_] := AppendTo[checks, label -> result];

(* x, x', s, R and h have a common length unit.  Centers, radii, e and eps
   are in radians, and delta is in radians per unit length. *)
check["lifted interval intersection",
  Resolve[ForAll[{r1, r2, c}, Implies[r1 >= 0 && r2 >= 0,
    Equivalent[
      Exists[{z1, z2}, -r1 <= z1 <= r1 && -r2 <= z2 <= r2 && c == z1 - z2],
      Abs[c] <= r1 + r2]]], Reals]
];

check["maximal calibration radius for fixed separation",
  Resolve[ForAll[{s, r, x}, Implies[0 <= s <= r && 0 <= x <= r - s,
    x + (x + s) <= 2 r - s && ((r - s) + r == 2 r - s)]], Reals]
];

check["midpoint estimator and necessity",
  Resolve[ForAll[{lo, hi, h}, Implies[lo <= hi && h >= 0,
    Equivalent[
      Exists[z, Abs[z - lo] <= h && Abs[z - hi] <= h],
      hi - lo <= 2 h] && Implies[hi - lo <= 2 h,
      ForAll[x, Implies[lo <= x <= hi, Abs[x - (lo + hi)/2] <= h]]]]], Reals]
];

check["exact critical R for delta > 0",
  Resolve[ForAll[{e, eps, delta, r, s},
    Implies[e >= 0 && eps >= 0 && delta > 0 && r >= 0 && s >= 0,
      Equivalent[r >= s && e <= 2 eps + delta (2 r - s),
        r >= Max[s, (s + (e - 2 eps)/delta)/2]]]], Reals]
];

check["calibration tolerance sandwich",
  Resolve[ForAll[{e, r, s}, Implies[e >= 0 && r > 0 && 0 <= s <= r,
      e/(2 r) <= e/(2 r - s) <= e/r]], Reals]
];

check["continuous-time to nearest denominator bound",
  Resolve[ForAll[{e, u, v, alpha},
    Implies[e >= 0 && alpha > 0 && Abs[u] <= e && Abs[v] <= e,
      Abs[u + alpha v] <= (1 + alpha) e]], Reals]
];

check["normalized range at a calibration-axis collision",
  FullSimplify[(e/r)^(dim/(dim+1)) r == (e r^(1/dim))^(dim/(dim+1)),
    e > 0 && r > 0 && dim >= 1 && Element[dim, Integers]]
];

check["boundary counterexample, first admissible separation",
  FullSimplify[Equivalent[
    Reduce[Pi/4 < s <= 2 Pi && Min[s, 2 Pi - s] <= Pi/4, s, Reals],
    7 Pi/4 <= s <= 2 Pi], Element[s, Reals]]
];

check["strict versus closed cutoff at an exact period",
  Minimize[{q, q > 1}, q, Integers][[1]] == 2 &&
    Minimize[{q, q >= 1}, q, Integers][[1]] == 1
];

check["simultaneous and dual lattice bases, dimensions 1 through 6",
  And @@ Table[
    Module[{col = Array[alpha, {dim, 1}], basis, dualBasis, scale},
      basis = ArrayFlatten[{{{{1}}, ConstantArray[0, {1, dim}]},
        {col, -IdentityMatrix[dim]}}];
      dualBasis = ArrayFlatten[{{{{1}}, -Transpose[col]},
        {ConstantArray[0, {dim, 1}], IdentityMatrix[dim]}}];
      scale = DiagonalMatrix[Prepend[ConstantArray[Exp[t/dim], dim], Exp[-t]]];
      FullSimplify[Transpose[scale . basis] . Inverse[scale] . dualBasis ==
        DiagonalMatrix[Prepend[ConstantArray[-1, dim], 1]], Element[t, Reals]]
    ], {dim, 1, 6}]
];

check["simultaneous and dual lattice coordinate balancing",
  FullSimplify[
    With[{t1 = dim Log[q/e]/(dim+1), t2 = dim Log[u/v]/(dim+1)},
      Exp[-t1] q == Exp[t1/dim] e &&
      (Exp[-t1] q)^(dim+1) == q e^dim &&
      Exp[t2] v == Exp[-t2/dim] u &&
      (Exp[t2] v)^(dim+1) == v u^dim],
    q >= 1 && 0 < e <= 1/2 && u >= 1 && 0 < v <= 1/2 &&
      dim >= 1 && Element[dim, Integers]]
];

check["Liouville truncation tail, geometric majorant",
  FullSimplify[Sum[10^(-n-j), {j, 0, Infinity}] < 2 10^(-n),
    Element[n, Integers] && n >= 1]
];

check["Liouville powers, exact difference quotient",
  FullSimplify[Sum[aa^(i - 1 - j) bb^j, {j, 0, i - 1}] ==
    (aa^i - bb^i)/(aa - bb), aa > bb > 0 && Element[i, Integers] && i >= 1]
];

Print[$Version];
Scan[Print[First[#], " => ", Last[#]] &, checks];
If[!AllTrue[Last /@ checks, TrueQ], Exit[1]];
