(* Run with wolframscript -file pair_coupler.wl. *)

ClearAll[edgeList, graph, adjacency, paths, oddPaths, oddCycles, p, mu,
  oddCycleBound, pairBound, reports, check, a, b, c, s, phi, theta,
  coupler, transformed, smallMinors, triangles, untouchedCycle, retained,
  permanent];

SetAttributes[check, HoldAll];
check[condition_] := Module[{result = condition},
  If[! TrueQ[result], Print["Verification failed: ", HoldForm[condition], " -> ", result]; Exit[1]]];

(* Vertices 1..5 form the pentagon and 6..10 form the pentagram. *)
edgeList = Join[
  Table[UndirectedEdge[i, 1 + Mod[i, 5]], {i, 5}],
  Table[UndirectedEdge[5 + i, 6 + Mod[i + 1, 5]], {i, 5}],
  Table[UndirectedEdge[i, 5 + i], {i, 5}]];
graph = Graph[Range[10], edgeList];
adjacency = Normal[AdjacencyMatrix[graph]];
check[VertexList[graph] == Range[10] && VertexDegree[graph] == ConstantArray[3, 10]];

paths[u_, v_] := Table[Length[FindPath[graph, u, v, {len}, All]], {len, 1, 9, 2}];
oddPaths = Table[
  Union[(paths @@ #) & /@ Select[Subsets[Range[10], {2}], adjacency[[Sequence @@ #]] == edge &]],
  {edge, {1, 0}}];
oddCycles = Table[Length[FindCycle[graph, {len}, All]], {len, 3, 9, 2}];
check[oddPaths == {{{1, 0, 4, 8, 0}}, {{0, 2, 4, 6, 4}}}];
check[oddCycles == {0, 12, 0, 20}];
Print["Adjacent / nonadjacent odd path counts at lengths 1, 3, 5, 7, 9: ", Flatten[oddPaths, 1]];
Print["Odd cycle counts at lengths 3, 5, 7, 9: ", oddCycles];

(* Conditioned on no active odd cycle, a gauge can commute with any one-pair
   coupler unless the two ports are joined by an active odd path. The total
   count on that pair is conserved. The conditional contribution is bounded
   by its expected count, since both laws agree on the pair-vacuum sector.
   Each path edge conditioned active has mean 1 + mu, an increment of 1.
   The path has two endpoint incidences, each contributing 1/6 to the pair. *)
mu = 1/10;
p = mu/(1 + mu);
oddCycleBound = oddCycles . (p^Range[3, 9, 2]);
pairBound = (oddCycleBound + (mu + 1/3) # . (p^Range[1, 9, 2])) & /@ Flatten[oddPaths, 1];
reports = ({#, 1 - (1 - #)^5, (1 - #)^5/2} &) /@ pairBound;
check[And @@ (#[[2]] < 1/3 & /@ reports)];
Print["Odd cycle union bound: ", N[oddCycleBound, 12]];
Print["Pair bounds {one-shot TV, five-shot TV, five-shot error lower bound}: ", N[reports, 12]];

(* Coupler on the adjacent pair {1,6}, with c = cos(theta), s = sin(theta). *)
a = 1; b = 6;
coupler = IdentityMatrix[10];
coupler[[{a, b}, {a, b}]] = {{Cos[theta], Exp[I phi] Sin[theta]}, {-Exp[-I phi] Sin[theta], Cos[theta]}};
transformed = FullSimplify[coupler . adjacency . ConjugateTranspose[coupler], Element[{theta, phi}, Reals]];
check[FullSimplify[transformed[[a, a]] == Sin[2 theta] Cos[phi], Element[{theta, phi}, Reals]]];
check[FullSimplify[transformed[[b, b]] == -Sin[2 theta] Cos[phi], Element[{theta, phi}, Reals]]];
Print["Mean difference on port a: ", mu Sin[2 theta] Cos[phi]/3];

(* If a one-pair gauge reverses the mixing angle, compare the reversed
   coupler with the conjugate of the original coupler. Conjugation preserves
   count probabilities on the real conditional input state. After output
   rephasing, the one-photon trace-distance bound is the off-diagonal
   magnitude of this relative unitary. *)
onePair = coupler[[{a, b}, {a, b}]];
relative = FullSimplify[(onePair /. theta -> -theta) . Transpose[onePair], Element[{theta, phi}, Reals]];
check[FullSimplify[relative[[1, 2]] == -Sin[2 theta] Cos[phi], Element[{theta, phi}, Reals]]];
Print["Five-shot TV bound for a single quadrature coupler: ", N[1 - (1 - oddCycleBound)^5, 12]];

(* Odd principal minors are the only possible signed contribution to the
   principal-minor expansion of the local photon-count generating function. *)
coupler = IdentityMatrix[10];
coupler[[{a, b}, {a, b}]] = {{c, I s}, {I s, c}};
transformed = ComplexExpand[coupler . adjacency . ConjugateTranspose[coupler]];
smallMinors = Join[Subsets[Range[10], {1}], Subsets[Range[10], {3}]];
check[And @@ (Expand[Det[transformed[[#, #]]]] == 0 & /@ smallMinors)];
triangles = (Expand[transformed[[#[[1]], #[[2]]]] transformed[[#[[2]], #[[3]]]]
    transformed[[#[[3]], #[[1]]]]] &) /@ Subsets[Range[10], {3}];
triangles = DeleteCases[triangles, 0];
check[Length[triangles] == 4 && And @@ ((ComplexExpand[Re[#]] == 0) & /@ triangles)];
Print["Nonzero symbolic triangle products for phi = Pi/2: ", triangles];
Print["Odd principal minors of orders 1 and 3 vanish identically."];

untouchedCycle = First[FindCycle[VertexDelete[graph, {a, b}], {5}]];
retained = Sort[DeleteDuplicates[Flatten[List @@@ untouchedCycle]]];
check[Length[retained] == 5];
permanent[m_] := Total[(Times @@ Extract[m, Transpose[{Range[Length[m]], #}]]) & /@ Permutations[Range[Length[m]]]];
check[Factor[permanent[mu (IdentityMatrix[5] + adjacency[[retained, retained]]/3)/2]
  - permanent[mu (IdentityMatrix[5] - adjacency[[retained, retained]]/3)/2]] == 4 (mu/6)^5];
Print["Untouched five-cycle witness: ", untouchedCycle];
Print["Five-distinct-port count moment difference: ", 4 (mu/6)^5];

(* All five spokes are mixed through the same real rotation. Counts X,Y
   aggregate the first and second group, respectively, over five shots.
   An internal Fourier change of basis within each group preserves X,Y.
   The Fourier block of A has off-diagonal entries 1. Its two diagonal
   entries are 2 cos(2 pi k/5) and 2 cos(4 pi k/5). *)
ClearAll[rotation, fourierBlock, covarianceBlock, spectra, specs, splitSpec, q,
  qCoefficients, safePower, coefficient, jointCoefficients, eventProbability,
  eventDifference, cutoff, tailBound, r, z, w, sigma, vertices, degree, brightness];

rotation = {{Cos[theta], Sin[theta]}, {-Sin[theta], Cos[theta]}};
fourierBlock[k_] := {{2 Cos[2 Pi k/5], 1}, {1, 2 Cos[4 Pi k/5]}};
covarianceBlock[k_, sign_] := (IdentityMatrix[2] + sign rotation . fourierBlock[k] . Transpose[rotation]/3)/2;
spectra = Table[Sort[Eigenvalues[(IdentityMatrix[10] + sign adjacency/3)/2]], {sign, {1, -1}}];
check[spectra == {Join[ConstantArray[1/6, 4], ConstantArray[2/3, 5], {1}],
  Join[{0}, ConstantArray[1/3, 5], ConstantArray[5/6, 4]]}];

(* Each spec is {diagonal x, diagonal y, determinant}. The four nonzero
   Fourier indices give two opposite diagonal shifts, of multiplicity two.
   Here r=sin(2 theta) and the magnitude of the shift is sqrt(5) cos(2 theta)/12. *)
specs[sign_, rotationStrength_] := {
  {1/2 + sign (1/3 + rotationStrength/6), 1/2 + sign (1/3 - rotationStrength/6), If[sign == 1, 2/3, 0]},
  {1/2 + sign (-1/12 + rotationStrength/6), 1/2 + sign (-1/12 - rotationStrength/6), If[sign == 1, 1/9, 5/18]}};
splitSpec[sign_, strength_, shift_] := specs[sign, strength][[2]] + sign {shift, -shift, 0};
check[And @@ Flatten[Table[With[{block = covarianceBlock[k, sign],
  spec = If[k == 0, specs[sign, Sin[2 theta]][[1]],
    splitSpec[sign, Sin[2 theta], If[MemberQ[{1, 4}, k], 1, -1] Sqrt[5] Cos[2 theta]/12]]},
  FullSimplify[{block[[1, 1]], block[[2, 2]], Det[block]} == spec, Element[theta, Reals]]],
  {sign, {1, -1}}, {k, 0, 4}]]];

q[groupX_, groupY_, determinant_] := 1 + mu (groupX (1 - z) + groupY (1 - w)) + mu^2 determinant (1 - z) (1 - w);
check[And @@ Flatten[Table[
  FullSimplify[D[1/(q @@ spec), r] == sign mu (z - w)/(6 (q @@ spec)^2)],
  {sign, {1, -1}}, {spec, specs[sign, r]}]]];
alphaSquared = 5 mu^2/144;
check[And @@ Table[Expand[(q @@ splitSpec[sign, r, Sqrt[5 (1-r^2)]/12])
    (q @@ splitSpec[sign, r, -Sqrt[5 (1-r^2)]/12])
    - (q @@ specs[sign, r][[2]])^2 + alphaSquared (1-r^2) (z-w)^2] == 0,
  {sign, {1, -1}}]];
(* The joint PGF G = q0^-5 (qL qR)^-10 has derivative
   sign mu (z-w) H/6 - 20 alphaSquared r (z-w)^2 R, with
   H=G(5/q0+10/qL+10/qR), R=G/(qL qR). Coefficients are nonnegative.
   On X>Y, summing (z-w)H leaves i=j and i=j+1 including H[0,0].
   Summing (z-w)^2 R assigns signs in {-1,0,1}, so the absolute
   contribution is <=1. Both facts hold with the total-count cutoff set
   below. The following rational bound ensures the first term dominates. *)
check[mu/6*25/((1 + mu/2)^50 (1 + mu)^2) > 20 alphaSquared];
Print["Group-count PGF: q0^-5 (qL qR)^-10, with block specs {x, y, det}."];
Print["Plus k=0 and average nonzero block specs: ", specs[1, r]];
Print["Minus k=0 and average nonzero block specs: ", specs[-1, r]];
Print["Shifts in the nonzero blocks: +/- sqrt(5)*sqrt(1-r^2)/12 on one diagonal and the opposite on the other."];

qCoefficients[groupX_, groupY_, determinant_] := {
  1 + mu (groupX + groupY) + mu^2 determinant,
  mu groupX + mu^2 determinant, mu groupY + mu^2 determinant, mu^2 determinant};
safePower[_, 0] := 1;
safePower[value_, exponent_] := value^exponent;
(* Coefficient [z^n w^m] of (aa-bb z-cc w+dd zw)^(-exponent). *)
coefficient[n_, m_, exponent_, {aa_, bb_, cc_, dd_}] :=
  Binomial[exponent + n - 1, n] Sum[Binomial[n, j] safePower[bb, n-j] safePower[-dd, j]
    Binomial[exponent+n+m-j-1, m-j] safePower[cc, m-j]/aa^(exponent+n+m-j), {j, 0, Min[n,m]}];
jointCoefficients[low_, high_, exponent_, limit_] := Module[{first, second},
  first = Table[coefficient[n, m, 5, low], {n, 0, limit}, {m, 0, limit}];
  second = Table[coefficient[n, m, exponent, high], {n, 0, limit}, {m, 0, limit}];
  Table[Sum[first[[i+1, j+1]] second[[n-i+1, m-j+1]], {i, 0, n}, {j, 0, m}],
    {n, 0, limit}, {m, 0, limit}]];
cutoff = 12;
(* Expand (qbar^2-alphaSquared(1-r^2)(z-w)^2)^(-10) at z=w=0.
   The term indexed by j has a factor (z-w)^(2j), so j<=cutoff/2
   suffices and the entire calculation uses rational numbers. *)
eventProbability[sign_, strength_] := Module[{low, high, eta, limit, arr},
  {low, high} = qCoefficients @@@ specs[sign, strength];
  eta = alphaSquared (1 - strength^2);
  Total[Table[
    limit = cutoff - 2 j;
    arr = jointCoefficients[low, high, 20 + 2 j, limit];
    Binomial[9+j, j] safePower[eta, j] Sum[(-1)^(2j-i) Binomial[2j, i]
      Sum[arr[[n+1, m+1]], {n, 0, limit}, {m, 0, Min[n+2i-2j-1, limit-n]}],
      {i, 0, 2j}], {j, 0, Floor[cutoff/2]}]]];
eventDifference[strength_] := eventDifference[strength] = eventProbability[1, strength] - eventProbability[-1, strength];
(* The total count is invariant under passive couplers. Convolve the
   negative-binomial coefficient vectors of its thermal eigenmodes and
   subtract the mass through cutoff from one. This gives exact tails. *)
totalCountCoefficients[{eigenvalue_, multiplicity_}] := Table[
  Binomial[5 multiplicity+n-1, n] safePower[mu eigenvalue, n]/(1+mu eigenvalue)^(5 multiplicity+n),
  {n, 0, cutoff}];
convolveThroughCutoff[left_, right_] := Table[
  Sum[left[[i+1]] right[[n-i+1]], {i, 0, n}], {n, 0, cutoff}];
tailBound = (1 - Total[Fold[convolveThroughCutoff, UnitVector[cutoff+1, 1],
  totalCountCoefficients /@ Tally[#]]] &) /@ spectra;
check[eventDifference[881/1000] + tailBound[[1]] < 1/3];
check[eventDifference[2203/2500] - tailBound[[2]] > 1/3];
check[eventDifference[9/10] > 1/3 && eventDifference[1] > 1/3];
Print["Exact P(X+Y>12) {plus, minus}: ", N[tailBound, 12]];
Print["{r, exact-event probability gap, equal-prior error}: ",
  N[Table[{strength, eventDifference[strength], (1-eventDifference[strength])/2},
    {strength, {881/1000, 2203/2500, 9/10, 1}}], 12]];
Print["The X>Y decision reaches error <= 1/3 at a unique r in (0.8810, 0.8812)."];
Print["Crossover interval in degrees on 0<=theta<=45: ", N[(90/Pi) ArcSin[{881/1000, 2203/2500}], 8]];
Print["Crossover interval in coupled power: ", N[(1-Sqrt[1-{881/1000, 2203/2500}^2])/2, 8]];

(* Any d-regular graph with a perfect matching. For the group difference,
   use J=diag(+1 on one group, -1 on the other), and C the rotated shot
   covariance. The variance is Tr C + Tr(J C J C); Cauchy-Schwarz yields
   Tr(J C J C)<=Tr(C^2)<=brightness Tr C. Five iid shot sums multiply mean
   and variance by five. The final identity is the one-shot Chebyshev ratio. *)
check[FullSimplify[(vertices brightness (1 + brightness)/2)/(vertices brightness r/(2 degree))^2 ==
  2 degree^2 (1 + brightness)/(vertices brightness r^2),
  Element[{vertices, degree}, Integers] && vertices >= 2 && degree >= 1 && brightness > 0 && 0 < r <= 1]];
