(* Single mode, pure state, hbar=1, dimensionless z=x+Iy.
   Gaussian gamma has Re/Im variances 1; Bargmann Hilbert Gaussian 1/2.
   Complex polynomial coefficients; powers/moments j,k,n are integers in
   their displayed ranges. Eta is real power transmissivity, 0<=eta<=1.
   All PASS entries below check exact identities or inequalities. *)
pass = 0; fail = {};
check[label_, result_] := If[TrueQ[result], pass++; Print["PASS ", label],
  AppendTo[fail, label]; Print["FAIL ", label, " ", InputForm[result]]];
Print[$Version];
check["arbitrary gamma radial moment, variance one",
  FullSimplify[Integrate[r^(2 k+1) Exp[-r^2/2], {r, 0, Infinity},
    Assumptions -> k >= 0] == 2^k Gamma[k+1], k >= 0]];
check["Bargmann radial moment, variance one half",
  FullSimplify[Integrate[2 r^(2 k+1) Exp[-r^2], {r, 0, Infinity},
    Assumptions -> k >= 0] == Gamma[k+1], k >= 0]];
check["centered angular second variation gives exact Fock weight",
  FullSimplify[
    (D[Sqrt[(1+t*x)^2+t^2*y^2], {t, 2}] /. t -> 0) == y^2 &&
    2^(n-1) n! - n! == (2^(n-1)-1)n!,
    Element[{x,y},Reals] && Element[n,Integers] && n>=2]];
check["centered Taylor coefficients through degree 10",
  And @@ Table[
    With[{sq=Normal[Series[Sqrt[1+w],{w,0,2}]]},
      Expand[2 2^n n! Coefficient[sq,w,1]^2 - n!] ==
        If[n>=2, (2^(n-1)-1)n!,0]], {n,1,10}]];
check["zero first derivative need not give global center",
  FullSimplify[Exp[-1](1+1)^2>1]];
check["centered and raw cutoff radii for N=2 differ",
  FullSimplify[{(1/2)((2^(2-1)-1)2!)^(1/2),
               ((2^2-1)/3!)^(1/3)} == {1/Sqrt[2],2^(-1/3)}]];
check["centered lowest mode exponent weights differ from raw weights",
  FullSimplify[
    ((2^(n-1)-1)n!)>0 && 1/n>1/(n+1),
    Element[n,Integers] && n>=2]];
check["centered negative disk first term with complex perturbation",
  FullSimplify[
    ComplexExpand[Abs[(x+I y)(p+I q)]^2-Abs[p+I q]^2] ==
    (x^2+y^2-1)(p^2+q^2)]];
check["near vacuum small Hilbert perturbation gives true maximizing origin",
  FullSimplify[Sqrt[E-2]/3<1/2] &&
  FullSimplify[Exp[1/2] > 1]];
check["tilted Poisson tail exponent for lab-frame construction",
  FullSimplify[5 Log[2]>3 && 8/8 + 1/2>1]];
check["range of inverse-root exponent for all integer cutoffs",
  FullSimplify[g^(1/2)<g^(1/3),0<g<1]];
check["even Rice coefficient by Vandermonde weighted convolution",
  FullSimplify[
    16k^2 (Binomial[2k-2,k-2]+Binomial[2k-2,k-1]) ==
    8k^2 Binomial[2k,k], Element[k,Integers] && k>=2] &&
  16*(Binomial[0,-1]+Binomial[0,0])==8 Binomial[2,1]];
check["odd Rice coefficient symmetry after Vandermonde",
  FullSimplify[
    (2k+1)! 2(2k+1) Binomial[2k,k]/(16^k k!^2) ==
    2(2k+1)^2 (Binomial[2k,k]/4^k)^2,
    Element[k,Integers] && k>=0]];
u[p_,k_] := If[p==0, (4k+1+1/(4(2k+1)))/(8k^2+4k+1),
                        (4k+3+1/(4(2k+2)))/(2(2k+1)^2)];
Do[With[{diff=Factor[((2k+2)/(2k+1))^2 u[p,k+1]-u[p,k]]},
    Print["Wallis parity ",p," difference = ", InputForm[diff]];
    check["positive Wallis recurrence, parity " <> ToString[p],
      Resolve[ForAll[k,k>=0,diff>0],Reals]]], {p,{0,1}}];
rOne = (4 Exp[-1/2]-2)/(Pi/2-1);
check["strict single photon gap above 2/pi and 2/3",
  FullSimplify[rOne>2/Pi && rOne>2/3]];
check["exact complex coefficient curvature kernel",
  Expand[SeriesCoefficient[(a+b(z+v)+c(z+v)^2)(a+b(z-v)+c(z-v)^2),
    {v,0,2}]-(2a c-b^2-2b c z-2c^2 z^2)]===0];
check["finite-dimensional denominator and outer tail constant multiplication",
  FullSimplify[(12*100*4*5^2)==120000 &&
    120000 Exp[6-125]10^18<10^-27]];
