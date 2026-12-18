ClearAll["Global`*"];
Print["Wolfram Language ", $Version];

(* All phase quantities are radians. R,t,h are lengths, and k,delta
   are spatial angular frequencies. The symbolic parameters below are real. *)
shortWitness = Resolve[Exists[{distance, kappa, t, rho, h},
    kappa >= 0 && h > 0 && rho >= 0 && 0 <= t <= 2 h &&
    2 h kappa + rho < 2 Pi && 2 Pi <= distance <= t kappa + rho], Reals];
Print["Nonzero-lattice witness in the short lag window: ", shortWitness];

centerWitness = Resolve[ForAll[{kappa, delta, rho, range, h},
    Implies[kappa > 0 && delta >= 0 && rho >= 0 && range > 2 h && h > 0,
      Equivalent[Exists[t, 2 h < t <= range && t kappa <= rho - delta t],
        rho > 2 h (kappa + delta)]]], Reals];
Print["Zero-lattice witness criterion: ", centerWitness];

tilingCases = {
   Resolve[Exists[{z, total, a, u}, z >= 1 && total >= 1 && a >= 0 &&
      -1 < u < 1 && -1 < z + a (total - u) < 1], Reals],
   Resolve[Exists[{z, total, a, u}, z <= -1 && total <= -1 && a >= 0 &&
      -1 < u < 1 && -1 < z + a (total - u) < 1], Reals],
   Resolve[Exists[{zp, zm, ap, am, u}, zp >= 1 && zm <= -1 && ap >= 0 &&
      am >= 0 && -1 < u < 1 && -1 < zp - ap u < 1 &&
      -1 < zm - am u < 1], Reals]};
Print["Projected-cube lattice interior cases (expect all False): ", tilingCases];

rankOneDeterminants = Table[With[{a = Array[alpha, d]},
    Expand[Det[IdentityMatrix[d] + Outer[Times, a, ConstantArray[1, d]]] -
      (1 + Total[a])]], {d, 1, 6}];
Print["Projected-cube determinant residuals in dimensions 1 to 6: ",
  rankOneDeterminants];

projectionShear = FullSimplify[With[{theta = kappa t + u,
     phase = alpha kappa t + v},
   {theta - kappa t, phase - alpha theta} - {u, v - alpha u}]];
Print["Longitudinal/transverse shear residual: ", projectionShear];

scaledCoefficient = FullSimplify[
   (rho / period) ((kappa gain / rho^d) / period)^(1/d) -
   (kappa gain / period^(d + 1))^(1/d),
   Assumptions -> rho > 0 && period > 0 && kappa > 0 && gain > 0 &&
     Element[d, PositiveIntegers]];
Print["Scaled transverse radius residual in general dimension: ", scaledCoefficient];

fluxDeterminants = Table[With[{velocities = Array[velocity, d]},
    Table[Expand[Det[Join[{velocities}, Delete[IdentityMatrix[d], i]]] -
       (-1)^(i + 1) velocities[[i]]], {i, d}]], {d, 1, 6}];
Print["Swept-face Jacobian residuals in dimensions 1 to 6: ", fluxDeterminants];

primitive = (2^d (rho^d - (rho - delta t)^d)) / (d delta);
fluxIntegral = FullSimplify[
   {primitive /. t -> 0, D[primitive, t] - (2 (rho - delta t))^(d - 1) 2},
   Assumptions -> Element[d, PositiveIntegers] && rho > delta t >= 0 && delta > 0];
Print["Swept-face integral initial and derivative residuals: ", fluxIntegral];

If[shortWitness =!= False || centerWitness =!= True ||
   tilingCases =!= ConstantArray[False, 3] ||
   rankOneDeterminants =!= ConstantArray[0, 6] ||
   projectionShear =!= {0, 0} || scaledCoefficient =!= 0 ||
   fluxDeterminants =!= Table[ConstantArray[0, d], {d, 1, 6}] ||
   fluxIntegral =!= {0, 0}, Exit[1]];
Exit[0];
