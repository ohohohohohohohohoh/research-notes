(* k>=2 participating sites, integer order>=2 joint counts, d=Floor[order/2].
   A task copies an independent symbol to all k sites on undirected trees.
   Capacity times edge length is counted with fixed, nonnegative prices.
   Site counts are stratified by arity. No shared side information.
   In the surrogate LP, polynomial coefficients and R are real.
   All finite calculations use rationals or algebraic identities. Use a fresh kernel. *)
Print[$Version]; cnt=0;
test[tag_,val_]:=If[TrueQ[val],Print["PASS ",tag];cnt++,Print["FAIL ",tag," ",val];Exit[1]];
Print["1. The tree statistic and the primal minimax LP"];
mon[q_,d_]:=Table[q^i,{i,d}];
xs[k_]:=Table[t(k-t),{t,1,Floor[k/2]}];
lp[k_,d_]:=Module[{b=Array[c,d],conditions,t,vars,sol,vals,p},
  vars=Append[b,R];
  conditions=And@@Table[1<=mon[t,d].b<=R,{t,xs[k]}];
  sol=Minimize[{R,conditions},vars,Reals];
  p=Expand[mon[x,d].b/.Last[sol]];
  vals=(p/.x->#)&/@xs[k];
  If[!TrueQ[Min[vals]==1&&Max[vals]==First[sol]&&(p/.x->0)==0],Print["FAIL LP",k,d,sol];Exit[1]];
  {First[sol],p}];
s8=Table[lp[8,i],{i,4}];Print["k=8, d=1..4 ",s8];
test["arity eight LP",s8[[All,1]]=={16/7,33/28,64/63,1}];
test["degree one and two",Expand[s8[[1,2]]-x/7]==0&&Expand[s8[[2,2]]-x(23-x)/112]==0];
test["degree three table",((s8[[3,2]]/.x->#)&/@xs[8])=={1,64/63,1,64/63}];
test["degree four interpolant",Expand[s8[[4,2]]-1+Times@@((1-x/#)&/@xs[8])]==0];
test["triples as pair distances",Table[t(3-t)/2,{t,0,3}]=={0,1,1,0}];
test["same split as all cut edges",And@@Flatten[Table[1-Boole[t==0]-Boole[t==k]==Boole[0<t<k],{k,2,20},{t,0,k}]]];
Print["2. Hard examples. Each row gives symmetric masses by min(t,k-t)."];
(* u/R = H all requests split, v/R + (1-1/R) at zero = L. *)
witnesses={{{0,1,0,0,0},{9/16,0,0,0,7/16}},
 {{0,64/99,0,0,35/99},{15/99,0,84/99,0,0}},
 {{0,16/128,0,112/128,0},{2/128,0,56/128,0,70/128}}};
spread[v_]:=Join[Most[v]/2,{Last[v]},Reverse[Most[v]]/2];
Do[
 {hh,ll}=spread/@witnesses[[d]];
 test["probability vectors "<>ToString[d],Total[hh]==Total[ll]==1&&Min[hh]>=0&&Min[ll]>=0];
 test["all moments through order "<>ToString[2d+1],
   And@@Table[Sum[(hh[[i+1]]-ll[[i+1]])Binomial[i,j],{i,0,8}]==0,{j,0,2d+1}]];
 test["indistinguishable layout ratio "<>ToString[d],Total[hh[[2;;8]]]/Total[ll[[2;;8]]]==s8[[d,1]]],
 {d,3}];
test["four-party parity obstruction",
 Module[{z=Tuples[{0,1},4],good,bad},
  good=Select[z,EvenQ[Total[#]]&];bad=Complement[z,good];
  (And@@Table[Sort[good[[All,s]]]==Sort[bad[[All,s]]],{s,Subsets[Range[4],{3}]}])&&
  (Count[good,v_/;0<Total[v]<4]==6)&&(Count[bad,v_/;0<Total[v]<4]==8)]];
Print["3. Generalization to larger groups"];
test["one less even degree, even k, stated parity formula",
  And@@Table[lp[k,k/2-1][[1]]==2^(k-2)/(2^(k-2)-1),{k,4,16,2}]];
Do[Print["arity ",k," ratios for 2-,4-,6-,8-way statistics ",
 Table[lp[k,d][[1]],{d,Min[Floor[k/2],4]}]],{k,{4,6,8,12,16,32,64}}];
test["Chebyshev affine map sends endpoints to plus and minus one",
 FullSimplify[{(hi+lo-2lo)/(hi-lo),(hi+lo-2hi)/(hi-lo)}=={1,-1},0<lo<hi]];
test["Chebyshev price factor",FullSimplify[(Cosh[2z]+1)/(Cosh[2z]-1)==Coth[z]^2,z>0]];
test["Chebyshev expression at the origin",
 FullSimplify[Cosh[2 ArcTanh[s]]==(1+s^2)/(1-s^2),0<s<1]];
test["Markov inequality rearranged",
 FullSimplify[Implies[0<=q<1&&m>0&&q m>=1/2&&m<=r+q m&&r>=1,q>=1/(2r+1)],Element[{r,m,q},Reals]]];
test["crossing depends on even characters",
 And@@Table[Expand[1-(Times@@(1+Array[z,k])+Times@@(1-Array[z,k]))/2^k-
 (1-2^(1-k)Total[(Times@@#)&/@Select[Subsets[Array[z,k]],EvenQ[Length[#]]&]])]==0,{k,2,8}]];
test["degree two lower bound from two nodes",
 Module[{p=aa x+bb x^2},Simplify[(p/.x->12)==16/21 (p/.x->7)+5/12 (p/.x->16)]]];
test["Lagrange annihilation for 6-site statistics",
 Module[{p=aa x+bb x^2+cc x^3},Simplify[8(p/.x->7)-28(p/.x->12)+56(p/.x->15)-35(p/.x->16)==0]]];
test["endpoint difference for every even k, symbolic cancellation",
 FullSimplify[(2^(k-1)-2)2^(k-2)/(2^(k-2)-1)-2^(k-1)==0,k>2]];
test["hidden cheap block under randomization",FullSimplify[
 z>=r-(r-1)/n0,Element[{n0,r,y,z},Reals]&&r>=1&&n0>=1&&0<=y<=1/n0&&z==y+(1-y)r]];
test["order four cut identity by inclusion and exclusion",And@@Flatten[Table[
 Sum[(-1)^(j+1)Binomial[t,j]-If[j==k,Binomial[t,j],0],{j,1,4}]==Boole[0<t<k],
 {k,2,8},{t,0,Min[4,k]}]]];
Print["DONE ",cnt," cut and price checks"];Exit[0];
