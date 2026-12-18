(* Three independent channels, fixed 0<h<Pi/b, 0<a<b. k,a,b,D
   have units inverse length. R,L,h are lengths; E,sigma,r,d are
   dimensionless. epsilon/sigma -> E and delta/sigma^3 -> D,
   sigma -> 0 from above. In the mixed interior E,D,L>0. *)
ClearAll["Global`*"];
ok = True;
test[label_,expr_] := (Print[{label,expr}]; If[expr=!=True,ok=False]);
fr[r_,d_] := (6-2r+r d)(2-r d+2r d^2)/4;
dstar[r_] := 2(2-r)/(12-5r+Sqrt[144-96r+13r^2]);
g[r_] := fr[r,dstar[r]];
q[r_,d_] := 3r d^2+(12-5r)d+r-2;
Print[$Version];
test["root and endpoints", FullSimplify[q[r,dstar[r]]==0,0<=r<=1] &&
  FullSimplify[{g[0],g[1]}=={3,(901-61Sqrt[61])/216}]];
test["the envelope derivative equals the partial derivative",
  Factor[D[fr[r,d],d] - r q[r,d]/2]==0];
num=Expand[(1+2r)fr[r,d] + r(1-r)D[fr[r,d],r]];
test["r*g/(1-r)^3 has strictly positive derivative",
  Resolve[ForAll[{r,d},Implies[0<=r<=1 && 1/8<=d<=1/6,num>0]],Reals]];
test["critical equation after eliminating L", FullSimplify[
  (a ll (2ee+2dd ll)^2 gg/(2Pi)^3 /. ll->ee r/(dd(1-r))) ==
    (4a ee^3/((2Pi)^3 dd)) r gg/(1-r)^3,
  a>0 && ee>0 && dd>0 && 0<r<1 && gg>0]];
test["optical fraction inverse",FullSimplify[(dd ll/(ee+dd ll) /. ll->ee r/(dd(1-r)))==r,
   0<r<1 && dd>0 && ee>0]];
test["phase-only range coefficient",Simplify[
  (a ll(2ee)^2 g[0]/(2Pi)^3 /. ll->(2Pi)^3/(12a ee^2))==1,ee>0 && a>0]];
test["calibration-only range coefficient", FullSimplify[
  (a ll(2dd ll)^2 g[1]/(2Pi)^3 /. ll->((2Pi)^3/(4a dd^2 g[1]))^(1/3))==1,
  a>0 && dd>0]];
test["phase-end expansion",Normal[Series[g[r],{r,0,2}]]==3-13r/12+11r^2/216];
test["correction to the ideal volume determinant",
  FullSimplify[Limit[(g[r]-(3-3r/2+r^2/4))/r,r->0]==5/12]];
test["weighted homogeneity for every finite error ratio", FullSimplify[
  ({rrange(ep+cal rrange)^2,cal rrange/(ep+cal rrange)} /.
  {rrange->ll/sig^2,ep->sig ee,cal->sig^3 dd}) ==
  {ll(ee+dd ll)^2,dd ll/(ee+dd ll)},sig>0 && ll>0 && ee>=0 && dd>=0 && ee+dd>0]];
rd=(2-12d)/(1-5d+3d^2);
qd=Factor[rd fr[rd,d]/(1-rd)^3];
ld=Factor[rd/(1-rd)];
Print["rational parametrization: noise ratio and length*delta/epsilon = ",InputForm[{qd,ld}]];
test["rational parametrization and positive denominators", FullSimplify[
  q[rd,d]==0 && 0<rd<1 && rd/(1-rd)==ld &&
  1-5d+3d^2>0 && 7d+3d^2-1>0 && D[rd,d]<0,
  (Sqrt[61]-7)/6<d<1/6]];
Print["{lambda,G(lambda),r G/(1-r)^3}"];
Do[Print[{rr/2,N[g[rr],17],N[rr g[rr]/(1-rr)^3,17]}],{rr,{1/4,1/2,3/4}}];
If[!ok,Exit[1]];
