(* Two orbitals per cell on Z^2; lattice spacing and energy unit are 1.
   z,w are nonzero complex Bloch variables. E is complex; radii are
   strictly positive. Finite domains use hard cuts without wrap-around. *)
ClearAll["Global`*"];
check[label_, actual_, expected_] := Module[{},
  Print[label, " = ", ToString[actual, InputForm]];
  If[! TrueQ[actual === expected], Print["FAILED: ", label]; Exit[1]]
];

a = 2 z + 1/(2 z);
b = z + 5/(2 z);
up = {{0, 1}, {1, I}};
h = DiagonalMatrix[{a, b}] + w up;
denA = energy - a; denB = energy - b;
p = denA denB;
f = Det[energy IdentityMatrix[2] - h];
check["characteristic residual", Together[f - (p - I w denA - w^2)], 0];

energy0 = 3 I/2;
rowNumerator = Expand[Cancel[z^2 p /. energy -> energy0]];
roots = z /. Solve[rowNumerator == 0, z];
check["root factorization residual", Expand[rowNumerator -
  2 (z - I) (z + I/4) (z + I) (z - 5 I/2)], 0];
moduli = Sort[Abs /@ roots];
check["ordered root moduli", moduli, {1/4, 1, 1, 5/2}];
radii = {1/8, 1/2, 3/2, 3};
check["x windings on the four root-free radius intervals",
  Table[Count[moduli, value_ /; value < r] - 2, {r, radii}], {-2, -1, 1, 2}];

disc = Discriminant[f, w];
check["discriminant residual", Together[disc - denA (4 denB - denA)], 0];
check["discriminant value and derivative at z=i",
  {disc, D[disc, z]} /. {z -> I, energy -> energy0}, {0, -30 I}];

(* For a positive horizontal hopping pair tR,tL, adjacent diagonal
   entries of the similarity transform have ratio Sqrt[tL/tR]. *)
assumptions = tR > 0 && tL > 0;
ratio = Sqrt[tL/tR];
check["horizontal similarity residuals", FullSimplify[
  {tR ratio, tL/ratio} - {Sqrt[tR tL], Sqrt[tR tL]}, assumptions], {0, 0}];
check["horizontal band edges", 2 Sqrt[#] & /@ {2 (1/2), 1 (5/2)}, {2, Sqrt[10]}];

(* Optional density-of-states check: derivatives of the two competing
   log radii along energy = energy0 + I epsilon, at real epsilon=0.
   Implicit differentiation gives d log|z|/d epsilon = Re[I/(z h'(z))]. *)
slopes = {Re[I/(z D[a, z]) /. z -> I], Re[I/(z D[b, z]) /. z -> -I]};
check["two middle log-radius slopes", slopes, {2/5, -2/7}];
check["slope jump", First[slopes] - Last[slopes], 24/35];

(* Independent finite cut with a split row and unequal interval lengths. *)
cells = {{0, 0}, {1, 0}, {2, 0}, {0, 1}, {2, 1}, {0, 2}, {1, 2}};
hop[delta_] := Switch[delta,
  {1, 0}, DiagonalMatrix[{2, 1}], {-1, 0}, DiagonalMatrix[{1/2, 5/2}],
  {0, 1}, up, _, ConstantArray[0, {2, 2}]];
cut = ArrayFlatten[Table[hop[cells[[j]] - cells[[i]]],
  {i, Length[cells]}, {j, Length[cells]}]];
rowChar[n_, pairProduct_] := Det[Table[Switch[j - i,
  0, energy, 1, -1, -1, -pairProduct, _, 0], {i, n}, {j, n}]];
intervals = {3, 1, 1, 2};
prediction = Times @@ (rowChar[#, 1] rowChar[#, 5/2] & /@ intervals);
check["irregular cut characteristic residual", Expand[CharacteristicPolynomial[cut, energy] - prediction], 0];
Print["All exact checks passed."];
