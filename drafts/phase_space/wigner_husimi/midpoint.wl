(* Dimensionless complex plane. Z has independent real N(0,1) coordinates.
   M,D are independent circular complex normals with E|M|^2=E|D|^2=1.
   The polynomial coefficients and shifts are complex; lambda>=0.
   Monomials are integrated by E[t^i Conjugate[t]^j]=delta_ij i! v^i. *)
ClearAll["Global`*"];
check[name_, b_] := If[TrueQ[b], Print[name, " ... OK"], Print[name," ... FAILED"];Exit[1]];
moment[f_,u_,v_,var_] := With[{c=CoefficientList[Expand[f],{u,v}]},
 Sum[c[[j,j]] Factorial[j-1] var^(j-1),{j,1,Min[Dimensions[c]]}]];
n=5;
p[z_] := Sum[c[i] z^i,{i,0,n}]; pc[z_] := Sum[cc[i] z^i,{i,0,n}];
tp=Sum[(-1)^i D[p[z],{z,i}] D[pc[w],{w,i}]/i!,{i,0,n}];
check["signed Gaussian integral",Expand[moment[tp,z,w,2]-moment[p[z]pc[w],z,w,1]]===0];
check["fixed midpoint analytic mean",Expand[moment[p[z+t]p[z-t],t,s,1]-p[z]^2]===0];
check["fixed midpoint conjugate mean",Expand[moment[p[z+t]pc[w-s],t,s,1]-tp]===0];
h=p[z+t]p[z-t]; hc=pc[w+s]pc[w-s];
evenSum=Sum[(2j)! Coefficient[h,t,2j]Coefficient[hc,s,2j],{j,0,n}];
check["square-polynomial midpoint surplus",Expand[moment[h hc,t,s,1]-evenSum]===0];
check["exact angular average in any degree",
 FullSimplify[Integrate[Exp[I k theta],{theta,0,2Pi},
 Assumptions->Element[k,Integers] && k!=0],Element[k,Integers] && k!=0]===0];
check["repeated-root Laguerre polynomial",And@@Table[
 Expand[Sum[(-1)^j (q!/(q-j)!)^2 u^(q-j)/j!,{j,0,q}]
   -(-1)^q q! LaguerreL[q,u]]===0,{q,0,40}]];
check["positive surplus polynomial after translation",And@@Table[
 Expand[4^m (m!)^2 LaguerreL[m,-x]^2-(2m)!LaguerreL[2m,-2x]-
   Sum[Binomial[m,j]^2 (2j)! (2m-2j)! LaguerreL[2m-2j,-2x],{j,1,m}]]===0,
 {m,1,20}]];
