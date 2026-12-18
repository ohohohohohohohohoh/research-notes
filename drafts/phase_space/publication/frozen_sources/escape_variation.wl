(* x,y,t real, k positive, 1/2<b<1, L positive;
   n,d,j nonnegative integral degrees in the finite kernel tests. *)
failed = {};
check[label_, value_] := (Print[label, "  ", value];
  If[! TrueQ[value], AppendTo[failed, label]]);
Print["kernel ", $Version];
ass = 1/2 < b < 1 && k > 0;
low = -Log[k]/b;
prim = -k Exp[-(1-b)t]/(1-b) + Exp[-t];
check["Mellin derivative and lower endpoint",
  FullSimplify[D[prim,t] == Exp[-t](k Exp[b t]-1) &&
     -(prim /. t -> low) == b k^(1/b)/(1-b) &&
     Limit[prim,t->Infinity, Assumptions->ass] == 0, ass]];
ang = Integrate[Cos[v]^p,{v,0,Pi/2}, Assumptions->1<p<2];
check["angular beta integral",FullSimplify[2 ang/Pi ==
  Gamma[(p+1)/2]/(Sqrt[Pi] Gamma[1+p/2]), 1<p<2]];
check["Gaussian Fourier mode",FullSimplify[
  Integrate[Exp[-y^2] Cos[2 s y],{y,-Infinity,Infinity},Assumptions->Element[s,Reals]]
  == Sqrt[Pi] Exp[-s^2], Element[s,Reals]]];
check["cross parity kernel",FullSimplify[
 ComplexExpand[Re[((x-I y)-b(x+I y)) Exp[b (x+I y)^2/2]]] ==
 Exp[b(x^2-y^2)/2]((1-b)x Cos[b x y]+(1+b)y Sin[b x y]),
 Element[{x,y,b},Reals]]];
check["parity positive parts",Resolve[ForAll[{v,w},
 Max[0,-v+w]+Max[0,-v-w]-2Max[0,-v] == Max[0,Abs[w]-Abs[v]]], Reals]];
check["Jacobian scale",FullSimplify[
 D[Sqrt[l^2+2t],t] Sqrt[l^2+2t] == 1, l>0 && 2t> -l^2]];
check["leading ring symbol",
 And@@Table[Expand[Limit[Sum[(-1)^j Binomial[d,j] Product[n-i,{i,0,j-1}]
        v^j/n^j,{j,0,d}],n->Infinity]-(1-v)^d] === 0,{d,1,12}]];
check["radial boundary scale",FullSimplify[
 Limit[(1+h/(3n/2))^((n-d)/2),n->Infinity,Assumptions->Element[{h,d},Reals]]==Exp[h/3],
 Element[{d,h},Reals]]];
check["subharmonic comparison radial Laplacian",
 FullSimplify[D[Sqrt[1+r^2],{r,2}]+D[Sqrt[1+r^2],r]/r ==
  (2+r^2)/(1+r^2)^(3/2),r>0]];
check["coherent-deficit scalar envelope",
 Resolve[ForAll[r,r>=0,2 Max[2r-1,0]<=5(Sqrt[1+r^2]-1)],Reals]];
check["identical-packet cross-ratio gap",FullSimplify[
 R0 - q ((1-v)R0+v) > 0, 0<v<=1 && 0<q<1 && R0>q]];
d0=Pi/2-1; A0=Sqrt[Pi/2]; gap=Pi/2-(4 Exp[-1/2]-1)-6 A0/64-1/64^2;
check["multiscale budget",FullSimplify[gap>1/40 &&
  1-gap/(A0+1/64)^2 < 99/100]];
moment[s_]:=Gamma[(1+s)/2]/(Sqrt[Pi]Gamma[1+s/2]);
cN[s_,d_,v_]:=v^2/(s-1) (2(1-1/s)^d/v)^s moment[s];
cA[s_,v_]:=v^(1-s) Gamma[1-s/2]Gamma[(s-1)/2]/
 (2s Gamma[s/2]Gamma[(3-s)/2]);
vac[s_]:=2^s Gamma[(3-s)/2]/(Sqrt[Pi] Gamma[1-s/2]);
check["radial Riesz kernel Laplacian",FullSimplify[
 D[r^(-s),{r,2}]+D[r^(-s),r]/r==s^2 r^(-s-2),r>0 && 1<s<2]];
betaInt=Integrate[w^(-1/2)(1-w)^(-s/2),{w,0,1},Assumptions->1<s<2];
check["Schwinger radial convolution",FullSimplify[
 Gamma[(s-1)/2]betaInt/(2s Gamma[s/2]Sqrt[Pi])==cA[s,1],1<s<2]];
check["coherent degeneration",FullSimplify[
 FunctionExpand[cN[s,0,v]/(2v cA[s,v]) / vac[s]]==1,1<s<2 && v>0]];
check["coherent endpoints",FullSimplify[Limit[vac[s],s->1]==2/Pi &&
 Limit[vac[s],s->2,Direction->"FromBelow"]==0]];
check["digamma anchor",FullSimplify[PolyGamma[0,1]-PolyGamma[0,1/2]==2Log[2]]];
Print["monomial coherent degeneration s=3/2  ",N[vac[3/2],15]];
chord=Integrate[Sqrt[2 Sin[w]],{w,0,Pi},Assumptions->True]/Pi;
chordSharp=8 Gamma[3/4]^2/Pi^(5/2);
check["sharp packet energy",FullSimplify[FunctionExpand[(2 chord/Pi)/chordSharp]==1]];
check["automorphism on circle",FullSimplify[
 1-(rho+u)/(1+rho u)==(1-rho)(1-u)/(1+rho u),1+rho u!=0]];
check["Gaussian pair crossing condition",Resolve[ForAll[{v,w,h},
 Implies[v>=0 && w>=0, Equivalent[Exists[r,r>0 && 2h r>v+r^2 w],
 h>0 && h^2>v w]]],Reals]];
Print["sharp separated Gaussian R  ",N[chordSharp,15]];
coef[b_]:=b (2(1-b))^(1/b) Gamma[(1+1/b)/2]/
 (Pi(1-b) Gamma[1+1/(2b)] d0);
Print["scaled ratio coefficients K/d0  ",N[coef/@{3/5,2/3,3/4,9/10},15]];
Print["budget gap, ratio upper bound  ", N[{gap,1-gap/(A0+1/64)^2},15]];
If[failed=!={},Print["failed ",failed];Exit[1],Exit[0]];
