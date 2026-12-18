(* hbar=1, real R>0, epsilon>0, 0<eta<=1; complex z=x+i y.
   R in the first check denotes location of a critical preimage, not a cutoff.
   eta is beam-splitter power transmission; local defect denominators positive. *)
Print[$Version]; all=True;
test[id_,expr_]:=(Print[id," = ",expr];If[!TrueQ[expr],all=False]);
test["S3 critical root at b0 with arbitrary location",
 FullSimplify[((z^2/(2r^2)+z/r)+1/2)==(z+r)^2/(2r^2),r>0]];
(* flux of Re(w^2)_+ through |w|=a is 2 a^2 times the angular positive-part integral *)
test["S3 crossing carries no atom",Integrate[Max[0,Cos[2 t]],{t,0,2 Pi}]==2&&Limit[4 a^2,a->0]==0];
test["S3 tangent-log error near small amplitude",4 Pi+32<45&&52*45/(2 Pi)<373];
test["S1 squeezed or displaced Gaussians positive",FullSimplify[Exp[-Exp[2r]x^2-Exp[-2r]y^2]>0,Element[{x,y,r},Reals]]];
test["S1 cannot use local coefficient globally",FullSimplify[(4 Exp[-1/2]-2)/(Pi/2-1)>2/Pi]];
test["mixed leakage example: excited component may stay fixed",
 Integrate[Exp[-u] (1+(2u-1)e),{u,0,Infinity}]==1+e && Pi/2-1>0 // FullSimplify];
test["S2 exponents differ above the necessary radius",FullSimplify[
 -lam k < -lam,lam>0&&k>1]];
test["S2 ratio-free at zero interference",Max[0,-1-2 Re[0]]==0];
test["S3 output linear nuisance is strictly suppressed at fixed eta",FullSimplify[
 (1-x^2)/2-eta(1-x)^2/(1-eta)/.x->2eta/(1+eta),0<eta<1]==(1-eta)/(2(1+eta))//Simplify];
test["S3 parity threshold on all one-photon perturbations",
 FullSimplify[(Abs[1+e Sqrt[eta]z]^2+(1-2eta)e^2/.z->-1/(e Sqrt[eta]))<0,e>0&&1/2<eta<=1]];
test["S4 finite gap is essential to the upper proof",Limit[(u-Sqrt[u])/u,u->Infinity]==1];
test["S4 collapse of construction at slope one",Limit[2^(2/c)/Beta[1/2,1-1/c],c->1,Direction->"FromAbove"]==0];
test["S4 Gamma mean and variance",Mean[GammaDistribution[k+1,1]]==k+1&&Variance[GammaDistribution[k+1,1]]==k+1];
Print["ALL_TRUE = ",all];Exit[If[all,0,1]];
