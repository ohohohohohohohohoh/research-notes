(* Two-step scalar input circuit witnesses. Real variables; analytic sigmoid and tanh.
   Width r>=1, zero initial states. No exposed activation parameters except scalar
   constant input wires. State is the standard mathematical one in these witnesses.
   All gate count costs below are scalar, not GPU instructions. *)
Print[$Version];n=0;
ok[tag_,expr_]:=(n++;If[TrueQ[expr],Print["PASS ",tag],Print["FAIL ",tag," -> ",expr];Exit[1]]);
sig[x_]:=1/(1+Exp[-x]);
ass=Element[{x,y,wx,hj,hi,p,z,u,v,L,a,b,c,d},Reals];
test[tag_,expr_]:=ok[tag,FullSimplify[expr,ass]];
Print["A. Recurrent matrix gradients with one scalar observation"];
(* At the zero-matrix tanh witness, the response derivative is sech^2(wx) h_j. *)
test["RNN derivative", (D[Tanh[wx+p hj],p]/.p->0)==Sech[wx]^2 hj];
(* GRU: baseline Z=R=0, U=L I. hi,hj are previous hidden states.
   A perturbation in column j, row i, of U or Z. A perturbation R_ij
   enters the reset i-value, and only the i-th output at U=L I. *)
z=sig[zp hj];
cont=Tanh[wx+L sig[rp hj] hi+up hj/2];
expr=hi+z(cont-hi);
base={zp->0,up->0,rp->0};
d0={D[expr,zp],D[expr,up],D[expr,rp]}/.base;
d0=FullSimplify[d0,ass];
test["GRU exact U,Z,R sensitivities including L factor",d0=={
 (Tanh[wx+L hi/2]-hi)hj/4,Sech[wx+L hi/2]^2 hj/4,L Sech[wx+L hi/2]^2 hi hj/8}];
ggrad={d0[[1]]/.L->0,d0[[2]]/.L->0,Limit[d0[[3]]/L,L->0]};
test["GRU limiting columns",ggrad=={(Tanh[wx]-hi)hj/4,Sech[wx]^2 hj/4,Sech[wx]^2 hi hj/8}];
test["GRU odd in second input",(ggrad-(ggrad/.wx->-wx))/2=={hj Tanh[wx]/4,0,0}];
test["GRU remaining odd in first input",((ggrad-(ggrad/.{hi->-hi,hj->-hj}))/2)[[2;;3]]==
  {Sech[wx]^2 hj/4,0}];
(* LSTM. Initial c=h=0 before first timestep, then c_i=c, h_j=hj.
   Baseline U_f=U_i=U_g=U_o=0. q=wx=w_i y at the candidate. *)
cc=sig[fp hj] c+sig[ip hj] Tanh[wx+gp hj];
hh=sig[op hj] Tanh[cc];
lst=Table[D[hh,g0],{g0,{fp,ip,gp,op}}]/.{fp->0,ip->0,gp->0,op->0};
ct=(c+Tanh[wx])/2;
test["LSTM four matrix derivatives",lst==hj {c Sech[ct]^2/8,Tanh[wx] Sech[ct]^2/8,
 Sech[wx]^2 Sech[ct]^2/4,Tanh[ct]/4}];
test["LSTM rewrite on the scalar probe",1-Tanh[wx]^2==Sech[wx]^2];
family=Sech[(c+y)/2]^2(a+b y+d(1-y^2))+v Tanh[(c+y)/2];
ok["opposite infinities eliminate constant",
  {Limit[family,y->Infinity,Assumptions->Element[{a,b,c,d,v},Reals]],Limit[family,y->-Infinity,Assumptions->Element[{a,b,c,d,v},Reals]]}=={v,-v}];
ok["coefficient extraction",
 Solve[Thread[CoefficientList[a+b y+d(1-y^2),y]==0],{a,b,d}]=={{a->0,b->0,d->0}}];
test["analytic tail variable",Tanh[wx]==(1-Exp[-2wx])/(1+Exp[-2wx])];
dTail={D[(1-u)/(1+u),u],D[4u/(1+u)^2,u],D[Tanh[(1-u)/(2(1+u))]/2,u]}/.u->0;
Print["tail coefficients ",dTail];
test["distinct exponential tails",dTail=={-2,4,-Sech[1/2]^2/2}];
Print["B. First and second step gate counts and scalar readout"];
(* Affine current input: two gates per gate row. Second-step recurrent
   contribution: r multiplies, r-1 additions, and one addition to the affine term.
   A tanh, a sigmoid, or a single scalar arithmetic operation each count as one gate. *)
upper={(2+1)r+(2+1)r+2r^2+r-1,
       (4+2+1)r+(6+3+1+3)r+6r^2+r-1,
       (6+3+3)r+(8+4+5)r+8r^2+r-1};
lower={r^2+1,3 r^2+1,4 r^2+1};
ok["scalar gate totals",Expand/@upper=={2r^2+7r-1,6r^2+21r-1,8r^2+30r-1}];
rr=MapThread[Divide,{upper,lower}];
ok["asymptotic ratio",Limit[rr,r->Infinity]=={2,2,2}];
ok["width 256 illustrative bound",Max[rr/.r->256]<203/100];
Print["r=256 lower, upper, ratios ",{lower/.r->256,upper/.r->256,N[rr/.r->256,9]}];
Print["DONE ",n," circuit checks"];
Exit[0];
