(* hbar=1, Gaussian planar coordinates have variance 1 per real component.
   a,b,c,d are complex cubic coefficients; w is independent of z in the
   polarization calculation. Radius and perturbation parameters are real. *)
fail={}; passed=0;
ck[name_,val_]:=If[TrueQ[val],passed++;Print["PASS ",name],AppendTo[fail,name];Print["FAIL ",name," ",val]];
Print[$Version];
p[z_]:=a+b z+c z^2+d z^3;
ck["midpoint coefficients",Expand[p[z+v]p[z-v]-(p[z]^2+
  (2a c-b^2+(6a d-2b c)z-2c^2 z^2-4c d z^3-3d^2 z^4)v^2+
  (c^2-2b d+2c d z+3d^2 z^2)v^4-d^2 v^6)]===0];
ck["all polarized Fock entries",And@@Flatten[Table[Expand[
  Sum[(-1)^k D[z^j,{z,k}] D[w^i,{w,k}]/k!,{k,0,3}]-
   z^(j-i)Sum[(-1)^k k! Binomial[i,k]Binomial[j,k](z w)^(i-k),{k,0,i}]]===0,
   {i,0,3},{j,i,3}]]];
ck["radial moment tails",FullSimplify[
 Table[Integrate[r^(2k+1)Exp[-r^2/2],{r,10,Infinity}],{k,0,3}]==
   Exp[-50]{1,102,10408,1062448}]];
ck["polar degree-six coordinates",And@@Flatten[Table[
 Expand[Sum[Binomial[6,j]x^j(1-x)^(6-j)Sum[Binomial[j,k]Binomial[pow,k]/Binomial[6,k]*
 l^(pow-k)h^k,{k,0,Min[j,pow]}],{j,0,6}]-(l+h x)^pow]===0,{pow,0,6}]] &&
 And@@Table[Expand[(1+I v)^(3+k)(1-I v)^(3-k)-
 (1+v^2)^(3-k)(1+I v)^(2k)]===0,{k,0,3}]];
ck["vacuum disk and Gaussian tail",Resolve[ForAll[x,0<x<=1/32,
  1/64>(11x/4)^2+6x^6 &&
  2(x^2+4x^4(1/(4x^2)+2)+9x^6(1/(16x^4)+1/x^2+8)+6x^6)<6x^2],Reals]];
ck["vacuum ratio with conservative mass bound",FullSimplify[
 D[x^(-6)Exp[-1/(8x^2)],x]>0,0<x<=1/32] &&
 FullSimplify[6144*32^6 Exp[-128]<1/100]];
ck["vacuum upper bound for midpoint denominator",Resolve[ForAll[x,0<=x<=1/32,
 (1+x^2+2x^4+6x^6)+(3x^2+8x^3+2x^4+8x^5+6x^6)+
  2(3x^4+2x^5+3x^6)+6x^6<4],Reals]];
sv=Exp[-1/2];r1=(4sv-2)/(Pi/2-1);
kn[n_]:=-(-1)^n Integrate[Exp[-u/2]LaguerreL[n,u],{u,0,1}]+sv(n-1)^2/n!-
 r1(Pi/4 Binomial[2n,n]/2^n-1);
ck["transverse Hessian and sixth-order sign",FullSimplify[kn[0]<-1/50 &&
  kn[3]<-29/100 && kn[4]<-59/100]];
(* q=t-e, v=s-e^2/2 in the rooted representation. *)
jet=Normal[Series[(1+(e+q)z+(e^2/2+v)z^2)Exp[-e z]-1,{z,0,3}]];
ck["removed displacement and first omitted jet",Expand[jet-(q z+
 (v-e q)z^2+(-e^3/6-e v+e^2 q/2)z^3)]===0];
phase[x_]:=1-I x-x^2/2+I x^3/6;
ck["Cartesian phase in the unit disk",Resolve[ForAll[x,-151/100<=x<=151/100,
  ComplexExpand[Abs[phase[x]]^2]<=1],Reals]];
ck["moment Cauchy weights",And@@Flatten[Table[
 Integrate[x^(k+j/2) Exp[-x],{x,0,Infinity}]/k! == Gamma[k+j/2+1]/k!,
  {k,0,4},{j,0,6}]] && FullSimplify[Sqrt[Pi]<1772454/10^6]];
h[u_]:=u^3-9u^2+18u-6;
l[u_]:=2u(u-3);
oddT=u-1+t l[u]k+t^2 h[u];
ck["odd perturbation sign off the crossing annulus",Resolve[ForAll[{u,t,k},
  0<t<=1/64 && -1<=k<=1, (0<=u<=9/10\[Implies]oddT<0)&&
    (11/10<=u && 2t u<=1\[Implies]oddT>0)],Reals]];
ck["odd crossing and disk constants",Resolve[ForAll[u,9/10<=u<=11/10,
  Abs[l[u]+4]+Abs[h[u]]/64<1/3],Reals] &&
  FullSimplify[-Integrate[h[u]Exp[-u/2],{u,0,1}]<14/100 &&
    Exp[-9/20]<64/100 && 14/100+32/100(8+2+2/9)+1/100<7/2]];
ck["odd numerator tail",FullSimplify[Integrate[((1+3t u)^2+6t^2)Exp[-u/2],
  {u,1/(2t),Infinity},Assumptions->t>0]==Exp[-1/(4t)](25/2+60t+156t^2),t>0] &&
  FullSimplify[D[Exp[-1/(4t)]/t^2,t]>0,0<t<=1/64] &&
  FullSimplify[14*64^2 Exp[-16]<1/100]];
ck["odd denominator gain",FullSimplify[Sqrt[Pi/2]/2 Integrate[
   r^6 Exp[-r^2/2],{r,0,8}]-6>57/10 && r1 57/10>7/2]];
Print["R1, K0, 6K3, 2K4/3: ",N[{r1,kn[0],6kn[3],2kn[4]/3},16]];
Print["sharp local sixth-order loss for R: ",N[-2kn[4]/(3(Pi/2-1)),16]];
Print["passed=",passed," failed=",Length[fail]];
If[fail==={},Exit[0],Exit[1]];
