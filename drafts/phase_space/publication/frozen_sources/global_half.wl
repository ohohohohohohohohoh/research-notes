(* One mode, hbar=1. alpha=(x+ip)/Sqrt[2], dmu=d^2 alpha/Pi.
   Coherent amplitudes u,v,z are complex, their Cartesian coordinates real.
   k is a positive integer, a,b are positive inverse squared widths.
   In the packet bound all coefficients may be complex; D is the minimum
   separation in the alpha plane, and chi is dimensionless. *)
ClearAll["Global`*"];
check[name_, test_] := If[TrueQ[test],Print[name, " ... OK"],
  Print[name," ... FAILED: ",ToString[test,InputForm]];Exit[1]];
Print[$Version];
check["midpoint Jacobian", Det[D[{(ux+vx)/2,(uy+vy)/2,ux,uy},
   {{ux,uy,vx,vy}}]]==1/4];
check["reflection phase", ComplexExpand[Im[(ux+vx+I(uy+vy)) (ux-I uy)]]
   == ux vy-uy vx // Simplify];
coef = FullSimplify[4/Pi Integrate[Cos[x] Cos[2k x],{x,0,Pi/2},
  Assumptions->Element[k,Integers] && k>=1], Element[k,Integers] && k>=1];
check["absolute-cosine harmonics",FullSimplify[
  coef==4 (-1)^(k-1)/(Pi (4k^2-1)), Element[k,Integers] && k>=1]];
check["constant harmonic", Integrate[Cos[x],{x,0,Pi/2}] 2/Pi==2/Pi];
check["Plancherel dilation Jacobian", Det[D[{k ux,k uy},{{ux,uy}}]]==k^2];
c=Sum[1/(k(4k^2-1)),{k,1,Infinity}];
check["Fourier majorant sum",FullSimplify[c==2 Log[2]-1]];
check["universal factor strictly below old bound", (2+4 Log[2])/Pi<2];
Print["coefficient, additive term, uniform factor = ",
 ToString[N[{4/Pi,2c/Pi,(2+4Log[2])/Pi},12],InputForm]];

(* Direct kernel on unnormalised coherent vectors. s,t are independent
   generating variables. Coefficient extraction gives every Fock dyad. *)
check["derivative representation generating kernel", FullSimplify[
 Sum[(-s t)^j/Factorial[j],{j,0,Infinity}] Exp[s w+t v]==Exp[s w+t v-s t]]];
check["vacuum Bargmann normalization",Integrate[r Exp[-r^2/2],{r,0,Infinity}]==1];
check["Minkowski weak bilinear bound factor",2(1/4)==1/2];

(* Distinct Gaussian vectors: sharp-constant polarization fails. *)
cw = (a b)^(1/4) Sqrt[2/(a+b)]/Pi *
    Exp[-(2a b x^2+2p^2)/(a+b)];
cross=FullSimplify[Integrate[cw,{p,-Infinity,Infinity},{x,-Infinity,Infinity},
   Assumptions->a>0 && b>0],a>0 && b>0];
check["cross Wigner norm",FullSimplify[cross==Sqrt[(a+b)/(2Sqrt[a b])],a>0 && b>0]];
husAmp = (2Sqrt[a]/(1+a))^(1/2) Exp[-(a x^2+p^2)/(2(a+1))];
gaussB=FullSimplify[(Integrate[husAmp,{p,-Infinity,Infinity},{x,-Infinity,Infinity},
  Assumptions->a>0]/(4 Pi))^2,a>0];
check["Gaussian B",FullSimplify[gaussB==(a+1)/(2 Sqrt[a]),a>0]];
check["obstruction for opposite squeezes",FullSimplify[
   ((cross/.b->1/a)/gaussB)^2-1 == ((a-1)/(a+1))^2,a>0]];

(* Multicomponent coherent packets: no need for different pair midpoints. *)
check["overlap of coherent amplitude envelopes", FullSimplify[
 Integrate[Exp[-(x^2+(x-d)^2)/4],{x,-Infinity,Infinity},Assumptions->d>0]/
 Sqrt[2Pi]==Exp[-d^2/8],d>0]];
check["fringe damping",FullSimplify[Integrate[Sqrt[2/Pi] Exp[-2x^2] Cos[4k d x],
  {x,-Infinity,Infinity},Assumptions->k>0 && d>0]==Exp[-2 k^2 d^2],k>0 && d>0]];
check["packing bound at D>=8",
 Sum[(2m+3)^2 (1/2900)^m,{m,1,Infinity}]<9/1000 && Exp[8]>2900];
check["fringe absolute mean at D>=8",2/Pi (1+Exp[-128])<64/100];
check["packet comparison at chi<=0.9",(1-9/1000)^2>9/10+(1/10)64/100];

(* For an N-level cutoff the comparison with the full coherent-state
   distance uses the first omitted Poisson weight, including the
   directions tangent to the displacement orbit. *)
check["Poisson tail is increasing in its mean",
 FullSimplify[D[1-Gamma[n+1,u]/Gamma[n+1],u]==Exp[-u]u^n/Gamma[n+1],u>0 && n>=1]];
check["Gaussian tail beats every fixed power",
   Limit[y^h Exp[-y],y->Infinity,Assumptions->h>0]==0];
