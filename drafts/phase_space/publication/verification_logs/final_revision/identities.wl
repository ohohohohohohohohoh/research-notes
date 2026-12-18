(* Dimensionless modes at hbar=1. Real packet separation a>0, amplitude 0<t<1,
   A=a^2/2, 0<eta<=1, b=sqrt(eta)a. S,Y are independent N(0,1).
   No finite energy cutoff. Ancilla may be countable. *)
Print[$Version];
ok=True;
test[name_, proposition_, ass_:True] := Module[{r=FullSimplify[proposition,Assumptions->ass]}, Print[name," = ",r]; If[!TrueQ[r],ok=False]];
g[x_]:=Exp[-x^2/2]/Sqrt[2 Pi];
test["shifted diagonal ratios", (g[s+b]+Exp[-2 l]g[s-b])/(2 Exp[-l]g[s] q)==Exp[-b^2/2] Cosh[b s-l]/q, Element[{s,b,l,q},Reals]&&q>0];
test["dilation coherence and marginal interference",Exp[-(1-eta)a^2/2]Exp[-eta a^2/2]==Exp[-a^2/2]];
test["normalized negative phase average",Integrate[-Cos[y],{y,Pi/2,3 Pi/2}]/(2 Pi)==1/Pi];
test["tilted Gaussian amplitude",g[s+a]Exp[a(s+a)-a^2/2]==g[s]];
test["overlap rationalization",(1+u-Sqrt[1+u^2+2u c])/u==2(1-c)/(1+u+Sqrt[1+u^2+2u c]),u>0&&-1<c<1];
test["input overlap monotonicity",Reduce[u>0&&-1<c<1&&D[(1+u-Sqrt[1+u^2+2u c])/u,u]>0,{u,c},Reals]===False];
test["scaled defect",Expand[((1+t (1-o))^2-(1+t^2+2 t h))/t]==2(1-o)-2h+t ((1-o)^2-1),t>0];
test["half transmission",Exp[-eta a^2/2]/Exp[-(1-eta)a^2/2]==1/.eta->1/2];
test["cat window",Limit[(l^(3/4)-l^0)/Sqrt[2(l+l^(3/4))],l->Infinity]==Infinity];
test["excess scale family",Limit[(k l-l)/Sqrt[2 k l],l->Infinity,Assumptions->k>1]==Infinity,k>1];
test["normalized scale separation",Limit[(l+l^(3/4))/l,l->Infinity]==1];
test["vector rationalization denominator",Reduce[r>=0&&1+r>Sqrt[2(1+r^2)],r,Reals]===False];
test["convex Wehrl residual",D[-Sqrt[x]-x^2/8,{x,2}]>=0,0<x<=1];
test["heralded budget scalar",Reduce[j>=0&&k>=0&&Max[0,k-j]>k,{j,k},Reals]===False];
test["S3 global split",(x^(16/17))^(1/16)==x/x^(16/17),x>0];
test["cutoff boundary",Limit[2^qf/Beta[1/2,1-qf/2],qf->1]==2/Pi];
test["strictly mixed defect perturbation",Limit[Sqrt[t^4]/t,t->0,Direction->"FromAbove"]==0];
test["strictly mixed negativity perturbation",Limit[t^4/t,t->0]==0];
Print["ALL_TRUE = ",ok];Exit[If[ok,0,1]];
