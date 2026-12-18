(* hbar=1. Gaussian Cartesian variables have variance one. a,c complex,
   real and imaginary coefficient coordinates range over closed boxes.
   T is the density relative to this Gaussian. Vacuum is excluded from R. *)
passed=0; failed={};
ck[name_,expr_]:=If[TrueQ[expr],passed++;Print["PASS ",name],
  AppendTo[failed,name];Print["FAIL ",name," ",InputForm[expr]]];
Print[$Version];
pp=a+b z+c z^2;
ck["quadratic curvature",Expand[pp D[pp,{z,2}]-D[pp,z]^2-
  (2a c-b^2-2b c z-2c^2 z^2)]===0];
bil[p_,q_]:=Sum[(-1)^j D[p,{z,j}]D[q,{w,j}]/j!,{j,0,2}];
ck["all nine Wigner matrix entries",Table[Expand[bil[z^k,w^l]],{k,0,2},{l,0,2}]==
  {{1,w,w^2},{z,z w-1,z w^2-2w},{z^2,z^2 w-2z,z^2 w^2-4z w+2}}];
ck["signed curvature of parameter interpolation",Expand[
 (1-t)(x^2)+t(x+h)^2-(x+t h)^2-t(1-t)h^2]===0];
ck["midpoint harmonic lower bound",FullSimplify[
 Integrate[(a Sin[2t]+b Cos[2t]+c Sin[4t]+d Cos[4t])^2,{t,0,2 Pi}]/(2Pi)==
   (a^2+b^2+c^2+d^2)/2]];
ck["Bernstein power coordinates",
 And@@Flatten[Table[Expand[Sum[Binomial[4,k]t^k(1-t)^(4-k)*
   Sum[Binomial[p,v]Binomial[k,v]/Binomial[4,v] x^(p-v)h^v,{v,0,Min[k,p]}],
    {k,0,4}]-(x+h t)^p]===0,{p,0,4}]]];
ck["Gaussian tail moments",FullSimplify[
 Table[Integrate[r^(2j+1)Exp[-r^2/2],{r,8,Infinity}],{j,0,2}]==
 Exp[-32]{1,66,4360}]];
ck["input and tail outward constants",FullSimplify[Sqrt[Pi]>177/100 &&
 Exp[-32]<1267/10^17 && 708/1000>1/Sqrt[2]]];
ck["vacuum bound monotone and below photon",FullSimplify[
 D[l^(-4)Exp[-1/(8l^2)],l]>0,0<l<=1/16] &&
 FullSimplify[192*9*Exp[6]*16^4 Exp[-32]<1/2]];
s=Exp[-1/2]; r1=(4s-2)/(Pi/2-1);
hcoef[k_]:=-(-1)^k Integrate[Exp[-u/2]LaguerreL[k,u],{u,0,1}]+s(k-1)^2/k!;
jcoef[k_]:=Pi/4 Binomial[2k,k]/2^k-1;
k0=hcoef[0]-r1 jcoef[0]; k3=hcoef[3]-r1 jcoef[3];
ck["negative Hessian on constant and cubic modes",
 FullSimplify[k0< -1/50 && k3< -29/100]];
ck["single photon strict lower bound",FullSimplify[74654/100000<r1<74655/100000]];
(* d is the algebraic placeholder for Conjugate[c]. *)
shifted=Normal[Series[Exp[-c z](a+z+d+c(z+d)^2),{z,0,3}]];
g0=a+d+c d^2; g1=1+2c d-c g0;
ck["translated state jets",And@@Table[Expand[Coefficient[shifted,z,k]-
   {g0,g1,-2c^2 d+c^2 g0/2,-c^2/2+c^3 d-c^3 g0/6}[[k+1]]]===0,{k,0,3}]];
upper4[t_,x_,v_]:=(-564870t^4+288116t^3 x-219804t^2 x^2+68312t^2 v+
   75746t x(x^2+v)-18937(x^2+v)^2)/10^6;
