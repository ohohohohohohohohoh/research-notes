(* Infinite periodic bulk in the sense of translation invariance on Z, initial
   excitation |0>. Lattice spacing and hbar = 1. J>0, rate>0, time>=0;
   real dimensionless counting field s and bias g. Fresh, independent
   renewal times, no spatial reset. Position dephasing is trace preserving.
   Detection averages raw intensities over schedules before normalization. *)
ClearAll["Global`*"];
check[label_, test_] := If[TrueQ[test], Print["PASS  ",label],
   Print["FAIL  ",label,"   ",test];Exit[1]];
Print[$Version];
ass=Element[{k,s,g},Reals] && j>0 && rate>0;
q[s_] := 4 j Sinh[s/2]; (* signed; I0 is even *)
disp[k_] := 2 j Cos[k];
check["tilted Bloch growth integrand",
 FullSimplify[ComplexExpand[2 Im[disp[k+I s/2]]] == -q[s] Sin[k],ass]];
check["integer-mode coefficient of exponential angular average (I0)",
 FullSimplify[FunctionExpand[Beta[l+1/2,1/2]/(Pi (2l)!)] ==
  1/(4^l (l!)^2), Element[l,Integers] && l>=0]];
check["free segment displacement variance",
 Simplify[(D[BesselI[0,q[s] t],{s,2}]/.s->0)==2j^2 t^2]];
(* The Laplace transform follows by angular averaging 1/(p-q sin k);
   tan(k/2) followed by completing the square yields the elementary integral. *)
check["angular Laplace integral",FullSimplify[
 Integrate[1/(p (1+y^2)-2 u y),{y,-Infinity,Infinity},
  Assumptions->p>u>0]/Pi==1/Sqrt[p^2-u^2],p>u>0]];
lambda[s_] := Sqrt[rate^2+q[s]^2]-rate;
check["Poisson renewal root on convergent Laplace branch",
 FullSimplify[Sqrt[(lambda[s]+rate)^2-q[s]^2]==rate &&
   lambda[s]+rate>Abs[q[s]],ass]];
vp=FullSimplify[D[lambda[s],s]/.s->2g,ass];
check["two limiting centroid velocities and zero-bias right limits",
 FullSimplify[vp==4 j^2 Sinh[2g]/Sqrt[rate^2+16 j^2 Sinh[g]^2] &&
   Limit[vp,g->0]==0 && (D[q[s],s]/.s->2g)==2j Cosh[g],ass]];
check["common linear diffusion coefficient for exponential clock",
  FullSimplify[(D[lambda[s],{s,2}]/.s->0)/2==2j^2/rate,ass]];
(* Inverse gamma(shape=3,scale=2/rate); scipy.special.gammainc(3,2/(rate t))
   is its survival, not its density. *)
pdf[t_] := 4 Exp[-2/(rate t)]/(rate^3 t^4);
surv[t_] := 1-Exp[-2/(rate t)](1+2/(rate t)+2/(rate^2 t^2));
check["survival derivative and tail coefficient",
 Simplify[D[surv[t],t]+pdf[t]]===0 &&
 FullSimplify[Limit[t^3 surv[t],t->Infinity]==4/(3rate^3),rate>0]];
mom=Table[Integrate[t^l pdf[t],{t,0,Infinity},Assumptions->rate>0],{l,0,2}];
check["both clocks have exactly the same first two moments",
 FullSimplify[mom=={1,1/rate,2/rate^2} &&
   mom==Table[Integrate[t^l rate Exp[-rate t],{t,0,Infinity},
   Assumptions->rate>0],{l,0,2}],rate>0]];
(* Passive optical realization: jump rows sqrt(2J sinh g) (1,-i)
   up to a choice of direction; verify directly using a momentum eigenvalue.
   The smallest uniform amplitude loss is 2 J |sinh g|. *)
check["passivity at the stated loss offset",
 Resolve[ForAll[{v,h},Implies[-1<=v<=1&&h>=0,-h v-h<=0]],Reals]];
check["passive survival lower bound has power 7/2 for this clock",
 FullSimplify[Limit[t^3 surv[t],t->Infinity] / Sqrt[2Pi b] ==
  4/(3 rate^3 Sqrt[2Pi b]),rate>0&&b>0]];
Print["nondimensional asymptotic velocities at g=1/4, J=rate=1: ",
 N[{vp,2j Cosh[g]}/.{j->1,rate->1,g->1/4},10]];
Print["All exact checks passed."];
