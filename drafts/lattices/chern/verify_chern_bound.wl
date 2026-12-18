(* WolframScript: wolframscript -file verify_chern_bound.wl
   Two orbitals, periodic bulk, kx and ky real modulo 2 Pi.
   Lattice constants and the energy scale are 1. The Fourier half-widths
   m,n are positive integers. No spectral flattening is assumed.
   The residue theorem and mixed-area root bound are inputs of the proof.
   This file checks the explicit construction and its algebraic ingredients. *)
ClearAll["Global`*"];
check[label_, test_] := If[TrueQ[test],
  Print[label, "  OK"], Print[label, "  FAILED: ", test]; Exit[1]];

d[x_, y_] := {Sin[x] Cos[y], Cos[x] Sin[y],
              1 - 2 (1 + Cos[x]) (1 + Cos[y])};
jac = Det[D[Take[d[x, y], 2], {{x, y}}]];

(* The first two squared components in variables u=Cos[x], v=Cos[y]. *)
transverse = (1 - u^2) v^2 + u^2 (1 - v^2);
domain = -1 <= u <= 1 && -1 <= v <= 1;
mass = 1 - 2 (1 + u) (1 + v);
check["Complete zero set", Resolve[ForAll[{u, v}, Implies[domain,
  Equivalent[transverse == 0, (u == 0 && v == 0) || (u^2 == 1 && v^2 == 1)]]], Reals]];
check["Uniform direct band gap > 1/2", Resolve[ForAll[{u, v},
  Implies[domain, transverse + mass^2 > 1/16]], Reals]];

points = Join[Tuples[{0, Pi}, 2], Tuples[{Pi/2, 3 Pi/2}, 2]];
rootData = ({jac, Last[d[x, y]]} /. Thread[{x, y} -> #]) & /@ points;
signs = Sign[Times @@@ rootData];
Print["{momentum Jacobian, mass} at the eight zeros: ", rootData];
check["Eight simple gapped cones", FreeQ[rootData, 0]];
check["Absolute Chern number = 3", Abs[Total[signs]/2] == 3];

(* A finite Laurent representation makes the hopping cutoff explicit. *)
cosLaurent[z_] := (z + 1/z)/2;
sinLaurent[z_] := (z - 1/z)/(2 I);
laurent = {sinLaurent[z] cosLaurent[w], cosLaurent[z] sinLaurent[w],
  1 - 2 (1 + cosLaurent[z]) (1 + cosLaurent[w])};
shifted = Expand[z w laurent];
check["Fourier support in the unit square",
  And @@ (Function[p, PolynomialQ[p, {z, w}] &&
    Exponent[p, z] <= 2 && Exponent[p, w] <= 2] /@ shifted)];

(* Chain rule verifies the local orientation factor of the torus covering. *)
scaledJac = Det[D[Take[d[m x, n y], 2], {{x, y}}]];
check["Covering Jacobian factor m n", Simplify[
  scaledJac - m n (jac /. {x -> m x, y -> n y})] === 0];
check["Rectangular maximum from the polygon area",
  Simplify[3 (2 m) (2 n)/4 == 3 m n]];

(* A nonphysical pair contributes one eigenvalue of each sign. *)
pair = {{0, a + I b}, {a - I b, 0}};
check["Conjugate-pair characteristic polynomial",
  Expand[CharacteristicPolynomial[pair, t] - (t^2 - a^2 - b^2)] === 0];
check["Pair determinant negative", FullSimplify[Det[pair] < 0,
  Element[{a, b}, Reals] && a^2 + b^2 > 0]];
areaAt[s_] := s^2 area;
mixedArea[s_, t_] := Expand[areaAt[s + t] - areaAt[s] - areaAt[t]];
check["Complex root count and probe intersection bound",
  {mixedArea[1, 1], mixedArea[1, 1/2]} === {2 area, area}];
check["Signature bound with a half-polygon of probes",
  Simplify[(2 area - 2 areaAt[1/2])/2 == 3 area/4]];

(* Independent exact Gram matrix on a non-square saturating model. *)
{mx, ny} = {2, 3};
lifted = Flatten[Table[(# + 2 Pi {i, j})/{mx, ny} & /@ points,
  {i, 0, mx - 1}, {j, 0, ny - 1}], 2];
probes = Tuples[{Range[0, mx - 1], Range[0, ny - 1]}];
evaluation = Table[Exp[I p.k], {k, lifted}, {p, probes}];
weights = Flatten[ConstantArray[(Last[#]/(mx ny First[#]) &) /@ rootData, mx ny]];
gram = RootReduce[ConjugateTranspose[evaluation].DiagonalMatrix[weights].evaluation];
check["(2,3): 48 roots, absolute Chern number 18",
  Length[DeleteDuplicates[lifted]] == 48 && Abs[Total[Sign[weights]]/2] == 18];
check["(2,3): six independent Fourier probes", MatrixRank[RootReduce[evaluation]] == 6];
check["(2,3): exact zero residue matrix", gram == ConstantArray[0, {6, 6}]];

(* For the Euclidean-cutoff consequence, s>0 is a fixed seed radius,
   R tends to infinity, and the integer covering factor is Floor[R/s].
   The two bounding factors follow from R/s-1 < Floor[R/s] <= R/s. *)
check["Squeeze for the disk-cutoff covering density",
  Assuming[s > 0, FullSimplify[
    Limit[{(radius/s - 1)^2, (radius/s)^2}/radius^2, radius -> Infinity] ==
    {1/s^2, 1/s^2}]]];