ck["compact normalized photon directions: both boundary faces",
 Resolve[ForAll[{t,x,v},0<=t<=1 && v>=0 && x^2+v<=1 &&
  (t==1 || x^2+v==1),-81/50 ((t-x)^2+v)+upper4[t,x,v]+1/10000 < -23/100],Reals]];
circleNorm[p_]:=PolynomialRemainder[
 Expand[(p/.r->1+(x+I y)/2)(p/.r->1+(x-I y)/2)],y^2+x^2-1,y];
{ma,mb,mc}=circleNorm/@{r^2-1,r(r^2-2),r^4-4r^2+2};
gap=ma-(2/5)^2 mb-(1/5)^4 mc;
ck["analytic primary-root disk by Rouche",
 Resolve[ForAll[x,-1<=x<=1,Evaluate[gap>0 && gap^2>4(2/5)^2(1/5)^4 mb mc]],Reals] &&
 FullSimplify[(3/2)^2(1+(3/2)^2+2(1/5)(3/2)((3/2)^2+2)+
    (1/5)^2((3/2)^4+4(3/2)^2+2))Exp[((3/2)^2+(1/5)^2)/2+(3/2)/5]<70]];
ck["real primary disk and outer annulus",
 Resolve[ForAll[{r,t,k},0<=r<=1/2&&0<=t<=1/9&&-1<=k<=1,
  r^2-1+2t r(r^2-2)k+t^2(r^4-4r^2+2)<0],Reals] &&
 Resolve[ForAll[{r,t,k},0<t<=1/9 && 3/2<=r<=3/(4t) && -1<=k<=1,
    r^2-1+2t r(r^2-2)k+t^2(r^4-4r^2+2)>0],Reals]];
ck["root-coordinate conversion",
  21/200+(21/200)/9^2<1/9 && (21/200)/(1-2(21/200)/9)<1/9];
ck["mass, far disk and omitted Husimi positive moments",
 FullSimplify[(1/6+7/2+6+1)Exp[1/81]/81<135/1000 &&
  9^4(15 Exp[-81*27/100]+400 Exp[-81/4])<5/1000 &&
  4 Exp[1/162](1+9/4+4/(81(12/25)))/(2(12/25))<15 &&
  Integrate[(r^2+r^4+r^6/4)Exp[-r^2/4],{r,0,Infinity}]<100] &&
 FullSimplify[D[Exp[-k/v^2]/v^4,v]>0,0<v<=1/9 && k>=1/4]];
ck["combined strict margins and finite-cover comparison",
 (16+15+135+5)/1000<23/100 && FullSimplify[r1>74654/10^5]];
(* Independent moving-boundary expansion. Solve for u=r^2 near 1; factor
   exp(-1/2) from the short integral between u=1 and its moving endpoint. *)
edge[v_,e_]:=-v-2e Sqrt[1+v](v-1)k-e^2(v^2-2v-1);
vroot=0;
Do[vroot+=e^j Simplify[SeriesCoefficient[edge[vroot,e],{e,0,j}]],{j,1,3}];
integrand=Normal[Series[e edge[e y,e]Exp[-e y/2-e b Sqrt[1+e y]],{e,0,4}]];
boundInt=Normal[Series[(Integrate[integrand,y]/.y->Expand[vroot/e])-
   (Integrate[integrand,y]/.y->0),{e,0,4}]];
ck["independent moving boundary at orders two and four",
 Simplify[Coefficient[boundInt,e,2]==2k^2 &&
  Coefficient[boundInt,e,4]==k^2 b^2+(2k^3-2k)b+k^4/6+k^2+1/2]];
Print["R1, K0, 3 K3/2 = ",N[{r1,k0,3k3/2},15]];
Print["passed=",passed," failed=",Length[failed]];
If[failed==={},Exit[0],Exit[1]];
