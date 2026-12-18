(* Algebraic checks for the adaptive two-frequency minimax asymptotic. *)
ClearAll["Global`*"];

check[label_, actual_, expected_: True] := Module[{pass},
  pass = SameQ[actual, expected] || TrueQ[FullSimplify[actual == expected]];
  Print[label, ": ", ToString[actual, InputForm], If[pass, " [OK]", " [FAIL]"]];
  If[! pass, Exit[1]]
];

realPositive = Element[{u, v, aa, rr}, Reals] && u > 0 && v > 0 && aa > 0 && rr > 0;
s0 = 2 Pi (pp + qq)/(u + v);
residuals = FullSimplify[{u s0 - 2 Pi pp, v s0 - 2 Pi qq}, realPositive];
target = 2 Pi ((pp + qq) u/(u + v) - pp);
check["opposite residuals at balanced time", FullSimplify[residuals - {target, -target}], {0, 0}];

timeScale = (u + v) rr/(2 Pi);
lat = {{1/timeScale, 0}, {2 Pi u/((u + v) window), -2 Pi/window}};
check["normalized lattice determinant", FullSimplify[-Det[lat]], 4 Pi^2/(rr (u + v) window)];

area = 4 Integrate[1 - lam x, {x, 0, 1}];
check["hexagon area", area, 4 - 2 lam];
criticalBasis = {{1, 0}, {1/2, 1 - lam/2}};
check["critical-basis determinant", Together[Det[criticalBasis] - area/4], 0];
check["critical-basis sloped boundary", FullSimplify[(criticalBasis[[2, 2]] + lam criticalBasis[[2, 1]])], 1];

geoAssumptions = Element[{lam, eta, x}, Reals] && 0 <= lam <= 1/2;
check["vertical-fiber correction is strictly inside the sloped sides",
  FullSimplify[eta/2 < 1 - lam x, geoAssumptions && 0 < eta < 1 && 0 < x < 1]];
check["ordinary even-return margin at x = 1",
  FullSimplify[2 detv > 1, geoAssumptions && detv > 1 - lam/2]];

check["ordinary odd/even residual increments before reducing modulo one",
  FullSimplify[{2 jj, 2 jj + 1} (1/2 + 1/(4 ll)) -
    {jj + jj/(2 ll), jj + 1/2 + (2 jj + 1)/(4 ll)}, ll != 0], {0, 0}];
check["short-period design vertical generator",
  FullSimplify[(2 Pi/window) (2 (1/2 + eta window/(4 Pi)) - 1), window > 0], eta];

window = 2 ee + 2 dd rr;
lambda = dd rr/window;
check["phase and calibration window", FullSimplify[rr window (1 - lambda/2)],
  (3 dd rr^2)/2 + 2 ee rr];
check["short-period window", Expand[rr window], 2 dd rr^2 + 2 ee rr];

cross = Solve[{2 zz + 3 ww/2 == cap, 2 zz + 2 ww == kap cap}, {zz, ww}][[1]];
check["crossover epsilon times range", Together[zz /. cross], -((cap (-4 + 3 kap))/2)];
check["crossover delta times squared range", Together[ww /. cross], 2 cap (-1 + kap)];
check["dimensionless crossover ratio",
  FullSimplify[cap ww/zz^2 /. cross, cap > 0 && 1 < kap < 4/3],
  (8 (-1 + kap))/(-4 + 3 kap)^2];
calibrationShare = 4 frac/(1 - 3 frac/2)^2;
check["dimensionless calibration ratio increases along the ordinary branch",
  FullSimplify[D[calibrationShare, frac] > 0, 0 <= frac < 2/3]];

root = 2 cap/(bb + Sqrt[bb^2 + 4 aa cap]);
check["positive quadratic root residual",
  FullSimplify[aa root^2 + bb root - cap, aa >= 0 && bb >= 0 && aa + bb > 0 && cap > 0], 0];
check["critical-frequency candidates decrease with each successive local multiple",
  FullSimplify[(jj + 2)/(jj + 1) < (jj + 1)/jj, jj > 0]];

(* In each finite example all candidate intervals are checked with exact rationals
   after extracting the common factor Pi. The time cutoff is open on the left. *)
collisionPairs[carrier_, cutoff_, extent_, offset_, calibration_] := Module[
  {total = Total[carrier], intercept = 2 offset + 2 calibration extent,
    upperQ, candidates, overlaps},
  upperQ = Floor[(total extent + 2 intercept)/(2 Pi)];
  candidates = Flatten[Table[With[{center = q carrier[[1]]/total, halfWidth = intercept/(2 Pi)},
    Table[{p, q - p}, {p, Ceiling[center - halfWidth], Floor[center + halfWidth]}]],
    {q, 0, upperQ}], 1];
  overlaps[point_] := Module[{lower, upper},
    lower = Max[(2 Pi point - intercept)/(carrier - calibration)];
    upper = Min[extent, Sequence @@ ((2 Pi point + intercept)/(carrier + calibration))];
    TrueQ[lower <= upper && upper > cutoff]
  ];
  Select[candidates, overlaps]
];

ordinaryCarrier = 2 Pi (101/100) ({1, 1} + {1, -1} (2/204));
check["finite ordinary design beyond the short-period bound",
  collisionPairs[ordinaryCarrier, 1/5, 100, Pi/1000, Pi/20000], {}];
shortCarrier = 2 Pi (187/100) ({1, 1} + {1, -1} (101/200) (21/4000));
check["finite short-period design beyond the ordinary bound",
  collisionPairs[shortCarrier, 27/50, 100, 21 Pi/4000, 0], {}];
check["exact upper-band endpoint has a collision just past the cutoff",
  collisionPairs[{4 Pi, 4 Pi}, 1/2, 3/4, Pi/1000, 0], {{1, 1}}];

Print["All checks passed."];
