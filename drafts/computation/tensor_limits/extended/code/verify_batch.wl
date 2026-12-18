(* Exact straight-line gate counts in the real scalar model +,-,*,/,Exp.
   Inputs independent in a nonempty open set, nonzero denominators. Fixed mask,
   causal position i can see keys 1,...,i including self. All numerical gate
   costs here are scalar. d and h are positive integers. External Ax and
   rectangular exponent theorems are not proved by this script. *)
Print[$Version];checks=0;
check[tag_,value_]:=(checks++;If[TrueQ[value],Print["PASS ",tag],Print["FAIL ",tag," -> ",value];Exit[1]]);
Print["A. Read out softmax logit ratios and the score and value tensors."];
w={1,Exp[a],Exp[b],Exp[c]};
y=w.Array[v,4]/Total[w];
check["anchored probabilities",FullSimplify[Table[D[y,v[i]]/D[y,v[1]],{i,2,4}]==Rest[w],
 Element[{a,b,c},Reals]]];
(* Treat probabilities and logits separately. z_j=e^{g_j} relative to the anchor. *)
z={z1,z2,z3};probs=z/(1+Total[z]);
jj=Outer[D,probs,z].DiagonalMatrix[z];
check["softmax tangent matrix",And@@(Together[#]===0&/@Flatten[jj-DiagonalMatrix[probs]+Outer[Times,probs,probs]])];
check["invertible minor including the missing anchor weight",
 Together[Det[jj]-Times@@z/(1+Total[z])^4]===0];
p={p1,p2,p3};pv=1-Total[p];
check["explicit inverse of reduced tangent matrix",
 And@@(Together[#]===0&/@Flatten[(DiagonalMatrix[p]-Outer[Times,p,p]).
 (DiagonalMatrix[1/p]+ConstantArray[1/pv,{3,3}])-IdentityMatrix[3]])];
(* General binary gate mixed derivative at a base point. *)
g=ff[a+s a1+t a2+s t a12,b+s b1+t b2+s t b12];
mixed=D[g,s,t]/.{s->0,t->0};
target={a12,b12}.(D[ff[a,b],#]&/@{a,b})+{a1,b1}.Outer[D,(D[ff[a,b],#]&/@{a,b}),{a,b}].{a2,b2};
check["two rank-one terms per binary gate",Expand[mixed-target]===0];
(* Constant terms in an arbitrary base point do not affect the Q,K mixed score. *)
q=Array[q0,2];k=Array[k0,2];qa=Array[qa0,2];kb=Array[kb0,2];anchor=Array[ka0,2];
check["QK matrix multiplication slice",Expand[D[(q+s qa).(k+t kb-anchor),s,t]-qa.kb]===0];
vv=Array[vv0,2];dv=Array[dv0,2];p0=Array[pr0,2];dp=Array[dd,2];
check["PV matrix multiplication slice",Expand[D[(p0+s dp).(vv+t dv),s,t]-dp.dv]===0];
(* A structured three-term exponential sum after reading the self coefficient. *)
sl={x1,x2,x3};terms=Exp[sl u];
jets=Table[D[Total[terms],{u,j}],{j,0,2}];
van=Table[sl[[i]]^j,{j,0,2},{i,3}];
check["online derivative reconstruction",Simplify[jets==van.terms]&&
  Expand[Det[van]-(x2-x1)(x3-x1)(x3-x2)]===0];
Print["B. Exponents and finite gate counts"];
phi[x_,y_,z_]:=x+y+Max[0,(x+y)z-x y]^2/(4x y z);
check["flat regime",FullSimplify[phi[1,1,b]==2,0<b<=1/2]];
check["intermediate regime",FullSimplify[phi[1,1,b]==2+(2b-1)^2/(4b),1/2<b<=1]];
check["wide regime",FullSimplify[phi[b,1,1]==1+b+1/(4b),b>=1]];
check["two positive derivatives and boundaries",FullSimplify[D[2+(2b-1)^2/(4b),b]>0&&D[b+1+1/(4b),b]>0,b>1/2]&&
 phi[1,1,1/2]==2 && phi[1,1,1]==9/4];
ew=Table[phi[1,1,j],{j,{1/4,1/2,3/4,1}}];
check["phase exponents",ew=={2,2,25/12,9/4}];
check["direct exponent losses",{2+1/4,2+1/2,2+3/4,3}-ew=={1/4,1/2,2/3,3/4}];
(* Winograd schedule. Verify the full symbolic 2x2 product and every pair of
   matrix units without reordering left and right factors. *)
win[{{a_,b_},{c_,d_}},{{e_,f_},{g_,h_}}]:=Module[
 {s1,s2,s3,s4,t1,t2,t3,t4,p1,p2,p3,p4,p5,p6,p7,u2,u3,u4},
 s1=c+d;s2=s1-a;s3=a-c;s4=b-s2;
 t1=f-e;t2=h-t1;t3=h-f;t4=t2-g;
 p1=a e;p2=b g;p3=s4 h;p4=d t4;p5=s1 t1;p6=s2 t2;p7=s3 t3;
 u2=p1+p6;u3=u2+p7;u4=u2+p5;
 {{p1+p2,u4+p3},{u3-p4,u3+p5}}];
xmat=Array[xx,{2,2}];ymat=Array[yy,{2,2}];
check["Winograd seven products, fifteen additions",Expand[win[xmat,ymat]-xmat.ymat]==ConstantArray[0,{2,2}]];
basis=Partition[#,2]&/@IdentityMatrix[4];
check["Winograd ordered bilinear basis pairs",And@@Flatten[Table[win[xm,ym]==xm.ym,{xm,basis},{ym,basis}]]];
naive[b_]:=b^2(2b-1);
wcost[b_,r_]:=If[r==0,naive[b],7 wcost[b/2,r-1]+15(b/2)^2];
wt=Table[wcost[128,i],{i,0,7}];
Print["Winograd tile cost by recursion depth ",wt];
check["best whole levels for 128-square tiles",Min[wt]==wcost[128,4]];
(* Multiplications to scale Q once, causal dots, exp, weighted sum, denominator, quotients. *)
l=nn(nn+1)/2;
direct=nn h+(2h+2d+1)l-nn;
check["causal direct gate sum",Simplify[direct==nn h+Sum[(2h-1)i+i+(2i-1)d+(i-1)+d,{i,1,nn}],Element[nn,Integers]&&nn>0]];
n0=4096;b0=128;tiles=n0/b0;
full=direct/.{nn->n0,h->b0,d->b0};
expMin=n0(n0-1)/2;
tiled=full-2 Binomial[tiles,2](naive[b0]-Min[wt]);
check["gate order",expMin==8386560&&2expMin<tiled<full];
Print["causal exp lower, plain exp, total lower, tiled upper, plain total ",
 {expMin,n0(n0+1)/2,2 expMin,tiled,full}];
Print["plain / tiled, plain / lower, fraction saved, exp ratio ",
 N[{full/tiled,full/(2 expMin),1-tiled/full,(n0+1)/(n0-1)},11]];
(* Streaming when the derivative field also requires t exponentials. *)
clow=t(h+d)+2h+t;
cbase=h+(t+1)(2h+2d+1)-1;
pars={t->4096,h->128,d->128};
check["one-step refined gate bound",(clow/.pars)==1052928 && (cbase/.pars)==2101888 &&(cbase/clow/.pars)<2];
Print["online scalar gates lower and direct, ratio ",{clow/.pars,cbase/.pars,N[cbase/clow/.pars,11]}];
Print["C. Private routed FFN shape with variable input and weights"];
(* One constant input coordinate, gated by SiLU(1), and zero last row in U. *)
xt={{a,b,1},{c,d,1}};gate={{0,0},{0,0},{1,1}};up=Array[up0,{2,2}];
si[x_]:=x/(1+Exp[-x]);
check["gated expert embeds matrix multiplication",
 FullSimplify[Map[si,xt.gate,{2}] (xt.Join[up,{{0,0}}])==si[1] xt[[All,1;;2]].up]];
check["batch recursion solves to asymptotic rank bound",
 FullSimplify[(z^(m+1)q0+p (z^(m+1)-1)/(z-1))==z(z^m q0+p (z^m-1)/(z-1))+p,z>1&&Element[m,Integers]&&m>=1]];
Print["DONE ",checks," exact batch checks"];
Exit[0];
