(* Wolfram Language. Run with wolframscript -file verify.wl.
   1. Single reciprocal, reflection-free guided mode pair. Fixed complex
      local weights at positions j*d; amplitudes are stationary on-shell.
      theta=k*d in (0,Pi), all phases and ratios dimensionless. Forward
      amplitude nonzero on the closed test band. Normalization is free.
   2. Ideal optical protocol, n>=3 integer, one identical photon per input,
      lossless unitary, number-resolving detectors. Integration variables
      are dimensionless reals. No fitted or floating inputs in proof checks. *)
ClearAll["Global`*"];
check[label_, test_] := If[TrueQ[test], Print["PASS  ", label],
   Print["FAIL  ", label, "   ", test]; Exit[1]];
Print[$Version];

(* Optics to rational approximation. One Cayley factor proves the product
   formula for any degree, by multiplication. *)
z[x_] := (1 + I x)/(1 - I x);
factor[z0_, p_] := p (1 + z0) - I (z0 - 1);
check["single Cayley factor", Together[factor[z[x], p] - (1+z[x])(x+p)] === 0];
check["reflection inverts the phase", Together[z[-x] z[x]-1] === 0];
check["prefactor has equal magnitudes in both directions",
   FullSimplify[Abs[1+z[x]] == Abs[1+z[-x]], Element[x, Reals]]];

(* Arbitrary three complex weights. Removing the common running phase
   gives B +/- D sin(theta), B=c1+(c0+c2)cos(theta), D=i(c2-c0).
   At a fixed sine the sublevel set for B/D is a convex disk. *)
check["arbitrary three contacts: decomposition",
   Expand[c0 (v-I s)+c1+c2 (v+I s) - (c1+(c0+c2)v+I(c2-c0)s)] === 0];
kappa=(1+r^2)/(1-r^2);
check["complex disk sublevel identity",
   Together[(u-s)^2+w^2-r^2((u+s)^2+w^2) -
   (1-r^2)((u-kappa s)^2+w^2-(kappa^2-1)s^2)] === 0];
(* s_min=v^2, 0<v<1; optimum real B/D=v. Endpoints alone
   forbid any better common real B/D, irrespective of intermediate s. *)
rho=(1-v)/(1+v);
check["two endpoint witnesses preclude a smaller worst-case ratio",
   Resolve[ForAll[{v,u}, Implies[0<v<1,
    !((u-v^2)^2 < rho^2 (u+v^2)^2 && (u-1)^2 < rho^2 (u+1)^2)]], Reals]];
check["candidate works over entire symmetric band, endpoints tight",
   Resolve[ForAll[{v,s}, Implies[0<v<1 && v^2<=s<=1,
    (v-s)^2 <= rho^2(v+s)^2]],Reals] &&
   Together[((v-s)^2-rho^2(v+s)^2)/.s->v^2]===0 &&
   Together[((v-s)^2-rho^2(v+s)^2)/.s->1]===0];
check["degree-one problem: optimal endpoint balance, any complex shift",
   Resolve[ForAll[{h,u,w},Implies[0<h<1,
    !(((h-u)^2+w^2)(1+h)^2<((h+u)^2+w^2)(1-h)^2 &&
      ((1-h u)^2+(h w)^2)(1+h)^2<((1+h u)^2+(h w)^2)(1-h)^2)]],Reals]];
check["degree-one achieved over reciprocal endpoints",
   Resolve[ForAll[{h,x},Implies[0<h<1 && h<=x && h x<=1,
     (x-1)^2(1+h)^2 <= (x+1)^2(1-h)^2]],Reals]];

vBand=Sqrt[Sin[Pi/3]]; g=1/(2 vBand);
power2=((1-1/Sqrt[3])/(1+1/Sqrt[3]))^2;
power3=rho^2 /. v->vBand;
check["20 dB contact-count threshold", FullSimplify[power3 < 1/100 < power2]];
Print["symmetric 60-120 degree band; outer weight magnitude, power ratios, dB: ",
  N[{g,power2,power3,-10 Log[10,power2],-10 Log[10,power3]},10]];
(* Auxiliary high-precision check of the analytic general-degree prescription.
   EllipticK and JacobiDN take the PARAMETER m = k^2 in Wolfram Language. *)
shifts[a_,b_,l_Integer?Positive] := With[{m=1-(a/b)^2},
   Table[b JacobiDN[(2j-1)EllipticK[m]/(2l),m],{j,l}]];
amplitude[a_,p_]:=Times@@((a-#)/(a+#)&/@p);
pp=shifts[N[1/Sqrt[3],45],N[Sqrt[3],45],2];
check["elliptic formula versus exact degree-two answer (numerical check)",
   Abs[amplitude[1/Sqrt[3],pp]^2-power3]<10^-38];

(* Fourier/Haar comparison. *)
fourier[n_Integer?Positive] := Sum[(-1)^j Binomial[n-1,j](j+1)!/n^j,{j,0,n-1}];
haar[n_] := n/(4n-2);
check["gamma integral for every coefficient", FullSimplify[
  Integrate[t^(j+1) Exp[-t],{t,0,Infinity},Assumptions->j>=0] == (j+1)!,
  Assumptions->Element[j,Integers] && j>=0]];
dsdx=(2-x)/(1-x);
ds[f_] := Factor[D[f,x]/dsdx];
f=x/(2-x);
check["inverse-variable derivative and Jacobian",
  Simplify[D[x-Log[1-x],x] == dsdx && x/((1-x) dsdx) == f,0<x<1]];
check["Laplace kernel, two derivatives", {ds[f], ds[ds[f]]} ==
  {2(1-x)/(2-x)^3, 2(1-2x)(1-x)/(2-x)^5} // Simplify];
check["endpoint values and uniform curvature bound",
   ({f,ds[f],ds[ds[f]]}/.x->0)=={0,1/4,1/16} &&
   ({f,ds[f]}/.x->1)=={1,0} &&
   Resolve[ForAll[x,Implies[0<=x<=1,ds[ds[f]]<=1/16]],Reals]];
tail[n_] := 2 n! Exp[-n]/n^(n-1);
check["gamma evaluation of the signed tail magnitude",
   FullSimplify[n^2 Exp[-n] Integrate[(1+y)y^(n-1)Exp[-n y],
     {y,0,Infinity},Assumptions->n>0] == tail[n],n>0]];
check["ratio of consecutive scaled tails",
   FullSimplify[(n+1)tail[n+1]/(n tail[n]) ==
    Exp[-1](n/(n+1))^(n-2),n>0]];
check["base tail and strict Haar comparison",
   FullSimplify[5 tail[5]<1/16] &&
   Resolve[ForAll[n,Implies[n>=1,1/4+1/(8n)<haar[n]]],Reals]];
check["only exception in n>=3 after the analytic large-n bound",
   {fourier[3],haar[3],fourier[4],haar[4]}=={1/3,3/10,1/4,2/7}];
Print["{n, Fourier, Haar, Fourier-Haar}: ",
   Table[{n,fourier[n],haar[n],fourier[n]-haar[n]},{n,3,6}]];
Print["All checks passed."];
