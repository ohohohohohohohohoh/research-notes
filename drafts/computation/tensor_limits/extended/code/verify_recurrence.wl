(* Derivatives, exact identities and workload counts. Each output "PASS" has a
   boolean test. The arguments on genericity, topology and finite access
   protocols are in the paper. Units are real scalars, scalar gates, steps.
   Zero initial state. One real input, one scalar sum of the next hidden states.
   The displayed families are witnesses in standard analytic parameter spaces. *)
Print[$Version];
ncheck=0;
test[tag_,v_]:=(ncheck++;If[TrueQ[v],Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]]);
logis[z_]:=1/(1+Exp[-z]);
real=Element[{al,be,ww,x,aa,gg,u,v,cc,xx,hh},Reals];
ranges=real&&1/4<al<1/2&&3/4<be<1&&ww>0;
eq[expr_]:=TrueQ[FullSimplify[expr,ranges]];
Print["A. Plain tanh and GRU witnesses"];
plain=Tanh[al hh+ww x];
gru=hh/2+Tanh[(2al-1)hh+ww x]/2;
test["zero equilibrium",({plain,gru}/.{hh->0,x->0})=={0,0}];
test["reachable linearization",eq[({D[#,hh],D[#,x]}&/@{plain,gru}/.{hh->0,x->0})=={{al,ww},{al,ww/2}}]];
test["one-step probe derivatives",eq[({D[plain,hh],D[gru,hh]}/.hh->0)==
  {al Sech[ww x]^2,1/2+(al-1/2)Sech[ww x]^2}]];
test["sech tail", FullSimplify[Sech[z]^2==4 Exp[-2z]/(1+Exp[-2z])^2,Element[z,Reals]] &&
 Limit[4/(1+u)^2,u->0]==4];
Print["B. LSTM, no peepholes. Local symbols aa,gg treated independently until substitution."];
cs=1/4;ts=Tanh[cs];hs=ts/2;
g0=ArcTanh[2 (1-al) cs];
a0=ArcTanh[2 cs]-g0;
test["g and a identities",eq[{Tanh[g0],Tanh[a0+g0]}=={2(1-al)cs,2cs}]];
test["a strictly increases",eq[D[a0,al]==2 cs/(1-4 (1-al)^2 cs^2) && D[a0,al]>0]];
test["a range",eq[0<2 (1-al) cs<2 cs] && TrueQ[FullSimplify[0<ArcTanh[2 cs]<3/4]]];
cp=al cc+Tanh[aa x+gg]/2;
hp=logis[2 be x+4 be hh/ts-2 be] Tanh[cp];
equil={cc->cs,hh->hs};init={cc->0,hh->0};
test["primer and equilibrium",eq[({cp,hp}/.{aa->a0,gg->g0}/.init/.x->1)=={cs,hs}] &&
 eq[({cp,hp}/.{aa->a0,gg->g0}/.equil/.x->0)=={cs,hs}]];
kk=Sech[cs]^2/2;pp=aa Sech[gg]^2/2;
mat={{al,0},{kk al,be}};bv={pp,kk pp+be ts/2};
der=Outer[D,{cp,hp},{cc,hh,x}];
jac=der/.equil/.x->0/.Tanh[gg]->2(1-al)cs;
test["2x2 state and 2x1 input derivatives",eq[jac==(Join[mat,Transpose[{bv}],2]/.Sech[gg]^2->1-4(1-al)^2 cs^2)] ||
 eq[(der/.equil/.x->0/.gg->g0)==(Join[mat,Transpose[{bv}],2]/.gg->g0)]];
left={{1,0},{kk al/(be-al),1}};
test["left eigenvectors",eq[Det[left]==1 && left.mat==DiagonalMatrix[{al,be}].left]];
test["positive modal input gains",FullSimplify[And@@Thread[left.bv>0],ranges&&aa>0]];
cur=al cs+Tanh[aa x+gg]/2;
obs={al logis[2 be x] Sech[cur]^2,4 be logis[2 be x](1-logis[2 be x]) Tanh[cur]/ts};
test["probe sensitivity formulas",eq[(der[[2,1;;2]]/.equil)==obs]];
(* u=exp(-2 aa x), v=exp(-2 be x). The change of variables is exact. *)
cuv=al cs+(1-Exp[-2 gg] u)/(2 (1+Exp[-2 gg] u));
uv={al Sech[cuv]^2/(1+v),4 be v Tanh[cuv]/(ts (1+v)^2)};
test["tail substitution",eq[(uv/.{u->Exp[-2 aa x],v->Exp[-2 be x]})==obs]];
lim=al cs+1/2;
lead={2 al Exp[-2 gg] Sech[lim]^2 Tanh[lim],4 be Tanh[lim]/ts};
test["leading orders and limits",eq[(uv/.{u->0,v->0})=={al Sech[lim]^2,0}] &&
 eq[({D[uv[[1]],u],D[uv[[2]],v]}/.{u->0,v->0})==lead]&&(uv[[2]]/.v->0)===0];
test["leading coefficients strictly positive",eq[And@@Thread[lead>0]]];
Print["LSTM slopes ",lead];
Print["C. Linear algebra instances and adaptive probe accounting"];
Do[
  roots=Array[lam,n];gains=Array[ggain,n];
  vdm=Table[roots[[i]]^(j-1),{i,n},{j,n}];
  prod=Times@@Flatten@Table[roots[[j]]-roots[[i]],{i,n},{j,i+1,n}];
  test["Vandermonde and weighted linear reachability n="<>ToString[n],
    Expand[Det[DiagonalMatrix[gains].vdm]-Times@@gains prod]===0];
  test["attention powers determinant n="<>ToString[n],
    Expand[Det[DiagonalMatrix[roots].vdm]-Times@@roots prod]===0];
,{n,1,5}];
test["self value yields a partition function",FullSimplify[
 ((st+vv wt)/(zz+wt)-(st+vv0 wt)/(zz+wt))/(vv-vv0)==wt/(zz+wt),
 wt>0 && zz>0 && vv!=vv0]];
test["total reads and writes over n positions",
 FullSimplify[Sum[(j-1)rk,{j,1,n}]==rk n (n-1)/2&&Sum[rk,{j,1,n}]==rk n,
 Element[n,Integers]&&n>=1]];
(* Scalar gate graph: scale q once, dot products, exponentials, weighted sums,
   denominator, quotient. A current self item is included, as in the lower proof. *)
nu=t+1;
direct=h+nu(h+h-1+1)+nu d+(nu-1)d+(nu-1)+d;
low=t(h+d)+2h+d-d;
test["scalar-gate formulas",Expand[direct-(h+(t+1)(2h+2d+1)-1)]===0&&
 Expand[direct-2low-(t+2d-h)]===0];
ex={h->128,d->128,t->4096};
height=5+Ceiling[Log[2,128]]+Ceiling[Log[2,4097]];
depthMin=Ceiling[Log[2,(t(h+1)+2h+1)/.ex]];
test["gate and depth interval", (low/.ex)==1048832 && (direct/.ex)==2101888 &&
 1<(direct/low/.ex)<2005/1000 && height==25 && depthMin==20];
Print["lower, direct, ratio, depth range ",{low/.ex,direct/.ex,N[direct/low/.ex,10],depthMin,height}];
test["traffic ratios",21018/6760>3109/1000 && 21018/6760<311/100 &&
 6777/6760<10026/10000 && 2816*2*2==11*1024 && 5120==4096*5/4];
test["one-token table state factors",2^15<44726<64998<=64999<2^16&&6*2*512*32/16==12288];
test["GPU history byte counts",511 {6*2*512*4,6*512*4,2}=={12558336,6279168,1022}];
Print["DONE ",ncheck," recurrence, algebra and resource checks"];
Exit[0];
