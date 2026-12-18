(* Reviewer A, round 1. Exact scalar checks in the conventions of the draft. *)
ClearAll[check, u, v, j, a, s, t, q, c, y, p, ell, eta, l, d];
failures = 0;
check[label_, value_, expected_] := Module[{passed = SameQ[value, expected]},
  Print[label, ": ", InputForm[value], If[passed, " [OK]", " [FAIL]"]];
  If[!passed, failures++];
];
Print["Wolfram Language ", $Version];

(* u is the dimensionless squared radial coordinate; v >= 0 and j >= 0. *)
lap[f_] := 2 D[f, u] + 2 u D[f, {u, 2}];
check["Exterior radial log-Laplacian residual",
  FullSimplify[lap[-u-v+(j-1) Log[u+v]] - (-2+2 (j-1) v/(u+v)^2),
    u >= 1 && v >= 0 && j >= 0], 0];
check["Curvature lower bound at j=0",
  Reduce[u >= 1 && v >= 0 && -2 - 2 v/(u+v)^2 < -5/2, {u,v}, Reals], False];
check["Conservative Green coefficient", 52*45/(2 Pi) < 373, True];
check["Log singularity majorant integral",
  FullSimplify[2 Integrate[Log[a/t], {t,0,a}, Assumptions -> a > 0] - 2 a, a > 0], 0];

(* a and s are positive real slopes and thresholds; 1 < q < 2. *)
check["Cutoff Mellin numerator residual",
  FullSimplify[Integrate[(a t-s) t^(-q-1), {t,s/a,Infinity},
    Assumptions -> a > 0 && s > 0 && 1 < q < 2] - a^q s^(1-q)/(q(q-1)),
    a > 0 && s > 0 && 1 < q < 2], 0];
cutoff[c_] := 2^(2/c) Gamma[3/2-1/c]/(Sqrt[Pi] Gamma[1-1/c]);
check["Construction coefficient c -> 1+", Limit[cutoff[c], c -> 1, Direction -> "FromAbove"], 0];
check["Construction coefficient c -> 2-", Limit[cutoff[c], c -> 2, Direction -> "FromBelow"], 2/Pi];
check["Logarithmic support threshold increasing", FullSimplify[D[ell-Log[1+ell], ell] > 0, ell > 0], True];
check["Output-tail exponent stationary value",
  FullSimplify[((1-l^2)/2-eta(1-l)^2/(1-eta) /. l -> 2 eta/(1+eta)) - (1-eta)/(2(1+eta)),
    0 < eta < 1], 0];

(* In hbar=1 Cartesian units, psi(x)=1 on [0,1] and is already normalized.
   For 0<x<1 let a=min(x,1-x)>0. The Fourier integral is over [-a,a]. *)
check["Box-wave Wigner Fourier residual",
  FullSimplify[Integrate[Exp[-2 I p y], {y,-a,a}, Assumptions -> a > 0 && p > 0] - Sin[2 a p]/p,
    a > 0 && p > 0], 0];
check["Absolute sine half-period mass",
  Integrate[Sin[t], {t,0,Pi}], 2];

Print["Failed checks: ", failures];
Exit[If[failures == 0, 0, 1]];
