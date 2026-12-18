(* Gagatsos, arXiv:2611.30969, conventions of Eq. (7).
   One mode, hbar=1, (x,p) real, Fock indices nonnegative integers.
   For the qubit, R>=0 and lambda=R^2/2. All coordinates dimensionless.
   Integrals use the full real phase plane; cats take d->infinity at fixed
   0<t<1 before taking t->0. All displayed checks below are exact. *)
ClearAll["Global`*"];
check[name_, result_] := If[TrueQ[result], Print[name, " ... OK"],
  Print[name, " ... FAILED: ", ToString[result, InputForm]]; Exit[1]];
Print[$Version];

(* Fock states. Multiplication by u in the orthonormal Laguerre basis. *)
step[shift_] := {- (n+shift), 2 (n+shift)+1, -(n+shift+1)};
paths = Select[Tuples[{-1,0,1},4], Total[#]==0&];
pathWeight[path_] := Times @@ MapThread[
  step[#1][[#2+2]]&, {Most[FoldList[Plus,0,path]],path}];
moment = Expand[Total[pathWeight /@ paths]];
mu[n_] := 70 n^4+140 n^3+170 n^2+100 n+24;
check["Laguerre fourth moment", Expand[moment-mu[n]]===0];
Print["Fourth moment: ", ToString[moment, InputForm]];
b[n_] := 2^n Gamma[1+n/2]^2/Gamma[n+1];
check["radial Husimi norm",
 FullSimplify[Integrate[v^(n/2) Exp[-v/2], {v,0,Infinity},
  Assumptions->n>=0]^2/(4 Gamma[n+1] b[n]), n>=0]===1];
check["Cauchy weight integral",
 Integrate[1/(1+u^4),{u,0,Infinity}]===Pi/(2 Sqrt[2])];
check["scale minimum", (D[s (1+m/s^4),s] /. s->(3m)^(1/4))//Together//PossibleZeroQ];
upper[n_] := Sqrt[(4/3) Pi/(2 Sqrt[2]) (3 mu[n])^(1/4)]/2;
check["Husimi two-step recurrence",
 FullSimplify[b[n+2]/b[n] == (n+2)/(n+1), n>=0]];
check["Fock induction sign", Resolve[ForAll[n,n>=0,
  mu[n] (n+2)^8 > mu[n+2] (n+1)^8], Reals]];
check["Fock bases 1 and 2", FullSimplify[upper[1]<b[1] && upper[2]<b[2]]];

(* Rice mean. Radial polar integration gives the hypergeometric form.
   The Bessel expression in the proof is equivalent by Kummer's formula. *)
riceA[l_] := (1+l) BesselI[0,l/2]+l BesselI[1,l/2];
check["Rice mean equivalence", FullSimplify[
 FunctionExpand[Hypergeometric1F1[-1/2,1,-l]] == Exp[-l/2] riceA[l], l>0]];
c[k_] := Binomial[2 k,k]/4^k;
he[k_] := 8 k^2+4 k+1;
ho[k_] := 2 (2 k+1)^2;
(* Normalized Vandermonde convolution of the series of riceA^2.
   For j~Hypergeometric(2k,k,k), E[j]=k/2 and
   E[j(k-j)] = k^2 (k-1)/(2 (2k-1)).
   The extra even term comes from the product of two odd coefficients. *)
check["Vandermonde moment", FullSimplify[
 Mean[HypergeometricDistribution[k,k,2 k]] == k/2 &&
 Variance[HypergeometricDistribution[k,k,2 k]] == k^2/(4 (2 k-1)),
 Element[k,Integers] && k>=1]];
check["squared Rice series, both parities", {
 Together[1+4k+16 k^2 (k-1)/(2(2k-1)) + 16 k^2*k/(2(2k-1)) - he[k]],
 Expand[2(2k+1)(1+4 k/2)-ho[k]]}==={0,0}];
target[n_] := 2 n+1+1/(4(n+1));
ratioEven[k_] := target[2 k]/he[k];
ratioOdd[k_] := target[2 k+1]/ho[k];
delta[fn_] := Factor[((2k+2)/(2k+1))^2 fn[k+1]-fn[k]];
check["lower bounds on all Rice coefficients", Resolve[ForAll[k,k>=0,
 Evaluate[delta[ratioEven]>0 && delta[ratioOdd]>0]], Reals]];
Print["Wallis recurrence differences: ", ToString[delta /@ {ratioEven,ratioOdd},InputForm]];
check["Wallis limits", (FullSimplify[Limit[# [k]/c[k]^2,k->Infinity]]& /@
  {ratioEven,ratioOdd}) === {Pi/2,Pi/2}];
check["negative disk coefficient integral", FullSimplify[
 Integrate[(1-u)u^j,{u,0,1},Assumptions->j>=0] == 1/((j+1)(j+2)),j>=0]];
check["disk series bound for j>=1", Resolve[ForAll[j,j>=1,2(j+2)>4], Reals]];
check["separate constant coefficient", Pi/2-1>1/2];

(* Dilute cats: the interference term is normalized by the overlap
   exp[-d^2/4]. Oscillatory absolute value averages to 2/Pi. *)
check["cat signed interference integral", FullSimplify[
 Integrate[Exp[-p^2] Cos[d p]/Sqrt[Pi],{p,-Infinity,Infinity},
 Assumptions->d>0] == Exp[-d^2/4], d>0]];
check["mean absolute fringe", Integrate[Abs[Cos[p]],{p,0,2Pi}]/(2Pi)===2/Pi];
check["cat negativity linear term", Limit[Log[1+4t/(Pi (1+t^2))]/t,t->0]==4/Pi];
check["Shannon cat excess is sublinear",
 Limit[(Log[1+t^2]-t^2 Log[t^2]/(1+t^2))/t,t->0,Direction->"FromAbove"]==0];

(* Explicit finite counterexample at order 3/4. The x integral below
   divides a two-packet cross integral by the vacuum integral; its p
   Gaussian cancels. The inequality for the Wigner side deducts twice
   the absolute tails outside the three nearest-centre cells. *)
check["heterodyne cross-packet overlap",
 FullSimplify[Integrate[Exp[-x^2/8-(x-d)^2/4],{x,-Infinity,Infinity},
 Assumptions->d>0]/Sqrt[8Pi/3] == Exp[-d^2/12],d>0]];
check["cosine-square lower bound integral", FullSimplify[
 Integrate[Exp[-v^2] Cos[d v]^2/Sqrt[Pi],{v,-Infinity,Infinity},
 Assumptions->d>0] == (1+Exp[-d^2])/2, d>0]];
catT=1/100;
catZ=1+catT^2+2catT Exp[-36];
(* Elementary bounds: Mills' bound at 3, and truncating exp(x)
   at positive terms. They give rational certificates for the decimals. *)
check["Gaussian tail certificate",
  3 (17/10) Sum[9^j/j!,{j,0,17}]>40000 && 17/10<Sqrt[Pi]];
check["exponential certificate", Sum[12^j/j!,{j,0,15}]>100000];
lower=(1+catT^2+catT-(1+catT^2+4catT)/40000)/(1+catT^2+2catT/100000);
check["log W lower exceeds 0.0098", 1-1/lower > 98/10000];
check["Renyi excess upper below 0.0041", 4(catT^(3/2)+(catT+Sqrt[catT])/100000)<41/10000];
check["mean photon number below 0.0072", FullSimplify[72catT^2/catZ<72/10000]];
