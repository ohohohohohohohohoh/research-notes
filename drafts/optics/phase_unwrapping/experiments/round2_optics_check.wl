(* Narrow-window, three-channel pure calibration conversion.
   All parameters are real. a,b,delta are angular wavenumbers per unit
   length, a>0, b>a, delta>0. R,h and wavelength are lengths.
   R and the limiting coefficient L are positive, 0<2h<2 Pi/b,
   and the independent phase-error bound epsilon is exactly zero.
   The dimensionless scale sigma is positive and tends to zero.
   Nominal designs may depend on the error budget. *)
ClearAll["Global`*"];

Print["Wolfram Language ", $Version];
failed = 0;
check[label_, expression_] := (
  Print[label, " = ", ToString[expression, InputForm]];
  If[! TrueQ[expression], failed++]
);
show[label_, value_] := Print[label, " = ", ToString[value, InputForm],
  " ; decimal = ", ToString[N[value, 16], InputForm]];

pStar = (Sqrt[61] - 7)/12;
gStar = (901 - 61 Sqrt[61])/216;
basis[p_] := {{1, 1/2 + p, 1/2 - p}, {-2 p, 3/2 - p, 1/2}, {2 p, 1/2 + 2 p, 3/2 + p}};
check["candidate determinant",
  FullSimplify[Det[basis[pStar]] == gStar]];

section = Polygon[{{-2, -2}, {0, -2}, {2, 0}, {2, 2}, {0, 2}, {-2, 0}}];
area = Area[section];
bodyVolume = FullSimplify[Integrate[area (1 - Abs[t]/2)^2, {t, -1, 1}]];
halfBodyVolume = bodyVolume/2^3;
packingFraction = FullSimplify[halfBodyVolume/gStar];
check["normalized section area, body volume and packed-body volume",
  {area, bodyVolume, halfBodyVolume} == {12, 14, 7/4}];
check["positive strict packing loss",
  FullSimplify[0 < packingFraction < 1]];

calibrationLimit = (2 Pi)^3/(4 a gStar);
coefficient = FullSimplify[(a calibrationLimit)^(1/3), a > 0];
check["exact finite-scale identity along the pure-calibration path",
  FullSimplify[(sigma^3 calibration)^2 (length sigma^(-2))^3 == calibration^2 length^3,
    sigma > 0 && calibration > 0 && length > 0]];
check["critical equation and physical coefficient",
  FullSimplify[
    Equivalent[a length (2 calibration length)^2 gStar/(2 Pi)^3 == 1,
      calibration^2 length^3 == calibrationLimit],
    a > 0 && calibration > 0 && length > 0]];
check["nondimensional cubic rescaling",
  FullSimplify[(delta/a)^2 (a range)^3 == a delta^2 range^3,
    a > 0 && range > 0 && delta > 0]];
check["nondimensional range coefficient",
  FullSimplify[coefficient == 2 Pi/(4 gStar)^(1/3), a > 0]];

lambdaConversion = FullSimplify[calibrationLimit /. a -> 2 Pi/lambdaMax, lambdaMax > 0];
check["angular-wavenumber wavelength form",
  FullSimplify[lambdaConversion == Pi^2 lambdaMax/gStar, lambdaMax > 0]];
check["cyclic-wavenumber wavelength form",
  FullSimplify[lambdaConversion/(2 Pi)^2 == lambdaMax/(4 gStar), lambdaMax > 0]];
check["short window in optical path difference or reflection stand-off",
  FullSimplify[{Pi/(2 Pi/lambdaMin), Pi/(4 Pi/lambdaMin)} ==
    {lambdaMin/2, lambdaMin/4}, lambdaMin > 0]];
check["stand-off cubic law equals optical-path law after doubling length",
  FullSimplify[(2 delta)^2 (range/2)^3 == delta^2 range^3/2, delta > 0 && range > 0]];
check["equal nominal wavenumbers have an admissible short-window collision beyond 2h",
  FullSimplify[Exp[I a (2 Pi/a)] == 1, a > 0] &&
  Resolve[ForAll[{a, b, h, p}, Implies[0 < a < b && h > 0 && p > 0 && 2 h b < p,
    2 h a < p]], Reals]];

show["G0", gStar];
show["a times physical cubic coefficient", FullSimplify[a calibrationLimit]];
show["limit of (a R) (delta/a)^(2/3)", coefficient];
show["limit of (R/lambdaMax) (delta/a)^(2/3) for optical path difference",
  FullSimplify[coefficient/(2 Pi)]];
show["packing fraction of K/2", packingFraction];
show["unfilled volume fraction", FullSimplify[1 - packingFraction]];
show["normalized range constant divided by the volume-bound range constant",
  FullSimplify[packingFraction^(1/3)]];

Print["The optical constants use pure independent calibration errors and a fixed positive short window."];
Print["The optimal coefficient allows a different nominal design at each budget."];
If[failed != 0, Print[failed, " check(s) did not pass."]; Quit[1]];
Print["All optical conversion checks passed."];
