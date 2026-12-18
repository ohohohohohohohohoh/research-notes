(* Run with wolframscript -file verify_skin_bridge.wl
   A single-particle, nearest-neighbour square lattice on an even L=2n torus.
   H0 is Hermitian with constant hopping magnitudes Jx,Jy>0 (energy units)
   and generic real boundary twists to give a simple spectrum. Heights X, the
   real g>0, and q=Exp[-2g] are dimensionless. Physical time is not used.
   Right eigenvectors use Euclidean normalization. All random signs are fair.
   A bridge has n up and n down steps, uniformly permuted; count sites 0..2n-1.
   The x and y bridges are independent. The thermodynamic limit is at fixed g
   except for the separately specified strong-disorder limit. *)
ClearAll["Global`*"];
check[label_, test_] := If[TrueQ[test], Print["OK  ", label],
  Print["FAILED  ", label, "  ", test]; Exit[1]];
ipr[weights_] := Total[weights^2]/Total[weights]^2;

(* Symbolic eigen-equation on a site with four independently named neighbors.
   The clean forward/backward hopping phases, including twists, are in c. *)
neighbors = Array[v, 4]; amplitudes = Array[u, 4]; couplings = Array[c, 4];
check["gauge eigen-equation", FullSimplify[
  (couplings Exp[g (v0 - neighbors)]).(Exp[g neighbors] amplitudes) ==
   Exp[g v0] couplings.amplitudes]];
check["closed-loop hopping-ratio product", FullSimplify[
  Times @@ Exp[2 g (RotateLeft[neighbors] - neighbors)] == 1]];
(* Opposite x-oriented sides of one elementary plaquette. In the checkerboard
   model they involve independent active-site signs; in the bridge model
   both sample precisely the same x increment. *)
check["parallel-neighbor link-sign correlations (flat, bridge)",
  {Mean[Times@@#& /@ Tuples[{-1,1},2]],Mean[{-1,1}^2]} === {0,1}];
check["separable IPR", Factor[ipr[Flatten[Outer[Times, Array[b,3],
   Array[h,4]]]] - ipr[Array[b,3]] ipr[Array[h,4]]] === 0];

(* The sublattice signs give an empirical fraction -> 1/2 among active sites.
   With u=Exp[2g], asymptotic site populations for X={0,1,-1} are {1/2,1/4,1/4}. *)
mom[r_] := (2 + u^(r) + u^(-r))/4;
flatCoeff = Factor[mom[2]/mom[1]^2];
check["flat L^2 IPR", FullSimplify[
  (flatCoeff /. u -> Exp[2 g]) == 2 (1+Cosh[4g])/(1+Cosh[2g])^2,
  Assumptions -> g>0]];
Print["flat coefficient at g=log(2): ", flatCoeff /. u -> 4];

(* At depth d below the maximum of a bridge, cyclic symmetry + reflection give
   E V_d = (2n/C(2n,n)) [C(2n,n+d)-C(2n,n+d+1)].
   The binomial ratio is <=1, so E V_d <=2(2d+1) including the end d=n. *)
usedBinomial = Binomial[2 n,n+d];
check["neighboring binomial coefficients", FullSimplify[FunctionExpand[
  Binomial[2 n,n+d+1]/usedBinomial] == (n-d)/(n+d+1),
  Assumptions -> Element[{n,d},Integers] && 0<=d<n]];
check["uniform occupation bound prefactor", Resolve[ForAll[{n,d},
  Implies[n>=1 && 0<=d<=n, 2 n (2 d+1)/(n+d+1)<=2(2 d+1)]],Reals]];
bound = FullSimplify[Sum[2 (2 d+1) q^d,{d,0,Infinity}],
  Assumptions -> 0<q<1];
check["expected peak-normalized partition sum", FullSimplify[
  bound == 2 (1+q)/(1-q)^2, Assumptions -> 0<q<1]];
(* For the 1D peak-normalized weights {w_i}, one w_i=1 so IPR>=1/W^2,
   W=Sum[w_i]. In 2D W_tot=Wx Wy, and independence gives E W_tot<=bound^2.
   Markov: P(1/IPR > t) <= bound^2/Sqrt[t]. Jensen: E IPR >= bound^(-4). *)
check["positive finite-size lower bound", FullSimplify[
  bound^(-4)==(1-q)^8/(16 (1+q)^4) && bound^(-4)>0,
  Assumptions -> 0<q<1]];
check["strong-disorder uniform tail", FullSimplify[
  bound-2 == 2 q (3-q)/(1-q)^2 && Limit[bound-2,q->0]==0,
  Assumptions -> 0<q<1]];
(* IPR >= K/(K+R)^2 if K sites attain the peak, tail mass R>=0.
   Always IPR <= 1/K. The expected error is thus uniform in n. *)
check["comparison with tied-peak IPR", Resolve[ForAll[{k,r},
  Implies[k>=1 && r>=0, 0 <= 1/k-k/(k+r)^2 <= 2 r]],Reals]];

(* A bridge rerooted at one of its k maxima gives an ordered sequence of k
   primitive Dyck excursions. If t=x/(1-t), Lagrange inversion yields
   [x^n]t^k=(k/n) C(2n-k-1,n-k). Counting the original root gives factor 2n/k. *)
peakLaw[n_,k_] := (2 n)/(2 n-k) Binomial[2 n-k,n]/Binomial[2 n,n];
check["cyclic count from Lagrange inversion", FullSimplify[FunctionExpand[
  (2n/k) (k/n) Binomial[2n-k-1,n-k]/Binomial[2n,n]/peakLaw[n,k]] == 1,
  Assumptions -> Element[{n,k},Integers] && 1<=k<=n]];
check["limiting peak multiplicity", FullSimplify[FunctionExpand[
  peakLaw[n,k+1]/peakLaw[n,k]] == (n-k)/(2n-k-1),
  Assumptions -> Element[{n,k},Integers] && 1<=k<n] &&
  Limit[FunctionExpand[peakLaw[n,1]],n->Infinity]==1/2 &&
  Limit[(n-k)/(2n-k-1),n->Infinity]==1/2];
strongLimit = Sum[2^(-k)/k,{k,1,Infinity}]^2;
check["2D strong-disorder IPR", strongLimit === Log[2]^2];
Print["strong-disorder mean: ", strongLimit, " = ", N[strongLimit,12]];

(* Exact, independent sample-space enumeration (no Monte Carlo).
   The last site is not duplicated at the periodic seam. *)
bridgeSites[n_, up_] := Most[FoldList[Plus,0,
  ReplacePart[ConstantArray[-1,2n],Thread[up -> 1]]]];
Do[
  bridges = bridgeSites[n,#]& /@ Subsets[Range[2n],{n}];
  depths = (Max[#]-#)& /@ bridges;
  occupation = Table[Count[Flatten[depths],d]/Length[bridges],{d,0,n}];
  expectedOccupation = Table[2n (Binomial[2n,n+d]-Binomial[2n,n+d+1])/
    Binomial[2n,n],{d,0,n}];
  check["exact depth counts, L="<>ToString[2n],occupation === expectedOccupation];
  multiplicities = Count[#,0]& /@ depths;
  check["exact peak distribution, L="<>ToString[2n],
    Table[Count[multiplicities,k]/Length[bridges],{k,1,n}] ===
    Table[peakLaw[n,k],{k,1,n}]];
  If[n==6, atQuarter = Mean[ipr[(1/4)^#]& /@ depths]^2;
    Print["L=12, g=log(2), exactly enumerated 2D mean IPR: ",N[atQuarter,12]]],
  {n,1,7}];