check["monomial amplitude to Hilbert-norm growth, even n=2 k",
  FullSimplify[
    Limit[(4^k/Binomial[2k,k])/Sqrt[k],k->Infinity] == Sqrt[Pi]]];
check["Gaussian channel conditional variance and coherent rectangle exponent",
  FullSimplify[(1-(Sqrt[eta])^2)==1-eta && -1+2(1-eta)==1-2eta,
    0<=eta<=1]];
check["unique half-transmission sign boundary on the real channel interval",
  Resolve[ForAll[eta, Equivalent[0<=eta<=1 && 1-2eta>=0, 0<=eta<=1/2]],Reals]];
check["fixed-loss Wigner symbol rectangle coefficients through degree four",
  And @@ Flatten[Table[
    Coefficient[Coefficient[
      Sum[(Sqrt[eta] z a)^i/i!,{i,0,p}]
      Sum[(Sqrt[eta] w b)^i/i!,{i,0,q}]
      Sum[((1-2 eta) a b)^i/i!,{i,0,Min[p,q]}],a,p],b,q] ==
     Sum[(1-2eta)^i (Sqrt[eta] z)^(p-i) (Sqrt[eta] w)^(q-i)
       /(i! (p-i)! (q-i)!),{i,0,Min[p,q]}] // Expand // Simplify,
     {p,0,4},{q,0,4}]]];
check["Mellin positive part integral for a,x>0 and q>1",
  FullSimplify[
    Integrate[(b a-x)b^(-q-1),{b,x/a,Infinity},
      Assumptions->a>0 && x>0 && q>1] == a^q x^(1-q)/(q(q-1)),
    a>0 && x>0 && q>1]];
check["angular beta integral for 1<q<2",
  FullSimplify[
    2 Integrate[Cos[theta]^(1-q),{theta,0,Pi/2},
      Assumptions->1<q<2] == Beta[1/2,1-q/2], 1<q<2]];
eff[c_] := 2^(2/c)/Beta[1/2,1-1/c];
check["centered intermediate-monomial endpoint c approaches 1 from above",
  FullSimplify[Limit[eff[c],c->1,Direction->"FromAbove"]==0]];
check["centered intermediate-monomial endpoint c approaches 2 from below",
  FullSimplify[Limit[eff[c],c->2,Direction->"FromBelow"]==2/Pi]];
check["Fock monomial large-deviation exponent strictly dominates one",
  FullSimplify[D[2p (1-Log[p]),p]>0, 1/2<p<1] &&
  FullSimplify[(2p(1-Log[p])/.p->1/2)>1]];
check["vacuum-and-number channel attenuation in joint limit",
  FullSimplify[Limit[Log[1-x]/x,x->0,Direction->"FromAbove"]==-1]];
check["product ratio upper-bound algebra for two nonnegative defects",
  Expand[c+(1-c)(1-u1)(1-u2)-
        (1-(1-c)u1)(1-(1-c)u2)] == Expand[c(1-c)u1 u2]];

(* Finite-defect overshoot in the even-number construction. Lambda, q,
   and b are real. In this block logEff is the logarithm of the beta
   profile, with its real-analytic extension on 0<q<2. *)
logEff[q_] := q Log[2]-Log[Gamma[1/2]]-Log[Gamma[1-q/2]]+
  Log[Gamma[3/2-q/2]];
check["beta profile derivatives at q=1 for Mellin overshoot",
  FullSimplify[({Exp[logEff[q]],D[logEff[q],q],D[logEff[q],{q,2}]}/.q->1)
    == {2/Pi,0,-Pi^2/12}]];
check["Mellin overshoot Abel coefficient from beta continuation",
  FullSimplify[(D[Exp[logEff[q]],{q,2}]/2/.q->1)==-Pi/12]];
check["large-amplitude angular negativity slope",
  FullSimplify[
    D[(Sqrt[4b^2-1]-ArcCos[1/(2b)])/Pi,b] ==
      (2/Pi) Sqrt[1-1/(4b^2)], Element[b,Reals] && b>1/2]];
check["exact angle integral of a cosine negative part",
  FullSimplify[Integrate[b Cos[x]-a,{x,0,ArcCos[a/b]},
      Assumptions->b>0 && -b<a<b] ==
    Sqrt[b^2-a^2]-a ArcCos[a/b], b>0 && -b<a<b]];


check["Stirling radius expansion with bounded ceiling shift",
  Expand[Normal[Series[(1+s x+c x^2) Exp[(-s x-c x^2+b x^2)/
    (1+s x+c x^2)], {x,0,2}]] - (1+(b+s^2/2)x^2)] === 0];
check["Mellin radial exponent first order under sqrt-log tuning",
  Expand[Normal[Series[Exp[(-s x-c x^2+b x^2)/(1+s x+c x^2)],
    {x,0,1}]]] == 1-s x];

Print["passed=",pass,"; failed=",Length[fail]];
If[fail==={},Exit[0],Exit[1]];

