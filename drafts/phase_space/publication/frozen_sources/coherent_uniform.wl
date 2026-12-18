(* All planar variables are real pairs. R>=2, u>0, t real,
   the outer radial switch is evaluated on 0<=v<=1.
   Tests use exact constants and do not estimate an extremum numerically. *)
bad={};
ck[s_,expr_]:=(Print[s,"  ",expr];If[!TrueQ[expr],AppendTo[bad,s]]);
Print[$Version];
dens[u_]:=Exp[-u]/(2 Pi);
ker[u_]:=ExpIntegralE[1,u]/(4 Pi);
rad[p_]:=2D[p,u]+2u D[p,{u,2}];
ck["Gaussian Green density",FullSimplify[rad[ker[u]]==dens[u],u>0]];
ck["Gaussian Green pole flux",
 FullSimplify[4 Pi u D[ker[u],u]==-Exp[-u],u>0]];
ck["radial logarithmic curvature",
 FullSimplify[rad[-u-Log[u]+Log[l[u]]]==
 -2+2l'[u]/l[u]+2u(l''[u]/l[u]-(l'[u]/l[u])^2),u>0&&l[u]>0]];
ck["Laplace factor derivatives",FullSimplify[
 D[u/(u+t),u]==t/(u+t)^2 && D[u/(u+t),{u,2}]==-2t/(u+t)^3,u>0&&t>=0]];
cut[v_]:=10v^3-15v^4+6v^5;
ck["C2 switch and bounds",Resolve[ForAll[v,0<=v<=1,
 0<=cut[v]<=1 && 0<=cut'[v]<=2 && -15<=cut''[v]<=15],Reals] &&
 {cut[0],cut[1],cut'[0],cut'[1],cut''[0],cut''[1]}=={0,1,0,0,0,0}];
ck["Husimi maximum removes linear jet",FullSimplify[
 (D[Exp[-x^2-y^2] ((1+a x-b y)^2+(b x+a y)^2),{{x,y}}]/.
 {x->0,y->0})=={2a,-2b},Element[{a,b},Reals]]];
ck["Orlicz Laplacian",FullSimplify[
 D[Sqrt[1+r^2],{r,2}]+D[Sqrt[1+r^2],r]/r==(2+r^2)/(1+r^2)^(3/2),r>0]];
ck["Orlicz envelope",Resolve[ForAll[r,r>=0,
 Min[r,r^2] <= (1+Sqrt[2])(Sqrt[1+r^2]-1)],Reals]];
ck["circle feet",FullSimplify[-Exp[I t] Cos[t]==-(1+Exp[2I t])/2,
 Element[t,Reals]]];
ck["projection angular linear moment",
 Integrate[Cos[t],{t,0,Pi/2}]-Integrate[Cos[t],{t,Pi/2,Pi}]==2 &&
 Integrate[Sin[t],{t,0,Pi/2}]-Integrate[Sin[t],{t,Pi/2,Pi}]==0];
ck["positive part and real projection",Resolve[ForAll[{a,v},a!=0,
 2 Max[-Sign[a] v-Abs[a],0]==Abs[a+v]-Sign[a](a+v)],Reals]];
ck["holomorphic pullback of Laplacian",
 FullSimplify[Tr[D[p[x^2-y^2,2x y],{{x,y},2}]]==
 4(x^2+y^2)(Derivative[2,0][p][x^2-y^2,2x y]+Derivative[0,2][p][x^2-y^2,2x y])]];
ck["curvature error for squared cutoff",
 FullSimplify[-s[x,y]^2 Tr[D[Log[s[x,y]^2],{{x,y},2}]] ==
 2(D[s[x,y],x]^2+D[s[x,y],y]^2)-2s[x,y]Tr[D[s[x,y],{{x,y},2}]],s[x,y]>0]];
ck["radial moment and factor four",
 FullSimplify[Integrate[r^(2n+1) Exp[-r^2/2],{r,0,Infinity},
 Assumptions->Element[n,Integers]&&n>=2]==2^n n!,Element[n,Integers]&&n>=2]];
ck["kernel at a critical line, exact odd sum",
 Sum[1/(2n+1)^2,{n,0,Infinity}]==Pi^2/8];
ck["finite-radius Fock moment boundary term",FullSimplify[
 D[r^(2n)Exp[-r^2],r]==2n r^(2n-1)Exp[-r^2]-2r^(2n+1)Exp[-r^2],
 r>0&&Element[n,Integers]&&n>=2]];
ck["moving disk exponents",FullSimplify[
 Sqrt[v]Exp[2Log[1/v]/8]==v^(1/4) &&
 Exp[-Log[1/v]/128]==v^(1/128),0<v<1]];
ck["Green error constants",33*45/(2 Pi)<237//FullSimplify];
q=2/Pi; r1=(4Exp[-1/2]-2)/(Pi/2-1);
ck["strict gap",FullSimplify[r1-q>1/10]];
Print["q, R1, gap: ",N[{q,r1,r1-q},16]];
If[bad==={},Exit[0],Print[bad];Exit[1]];
