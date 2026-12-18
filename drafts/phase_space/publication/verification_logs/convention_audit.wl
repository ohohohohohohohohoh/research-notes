(* Cross-manuscript conventions. All phase-space coordinates dimensionless, hbar=1;
trace one, finite positive D, all log arguments positive. No energy assumptions. *)
ClearAll["Global`*"];
check[label_, expr_] := (Print[label, "  ", expr]; If[! TrueQ[expr], Exit[1]]);
Print[$Version];
check["trace-one to A=1 and inverse", FullSimplify[(dp/(1+dp))/(1-dp/(1+dp))==dp,dp>0]];
check["neighborhood logarithm shift", FullSimplify[Log[1/(dd/(1+dd))]-Log[1/dd]==Log[1+dd],0<dd<1]];
check["excess Renyi entropy", FullSimplify[2 Log[a]-Log[1+(a^2-1)]==0,a>=1]];
check["disjoint s-mode packets, trace convention", FullSimplify[((1+s t)^2-(1+s t^2))/(1+s t^2)==(2s t+s(s-1)t^2)/(1+s t^2),Element[s,Integers]&&s>=1&&t>0]];
check["output optimized b", FullSimplify[((1-l^2)/2-eta (1-l)^2/(1-eta)/.l->2eta/(1+eta))==(1-eta)/(2(1+eta)),0<eta<1]];
check["pure loss local rate at eta=3/4", Min[1/16,(1-3/4)/(2(1+3/4))]==1/16];
check["finite positive lambda, exponent", FullSimplify[Limit[(1-lam/y)^y,y->Infinity,Assumptions->lam>0]==Exp[-lam],lam>0]];
Print["7/7 convention checks passed."];