check["Poisson mixture kernel",Sum[(x y)^j/(j!)^2,{j,0,Infinity}]==BesselI[0,2 Sqrt[x y]]//FullSimplify];
check["Laguerre negative mass primitive",And@@Flatten[Table[
 With[{a=Sum[(-2)^j Binomial[q,j] Binomial[k+j,j] Sum[y^l/l!,{l,0,k+j}],{j,0,q}]},
 Expand[a-D[a,y]-y^k LaguerreL[q,2y]/k!]===0],{q,2,8,2},{k,0,5}]]];
check["double root negative interval integral",
 FullSimplify[Integrate[2-(u-2)^2,{u,2-Sqrt[2],2+Sqrt[2]}]==8Sqrt[2]/3]];
check["double root gamma density margin",4 Sqrt[2]/(3 E)<1];
v=Integrate[(2-(u-2)^2)Exp[-u/2]/2,{u,2-Sqrt[2],2+Sqrt[2]}];
check["double root central margin",v<1];
check["central exact expression",FullSimplify[
  v==4 ((2+Sqrt[2])Exp[-1-1/Sqrt[2]]-(2-Sqrt[2])Exp[-1+1/Sqrt[2]])]];
Print["central negative integral = ",N[v,14]];
check["fixed-midpoint obstruction for the original coefficient",
  (4 Exp[-1/2]) (-((2)^2-4 (2)+2))==8/Sqrt[E] && 8/Sqrt[E]>2//FullSimplify];
check["centered quadratic midpoint polynomial",Expand[
  (z^2-b)(w^2-b)-4z w+2-(z^2 w^2-b(z^2+w^2)+b^2-4z w+2)]===0];
check["angular modulus lower bound coefficient",Binomial[1/2,1]^2==1/4];
check["region of possible quadratic negativity",FullSimplify[
  Expand[(u-b)^2-4u+2]==(u-b-2)^2-(4b+2)]];
check["clipped exponential second moment",FullSimplify[
  Integrate[u^2 Exp[-u/2]/2,{u,0,b},Assumptions->b>0]+
  b^2 Exp[-b/2]==8-(4b+8)Exp[-b/2],b>0]];
check["large b bound over the entire half-line",
  Resolve[ForAll[b,b>=14, b+2-Sqrt[4b+2]>=8],Reals] &&
  80 Exp[-4]<2-32 Exp[-7]];
check["square polygon exact deficit",FullSimplify[
  (1+b^2)^2-(b^4+4 b^2/2^d+g^2)==1-g^2+(2-2^(2-d))b^2]];
check["angular quadratic substitution",
  TrigExpand[c0+c1 Cos[t]+c2 Cos[2t]]==(c0-c2)+c1 Cos[t]+2c2 Cos[t]^2//FullSimplify];
(* Revision: n=2m positive even; all counting indices nonnegative integers.
   Z=X+iY, each real coordinate has variance 1. For a unit-norm seed,
   R=(W-1)/(B-1), assuming B>1. Squeeze r is real, tau=Tanh[r]. *)
Clear[del,cent,k,n,m,j,ell,t,x,y,s,p,d,b,v,r,u];
cent[k_]:=Binomial[2k,k]/4^k;
del[p_,k_]:=Sum[2^ell Binomial[p,ell]Binomial[k,ell],{ell,0,Min[p,k]}];
check["one-photon numerator",FullSimplify[2 Integrate[(1-y)Exp[-y/2]/2,{y,0,1}]==4 Exp[-1/2]-2]];
check["one-photon Husimi norm",Integrate[Sqrt[y]Exp[-y/2]/2,{y,0,Infinity}]^2==Pi/2];
check["Delannoy coefficients",And@@Flatten[Table[
  SeriesCoefficient[(1+t)^p/(1-t)^(p+1),{t,0,k}]==del[p,k],{p,0,12},{k,0,12}]]];
check["Delannoy generating logarithm",FullSimplify[
 p Log[1+t]-(p+1)Log[1-t]==2p ArcTanh[t]-Log[1-t],0<t<1 && p>=0]];
check["signed Laguerre moment generator",And@@Table[FullSimplify[
 Integrate[Exp[-(1-t)y]LaguerreL[n,2y],{y,0,Infinity},Assumptions->0<t<1]
 ==(-1)^n(1+t)^n/(1-t)^(n+1),0<t<1],{n,0,5}]];
check["arcsine mixture weights",FullSimplify[FunctionExpand[
 Binomial[m,j] Beta[j+1/2,m-j+1/2]/Pi/(cent[j]cent[m-j])]==1,
 Element[{m,j},Integers]&&m>=j>=0]];
ck[k_]:=4/Pi^2 Beta[k+3/4,3/4]/cent[k];
check["ratio of fixed-index limits",FullSimplify[FunctionExpand[
 ck[k+1]/ck[k]]==(k+3/4)(k+1)/((k+3/2)(k+1/2)),Element[k,Integers]&&k>=0]];
check["sine-regime constant",FullSimplify[FunctionExpand[
 ((2^(k+1)/Pi Gamma[k+3/4]Gamma[3/4]/(Gamma[k+3/2]Gamma[3/2]))/
  (2^(k+1)))*2/Sqrt[Pi]/cent[k]-ck[k]],Element[k,Integers]&&k>=0]===0];
check["endpoint split integral",FullSimplify[
 Integrate[t^(2k),{t,0,1-d},Assumptions->k>=0&&0<d<1]==(1-d)^(2k+1)/(2k+1),k>=0&&0<d<1]];
check["arcsine has no endpoint atom",FullSimplify[
  Limit[2 ArcSin[Sqrt[d]]/Pi,d->0,Direction->"FromAbove"]==0]];
check["factorial tail threshold",E/3<1];
check["sharp high-n supremum constant",FullSimplify[FunctionExpand[ck[0]]]==8Gamma[3/4]^2/Pi^(5/2)];
check["angular absolute cosine average",Integrate[Abs[Cos[x]],{x,0,2Pi}]/(2Pi)==2/Pi];
check["squeeze generator polynomial recurrence",FullSimplify[
  D[Exp[v t-b t^2/2],t]==(v-b t)Exp[v t-b t^2/2]]];
check["Gaussian squeezed probability window",FullSimplify[
  Integrate[Sqrt[u/Pi]Exp[-u x^2],{x,-Infinity,Infinity},Assumptions->u>0]==1,u>0]];
(* 1+t cos theta = C |1+q exp(i theta)|^2. Its mean log equals log C. *)
check["one-photon angular Jensen factor",FullSimplify[
  With[{a=(1+Sqrt[1-b^2])/2,q=b/(1+Sqrt[1-b^2])},a(1+2q x+q^2)==1+b x],-1<b<1]];
check["one-photon squeeze lower bound",FullSimplify[
 Cosh[r](1+Sqrt[1-Tanh[r]^2])/2==(1+Cosh[r])/2,Element[r,Reals]]];
check["affine surplus coefficient bound is sufficient",FullSimplify[
  (4/(2^(j+1)(j+1)!(j+3)))/(4/(2^j j!(j+2)))<1,Element[j,Integers]&&j>=1] &&
  2/3<(4Exp[-1/2]-2)/(Pi/2-1)];
check["Rice numerator coefficient",FullSimplify[
  Integrate[(1-y)y^j,{y,0,1},Assumptions->j>=0]/(2^j j!)==
   1/(2^j j!(j+1)(j+2)),Element[j,Integers]&&j>=0]];
Clear[evenH,oddH,temp,cc];
evenH[k_,cc_]:=(8k^2+4k+1)cc^2;
oddH[k_,cc_]:=2(2k+1)^2 cc^2;
temp[j_]:=2j+1+1/(4(j+1));
check["Rice comparison, even subsequence",FullSimplify[cc^2(
 temp[2k+2]/evenH[k+1,cc(2k+1)/(2k+2)]-temp[2k]/evenH[k,cc])>0,k>=0&&cc>0]];
check["Rice comparison, odd subsequence",FullSimplify[cc^2(
 temp[2k+3]/oddH[k+1,cc(2k+1)/(2k+2)]-temp[2k+1]/oddH[k,cc])>0,k>=0&&cc>0]];
check["squeezed one-photon envelope Jacobian",FullSimplify[
 (1-b^2)^(3/4)/Sqrt[(1+b)(1-b)]/Sqrt[1-b^2]==(1-b^2)^(-1/4),-1<b<1]];
check["fixed moment of the limiting Jacobi matrix",And@@Table[
  SeriesCoefficient[((2+t+1/t)/4)^j,{t,0,0}]==cent[j],{j,0,24}]];
Print["R1, high-n limit, separated-cat limit: ",N[{(4 Exp[-1/2]-2)/(Pi/2-1),ck[0],2/Pi},13]];
Print["All symbolic checks passed."];
