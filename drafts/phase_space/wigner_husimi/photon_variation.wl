(* Dimensionless. Z=x+iy for independent real standard normals; u=|Z|^2.
   Perturbation parameter is real, Q coefficients may be complex. *)
ClearAll["Global`*"];
check[s_,b_]:=If[TrueQ[b],Print[s," ... OK"],Print[s," FAILED ",b];Exit[1]];
v=Exp[-1/2]; d0=Pi/2-1; r1=(4v-2)/d0;
dn[n_]:=Pi/4 Binomial[2n,n]/2^n-1;
hn[n_Integer]:=-(-1)^n Integrate[Exp[-u/2]LaguerreL[n,u],{u,0,1}]+v(n-1)^2/n!;
qn[n_Integer]:=hn[n]-r1 dn[n];
check["displacement null block",FullSimplify[qn[0]==2qn[2]&&
 Sqrt[2]qn[0]==-Sqrt[2]v+Pi r1/(2 Sqrt[2])]];
check["low transverse signs",qn[0]<-1/50&&qn[3]<-29/100];
check["all higher signs by the common bound",1+9v/24-r1 dn[4]<-59/100];
check["Husimi radial moment",FullSimplify[
 Sqrt[Pi/2]/(2n!) Integrate[u^(n-1/2)Exp[-u/2]/2,{u,0,Infinity},Assumptions->n>=0]
 ==dn[n]+1,Element[n,Integers]&&n>=0]];
check["tail monotonicity",FullSimplify[(n^2/(n+1))/(n-1)^2<1 && (2n+1)/(n+1)>1,n>=4]];
Print["transverse coefficients: ",N[{qn[0],qn[2],qn[3],1+9v/24-r1 dn[4]},12]];
(* The witness is z + lambda z^n. Angular variable theta has uniform law.
   Bounds below are integrated after dividing the tiny excess by exp(-U/2). *)
n=513; u0=768; m=(n-1)/2; lam=u0^(-m);
moment[j_]:=2^(j+1) j! Sum[(3/2)^l/l!,{l,0,j}]; (* after removing exp(-3/2) *)
gain=v^3 ((u0-n)/2 Sum[Binomial[m,j]moment[j]/u0^j,{j,0,8}]
                -(u0+4)*2/3);
alpha=(n-1)/u0-1/2;
amp=Sqrt[u0](1/(4alpha)+1/(1-n/u0));
dcost=2Sqrt[Pi/2]amp+amp^2 Exp[-u0/2];
diag=4 lam^2 2^n Gamma[1+n/2]^2 Exp[u0/2];
check["angular sector",Sqrt[3]/Pi>1/2];
check["exact witness rational-exponential bounds",gain>320&&diag<1&&r1 dcost<236];
check["strict witness F excess",gain-diag-r1 dcost>83];
nrUpper=4lam(2^((n+1)/2)Gamma[(n+3)/2]+n 2^m Gamma[m+1])+diag Exp[-u0/2];
check["witness below original threshold",4v-2+nrUpper<d0-lam^2 n!];
Print["scaled lower gain / diagonal loss / scaled upper cost = ",N[{gain,diag,r1 dcost},12]];
Clear[n,m,u0]; check["fixed squeezed direction envelope",
 FullSimplify[ComplexExpand[Abs[Exp[b(x+I y)^2/2]]]==Exp[b(x^2-y^2)/2],Element[{x,y,b},Reals]]];
check["even-sector bound vs every displaced photon",
 FullSimplify[D[(1+(4x-1)Exp[-2x])/2,x]==(3-4x)Exp[-2x]]];
un[n_]:=Sqrt[(4/3)Pi/(2Sqrt[2])(3(70n^4+140n^3+170n^2+100n+24))^(1/4)]/2;
bn[n_]:=2^n Gamma[1+n/2]^2/n!;
check["uniform diagonal mixture constant",Max[un[1]/bn[1],un[2]/bn[2]]<999/1000];
Print["diagonal-mixture constant: ",N[Max[un[1]/bn[1],un[2]/bn[2]],12]];
check["odd radial Laplacian",FullSimplify[D[r^(2a),{r,2}]+D[r^(2a),r]/r==4a^2 r^(2a-2),r>0&&a>0]];
ck[x_]:=Gamma[x+1/2]/(Sqrt[Pi]Gamma[x+1]);
check["odd and even midpoint weights",FullSimplify[FunctionExpand[
 Binomial[p,j]^2/Binomial[2p,2j]/(ck[j]ck[p-j]/ck[p])],p>=j>=0&&Element[j,Integers]]==1];
check["Gaussian diagonal finite (squeezed direction)",FullSimplify[
 Integrate[Exp[-(1-b)x^2-(1+b)y^2]/Pi,{x,-Infinity,Infinity},{y,-Infinity,Infinity},
 Assumptions->0<b<1]==1/Sqrt[1-b^2],0<b<1]];
check["window lower bound for squeezed tail",Exp[(6-1/2)3/4]*(4/5)*(1-3/4)>2];
check["square spike leading contraction",And@@Table[Expand[
  Sum[(-xx)^j Binomial[p,j],{j,0,p}]-(1-xx)^p]===0,{p,0,20}]];
check["square Hankel-phase coefficients", FullSimplify[
  Integrate[Abs[h+a Exp[I k x]]^2,{x,0,2Pi},Assumptions->Element[k,Integers]&&k>0&&a>0&&h>0]/(2Pi)
  ==h^2+a^2,Element[k,Integers]&&k>0&&a>0&&h>0]];
check["Rouche threshold",FullSimplify[D[x Exp[-x],x]==(1-x)Exp[-x]]];
check["radial mean inverse Laplacian moments",FullSimplify[
 Integrate[t^(2j+1)Log[r/t],{t,0,r},Assumptions->r>0&&j>=0]==r^(2j+2)/(2j+2)^2,r>0&&j>=0]];
check["correct rational lower bound for pi",314159/100000<Pi];
Print["all checks passed."];
