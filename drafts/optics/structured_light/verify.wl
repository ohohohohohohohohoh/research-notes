(* Run with wolframscript -file verify.wl. All checks use exact inputs.
   Real pre-clipping intensities (DN), angles in radians, f(t+2 Pi)=f(t).
   Fixed phase-only sampling, common upper threshold, nonzero fundamental,
   no noise or quantization. h >= 1 and r >= 0 are integers. *)
ClearAll["Global`*"];
check[label_, condition_] := If[TrueQ[condition],
  Print["PASS  ", label], Print["FAIL  ", label, " -> ", condition]; Exit[1]];
Print["Wolfram ", $Version];

(* The DFT geometric sum off the target bin and its alias-free index range. *)
geo = FullSimplify[(s - 1) Sum[s^j, {j, 0, n - 1}] - (s^n - 1),
  Assumptions -> Element[n, Integers] && n >= 1 && s != 0 && s != 1];
check["finite geometric sum", geo === 0];
check["H+2 grid: only index 1 can equal 1 modulo H+2",
  Resolve[ForAll[{h, k}, Implies[h >= 1 && -h <= k <= h,
    -(h + 2) < k - 1 < h + 2]], Reals]];

(* Ordered distinct nonzero z_i give full row rank: consecutive Laurent
   columns are a Vandermonde minor after scaling rows. Symbolic instance. *)
nodes = Array[u, 5];
minor = Table[nodes[[i]]^(j - 3), {i, 5}, {j, 5}];
vprod = Product[nodes[[j]] - nodes[[i]], {j, 2, 5}, {i, 1, j - 1}];
check["generic five-node Laurent minor, symbolic residual",
  Factor[Det[minor] (Times @@ (nodes^2)) - vprod] === 0];

(* Witness for <= H+1 distinct nodes. Q is monic of degree H+1.
   z^(-H) Q has a nonzero +1 Fourier coefficient and vanishes at all nodes.
   For a complex witness at least one of its real/imaginary parts changes
   the real fundamental pair. Check H=3 and all allowed positive node counts. *)
check["no-clipping lower-bound polynomials on arbitrary symbolic nodes",
  And @@ Table[With[{p = Expand[z^(4 - d) Product[z - nodes[[j]], {j, d}]]},
    Coefficient[p, z, 4] === 1 &&
    And @@ Table[Expand[p /. z -> nodes[[i]]] === 0, {i, d}]], {d, 1, 4}]];
check["multiplicity bound for overlapping windows, all H and r >= 1",
  Resolve[ForAll[{h, r}, Implies[h >= 1 && r >= 1,
    2 h + r < (h + 1) (r + 1)]], Reals]];

(* H=3: exact linear decoding map on eight uniform phase steps.
   Column order is DC, cos(t), sin(t), ..., cos(3t), sin(3t). *)
row[t_, order_] := Prepend[Flatten[Table[{Cos[k t], Sin[k t]}, {k, order}]], 1];
grid8 = Table[j Pi/4, {j, 0, 7}];
design8 = row[#, 3] & /@ grid8;
alternating = Table[(-1)^j, {j, 0, 7}];
readFundamental = Transpose[design8[[All, {2, 3}]]]/4;
target = IdentityMatrix[7][[{2, 3}]];
check["8-point parity vanishes on DC and harmonics 1 through 3",
  Simplify[alternating . design8] === ConstantArray[0, 7]];

decode[missing_] := Module[{keep, restore, decoder},
  keep = Delete[Range[8], missing];
  restore = IdentityMatrix[8][[All, keep]];
  restore[[missing]] = -alternating[[missing]] alternating[[keep]];
  decoder = readFundamental . restore;
  {MatrixRank[design8[[keep]]],
   Simplify[decoder . design8[[keep]] - target],
   Sort[Simplify[Eigenvalues[decoder . Transpose[decoder]]]]}];
cases = decode /@ Range[8];
check["rank after each single loss", cases[[All, 1]] === ConstantArray[7, 8]];
check["all eight symbolic decoding residual matrices vanish",
  cases[[All, 2]] === ConstantArray[0, {8, 2, 7}]];
check["squared noise gains of each fixed seven-value decoder",
  cases[[All, 3]] === ConstantArray[{1/4, 3/4}, 8]];
Print["eight-mask ranks = ", cases[[All, 1]], ", squared gains = ", First[cases][[3]]];

(* An actual clipping collision on the seven-step grid, including strict
   threshold margins. Its exact phase difference lies in (0, Pi/2). *)
f[t_] := 240 + 16 Cos[t] + 4 Sin[t];
g[t_] := f[t] + 1 + 2 Sum[Cos[k t], {k, 1, 3}];
grid7 = Table[2 Pi j/7, {j, 0, 6}];
rawF = RootReduce /@ (f /@ grid7);
rawG = RootReduce /@ (g /@ grid7);
mask[v_] := Map[# >= 255 &, v];
camera[v_] := Map[Min[255, #] &, v];
check["only index zero is saturated in each seven-frame signal",
  mask[rawF] === mask[rawG] === Prepend[ConstantArray[False, 6], True]];
check["strict exceedance and identical clipped observations",
  {First[rawF], First[rawG]} === {256, 263} &&
  camera[rawF] === camera[rawG]];
check["counterexample changes the phase by atan(1/38)",
  FullSimplify[Tan[ArcTan[4/16] - ArcTan[4/18]]] === 1/38];
Print["pre-clipping peaks = ", {First[rawF], First[rawG]},
  ", measured difference = ", camera[rawF] - camera[rawG]];
Print["phase gap (rad) = ArcTan[1/38] = ", N[ArcTan[1/38], 9]];
Exit[0];
