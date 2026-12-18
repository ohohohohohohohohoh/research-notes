(* k>=3 independent single photons in pure internal states. Any number of
   internal dimensions allowed. Lower-order equality means identical reduced
   external density matrices for every proper input subset. Only the external
   slots may be measured. Objective is total variation for one shot, two
   prespecified states, equal priors. Radians. All variables real apart
   from the Gram entries and Fourier characters. No noise or postselection. *)
Print[$Version];cnt=0;
test[tag_,v_]:=If[TrueQ[v],cnt++;Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]];
test["cyclic overlap difference",FullSimplify[
 ComplexExpand[Exp[I(u+v)]-Exp[I(u-v)]-2I Exp[I u]Sin[v]]==0,Element[{u,v},Reals]]];
test["mass of one Fourier sector",FullSimplify[(k-1)!/(k!) == 1/k,Element[k,Integers]&&k>2]];
test["sector real part",FullSimplify[ComplexExpand[Re[I Exp[I u] Exp[I b]]]==-Sin[u+b],Element[{u,b},Reals]]];
(* d=k/GCD[k,2], spacing h=Pi/d modulo Pi. Sum on [0,h] telescopes. *)
test["sine sum telescope",TrigExpand[2Sin[h/2]Sin[v]-(Cos[v-h/2]-Cos[v+h/2])]===0||
 FullSimplify[2Sin[h/2]Sin[v]==Cos[v-h/2]-Cos[v+h/2]]];
test["last term of telescope",FullSimplify[Cos[u-h/2]-Cos[u-h/2+Pi]==2Cos[u-h/2]]];
test["uniform weights optimal for fixed sum by log concavity",FullSimplify[D[Log[t],{t,2}]<0,t>0]];
test["worse endpoint angle",FullSimplify[Max[Abs[u+t],Abs[u-t]]==u+t,u>=0&&t>=0]];
test["ring eigenphase chord",FullSimplify[ComplexExpand[Exp[I y]+Exp[-I y]]==2Cos[y],Element[y,Reals]]];
test["positive PSD denominator",FullSimplify[Cos[y]>0,0<=y<=Pi/3]];
(* Differentiate the real logarithm, ignoring constants on the interior.
   w=(Pi-u-v)/k, 0<=u<=Pi/(2d), 0<v<Pi-u. *)
w=(Pi-u-v)/k;
lg=Log[Sin[v]]-k Log[Cos[w]]+Log[Cos[h/2-u]];
test["half-gap derivative",FullSimplify[D[lg,v]==Cot[v]-Tan[w]]];
test["strict crossing of the derivative",FullSimplify[D[Pi/2-v-w,v]<0,k>=3]];
b=(Pi/2-u)/(k-1);vo=Pi/2-b;
test["optimal gap",FullSimplify[(w/.v->vo)==b&&Sin[vo]==Cos[b],k>2]];
test["feasible optimum",FullSimplify[0<vo<=Pi-u&&0<=b<Pi/2,k>=3&&0<=u<=Pi/4]];
test["optimized angle derivative",FullSimplify[D[(1-k)Log[Cos[b]]+Log[Cos[h/2-u]],u]==Tan[h/2-u]-Tan[b]]];
test["odd case strictly decreasing",FullSimplify[Pi/(2k)-u-b<0,k>=3&&u>=0]];
test["even case one sign change",FullSimplify[Pi/k-u-b==(k-2)/(k-1)(Pi/(2k)-u),k>=4]];
test["even value of b",FullSimplify[(b/.u->Pi/(2k))==Pi/(2k),k>=4]];
test["even sector factor",FullSimplify[Cos[t]/(k/2 Sin[2t])==1/(k Sin[t]),0<t<Pi/2&&k>2]];
test["odd sector factor",FullSimplify[Cos[t]/(k Sin[t])==Cot[t]/k,0<t<Pi/2&&k>2]];
beta0[q_]:=If[OddQ[q],Pi/(2(q-1)),Pi/(2q)];
avg[q_]:=If[OddQ[q],0,Pi/(2q)];
opt[q_]:=2^(1-q)Sec[beta0[q]]^(q-1)If[OddQ[q],Cot[Pi/(2q)],Csc[Pi/(2q)]]/q;
pars[q_]:=With[{z=avg[q],c=beta0[q]}, {1/(2Cos[c]),Mod[(q+1)Pi+z+Pi/2-c,2Pi],Mod[(q+1)Pi+z-Pi/2+c,2Pi]}];
dist[q_,s_,p_]:=Table[(1+2s^q Cos[p+2Pi j/q])/q,{j,0,q-1}];
val[q_]:=With[{pp=pars[q]},Total[Abs[dist[q,pp[[1]],pp[[2]]]-dist[q,pp[[1]],pp[[3]]]]]/2];
test["three-port maximum",FullSimplify[opt[3]==Sqrt[3]/6&&val[3]==opt[3]]];
test["four-port maximum",FullSimplify[opt[4]==(Sqrt[2]-1)/4&&val[4]==opt[4]]];
test["six-port maximum",FullSimplify[val[6]==opt[6]]];
test["three-port comparison",FullSimplify[Total[Abs[dist[3,1/2,0]-dist[3,1/2,Pi]]]/2==1/6]];
test["three-port quadrature invisible to 111",FullSimplify[(5+2 Cos[Pi/4])/36==(5+2 Cos[-Pi/4])/36&&
   (2-3/2+4Cos[Pi/4]/(Sqrt[2])^3)/9==1/6]];
test["all-optimum success",FullSimplify[(1+opt[3])/2==1/2+Sqrt[3]/12]];
Print["{k,r,phi+,phi-,TV,success}, radians ",N[Table[Join[{q},pars[q],{opt[q],(1+opt[q])/2}],{q,3,10}],10]];
Print["DONE ",cnt," optimal phase checks"];Exit[0];
