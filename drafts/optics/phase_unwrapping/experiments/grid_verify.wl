ClearAll[eps, delta, cap, t, a, b, anchor, gap, base, d, v, w, r, z,
  test, cycleDistance, overlapExists, design, example];

test[name_, result_] := Module[{},
  Print[name, ": ", ToString[result, InputForm]];
  If[result =!= True, Exit[1]]
];

Print[$Version];

test["uncertainty endpoint sum",
  FullSimplify[(eps + delta cap) + (eps + delta (cap - t)) ==
    2 eps + delta (2 cap - t), 0 <= t <= cap && eps >= 0 && delta >= 0]];

test["endpoint threshold bracket",
  Resolve[ForAll[{ep, de, l, dt},
    Implies[ep >= 0 && de >= 0 && 0 <= dt <= l,
      2 ep + de l <= 2 ep + de (2 l - dt) <= 2 ep + 2 de l]], Reals]];

test["radix closest-integer reduction",
  FullSimplify[(base^v w) base^(d - v - 1)/base^d == w/base,
    base >= 2 && 0 <= v < d && Element[{base, d, v, w}, Integers]]];

test["nonzero residue separation",
  Resolve[ForAll[{base, r, z},
    Implies[base >= 2 && 1 <= r <= base - 1 && (z <= 0 || z >= 1),
      Abs[r - base z] >= 1]], Reals]];

test["band inclusion from rounding and terminal offset",
  Resolve[ForAll[{a, b, anchor, gap, base, k},
    Implies[0 < a < b && anchor == (a + b)/2 && gap == b - anchor &&
      base >= 2 && base gap >= 2 b && anchor <= k <= anchor + gap/2,
      a <= k <= k (1 + 1/base) <= b]], Reals]];

test["phase-margin allocation",
  Resolve[ForAll[{base, phasePart, wavePart},
    Implies[base >= 2 && 0 <= phasePart <= 1/8 && 0 <= wavePart <= 1/8,
      (phasePart + wavePart) (2 + 1/base) < 1]], Reals]];

test["nearest-lift inequalities",
  Resolve[ForAll[{base, tau},
    Implies[base >= 2 && 0 <= tau && 4 base tau <= 1,
      1/4 + tau < 1/2 && (base + 1) tau < 1/2 &&
        (base + 1/2) tau < 1/2]], Reals]];

test["exact interval form of a single wrapped inequality",
  Resolve[ForAll[{position, k, waveError, width, wrap},
    Implies[0 <= waveError < k && width >= 0,
      Equivalent[Abs[k position - wrap] <= width - waveError position,
        (wrap - width)/(k - waveError) <= position <=
          (wrap + width)/(k + waveError)]]], Reals]];

test["drift exponent from floor-scaled base",
  And @@ Table[FullSimplify[(delta^(-1/(d + 1)))^d ==
    delta^(-d/(d + 1)), delta > 0], {d, 1, 8}]];

cycleDistance[numerator_, denominator_] := With[
  {residue = Mod[numerator, denominator]}, Min[residue, denominator - residue]/denominator
];

test["exact exhaustive radix gaps for bases 2..7 and d=1..4",
  And @@ Flatten[Table[
    With[{denominator = base^d},
      Min[Table[Max[Table[cycleDistance[q base^(j - 1), denominator],
        {j, 1, d}]], {q, 1, denominator - 1}]] == 1/base],
    {base, 2, 7}, {d, 1, 4}]]];

(* Position u = t/(2 Pi). The lower limit is open and equals 2 h/(2 Pi). *)
overlapExists[waveNumbers_, e_, waveError_, lowerLimit_, range_] := Module[
  {width = 2 e + 2 waveError range, intervals = {{lowerLimit, range}}},
  If[! TrueQ[lowerLimit < range], Return[False]];
  Do[
    intervals = Flatten[Table[
      With[{lower = interval[[1]], upper = interval[[2]]},
        Table[
          {Max[lower, (wrap - width)/(k - waveError)],
            Min[upper, (wrap + width)/(k + waveError)]},
          {wrap, Ceiling[k lower - width], Floor[k upper + width]}]],
      {interval, intervals}], 1];
    intervals = Select[intervals, TrueQ[#[[1]] <= #[[2]] && #[[2]] > lowerLimit] &];
    If[intervals === {}, Return[False]],
    {k, waveNumbers}];
  intervals =!= {}
];

design[lower_, upper_, step_, base_, d_] := Module[
  {denominator = base^d, center = (lower + upper)/2, k},
  k = If[step == 0, center, step denominator Ceiling[center/(step denominator)]];
  {k Join[{1}, Table[1 + base^(j - 1)/denominator, {j, 1, d}]],
    denominator/(2 upper)}
];

example[step_, base_, d_, e_, waveError_] := Module[
  {waveNumbers, range, lower = 1, upper = 4, lowerLimit = 1/8},
  {waveNumbers, range} = design[lower, upper, step, base, d];
  And[And @@ (lower <= # <= upper & /@ waveNumbers),
    step == 0 || And @@ (IntegerQ[RootReduce[#/step]] & /@ waveNumbers),
    ! overlapExists[waveNumbers, e, waveError, lowerLimit, range]]
];

test["exact rational and irrational grid feasibility examples",
  And[example[0, 4, 2, 1/64, 0],
    example[1/100, 4, 2, 0, 1/128],
    example[Sqrt[2]/100, 4, 2, 1/128, 1/256],
    example[Sqrt[3]/100, 3, 2, 0, 0],
    example[1/1000, 5, 3, 1/160, 1/2000]]];

test["exact grid period yields a collision at the boundary",
  overlapExists[{2, 13/5, 3}, 0, 0, 1/8, 5]];

test["grid period equal to 2 h first causes failure at twice the period",
  And[! overlapExists[{2, 13/5, 3}, 0, 0, 5, 999/100],
    overlapExists[{2, 13/5, 3}, 0, 0, 5, 10]]];

Print["All checks passed."];
