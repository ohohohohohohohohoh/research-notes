(* Real t in [0,1]. Reconstruction of quartics on a normalized cell. *)
b=Table[Binomial[4,k] t^k (1-t)^(4-k),{k,0,4}];
m=Table[b/.t->i/4,{i,0,4}]; p=Inverse[m];
scale=Apply[LCM,Flatten[Denominator[p]]];
q[t_]=c[0]+Sum[c[k]t^k,{k,1,4}];
ok=Expand[b.p.Table[q[i/4],{i,0,4}]-q[t]]===0 && p.m==IdentityMatrix[5];
Print["scale and integer interpolation matrix ",{scale,scale p}];
Print["exact quartic reconstruction ",ok]; Exit[If[TrueQ[ok],0,1]];
