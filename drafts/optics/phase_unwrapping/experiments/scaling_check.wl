ClearAll[check, u, h, r, eps, nu, rho, d, t, theta, tau, w, upper,
  relative, coefficient, span, previous, current, base, scale, limit];

Print["Wolfram Language ", $Version];
failed = 0;
check[name_, result_] := Module[{},
  Print[name, " = ", ToString[result, InputForm]];
  If[!TrueQ[result], failed++]
];

check["local gap factorization",
  Expand[(rho u - (2 eps + nu (2 r - u))) -
    ((rho + nu) (u - 2 h) + 2 (rho h - eps - nu (r - h)))] === 0];

check["conjugate polynomial identity for integer d >= 1",
  FullSimplify[(t - theta) Sum[theta^j t^(d - j), {j, 0, d}] ==
    t^(d + 1) - theta^(d + 1),
    Element[d, Integers] && d >= 1 && Element[t, Complexes] &&
      theta > 0 && t != 0 && t != theta]];

normExamples = Table[
  With[{poly = t^m - 2, sample = 17 t^(m - 1) + Sum[j t^(m - 1 - j), {j, 1, m - 1}]},
    Resultant[poly, sample, t]],
  {m, 2, 8}];
Print["sample resultants for m = 2 through 8 = ", normExamples];
check["sample resultants are nonzero integers", AllTrue[normExamples, IntegerQ[#] && # != 0 &]];

check["epsilon axis inversion",
  FullSimplify[2 eps (upper (2 Pi/eps)^d/upper)^(1/d) == 4 Pi,
    Element[d, Integers] && d >= 1 && eps > 0 && upper > 0]];
check["nu axis inversion",
  FullSimplify[nu ((4 Pi upper^(1/d)/nu)^(d/(d + 1)))^((d + 1)/d) ==
    4 Pi upper^(1/d),
    Element[d, Integers] && d >= 1 && nu > 0 && upper > 0]];

check["large-h interval joins",
  FullSimplify[3 tau/(3 tau w) == 1/w, 0 < 3 tau < 1 && w > 0]];
check["large-h last interval endpoint",
  FullSimplify[1/((3 tau/(2 h)) (3 tau)^(d - 1)) == 2 h/(3 tau)^d,
    h > 0 && 0 < 3 tau < 1 && Element[d, Integers] && d >= 1]];
check["large-h axis epsilon normalization",
  FullSimplify[eps (coefficient h eps^(-d)/h)^(1/d) == coefficient^(1/d),
    h > 0 && eps > 0 && coefficient > 0 && Element[d, Integers] && d >= 1]];
check["large-h axis nu normalization",
  FullSimplify[nu (coefficient h^(1/(d + 1)) nu^(-d/(d + 1)))^((d + 1)/d)/h^(1/d) ==
    coefficient^((d + 1)/d),
    h > 0 && nu > 0 && coefficient > 0 && Element[d, Integers] && d >= 1]];

check["lower comparison with capped scale",
  Resolve[ForAll[{base, scale, limit, coefficient},
    Implies[base >= 0 && scale >= 0 && 0 < coefficient <= 1,
      Max[base, Min[coefficient scale, limit]] >= coefficient Max[base, Min[scale, limit]]]], Reals]];
check["upper comparison with capped scale",
  Resolve[ForAll[{base, scale, limit, coefficient},
    Implies[base >= 0 && scale >= 0 && coefficient >= 1,
      Max[base, Min[coefficient scale, limit]] <= coefficient Max[base, Min[scale, limit]]]], Reals]];

If[failed == 0, Print["All symbolic checks passed."], Print[failed, " check(s) did not pass."]];
Quit[If[failed == 0, 0, 1]];
