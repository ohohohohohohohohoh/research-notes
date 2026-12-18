(* Recheck raw whole-cell CAD cases using an invertible coordinate at r>0.
   All variables are real. The full H-system and oriented determinant are
   read from the earlier direct queries, not from the NLSat decisions. *)
ClearAll["Global`*"];
source=SelectFirst[{"mix_final_cells.wl",FileNameJoin[{"experiments","mix_final_cells.wl"}],
  FileNameJoin[{DirectoryName[$InputFileName],"mix_final_cells.wl"}]},FileExistsQ];
If[!StringQ[source],Exit[1]];
lines=Select[Import[source,"Lines"],
  StringStartsQ[#,"check[\"U1.209.0\""] || StringStartsQ[#,"check[\"U1.231."]&];
If[Length[lines]!=3,Exit[1]];
fr[t_,d_]:=(6-2t+t d)(2-t d+2t d^2)/4;
norm[p_] := Module[{f=Expand[p]},
  If[f===0,Return[0]];
  While[Expand[f/.r->0]===0,f=PolynomialQuotient[f,r,r]];
  While[Expand[f/.r->1]===0,f=PolynomialQuotient[f,1-r,r]];
  Factor[f]];
tests={}; verifiedBernsteinIDs={}; Print[$Version];
check[id_,vars_,h_,t_,obj_] := Module[{rule,old,vs,dom,forms,relaxed,gap,coef,out},
  If[t=!=r,Exit[1]];
  {old,rule}=If[id=="U1.209.0",{u2,u2->r w},{u6,u6->2-r w}];
  vs=Append[DeleteCases[DeleteCases[vars,r],old],w];
  dom=List@@h;
  forms=dom /. {GreaterEqual[a_,b_]:>a-b,LessEqual[a_,b_]:>b-a};
  If[!FreeQ[forms,_LessEqual|_GreaterEqual|True|False],Exit[1]];
  relaxed=And@@(#>=0& /@ Select[norm /@ (forms/.rule),FreeQ[#,r]&]);
  gap=Expand[Cancel[(obj/.rule)/r]-fr[r,1/6]];
  If[Exponent[gap,r]!=2,Exit[1]];
  coef={gap/.r->0,(gap/.r->0)+Coefficient[gap,r,1]/2,gap/.r->1};
  If[Expand[{(1-r)^2,2r(1-r),r^2}.coef-gap]=!=0,Exit[1]];
  out=Table[With[{query=relaxed && c<0},Resolve[Exists[Evaluate[vs],query],Reals]],{c,coef}];
  AppendTo[tests,out]; If[out===ConstantArray[False,3],AppendTo[verifiedBernsteinIDs,id]];
  Print[{id,out}]];
Scan[ToExpression,lines];
Print["Final coefficient tests: ",Tally[Flatten[tests]]];
If[Flatten[tests]=!=ConstantArray[False,9],Exit[1]];
