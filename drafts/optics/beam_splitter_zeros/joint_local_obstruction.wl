(* Four photons, 0<T<1 irrational, a,b nonnegative integers and a+b>=4.
   r=T/(1-T); At^2-Bt+C primitive of discriminant 21. The local tests
   allow a,b in Z_p and ignore the ten universal points. No photon cutoff. *)
ClearAll["Global`*"];
check[name_,q_]:=If[TrueQ[q],Print["PASS  ",name],Print["FAIL  ",name];Exit[1]];
zero[q_]:=Expand[Numerator[Together[q]]]===0;
fall[y_,i_]:=Product[y-k,{k,0,i-1}];
f=Sum[Binomial[4,i]fall[a,i]fall[b,4-i]t^i(-1)^(4-i),{i,0,4}];
{f0,f1}=CoefficientList[PolynomialRemainder[f,t^2-u t+v,t],t];
base=a^4(a-1)^3(a-2)^2(a-3);
raw=Resultant[f0,f1,b]; h=PolynomialQuotient[raw,base,a];
check["residual projection",zero[raw-base h] && zero[Coefficient[h,a,6]-(u^2-4v)^6]];
g=Expand[(h/.{u->x w,v->x})/x^4];
check["first chart before blowup",PolynomialMod[(g/.x->0)-3(1+w)(a+5w),7]===0];
blown=Expand[(g/.{x->7s,w->-1+7k})/7];
L=PolynomialMod[blown,7];
check["exceptional quartic",PolynomialMod[L-2(a+2)(3+a+5k+s(a^3+2a^2+4a)),7]===0];
check["sextic leading valuation",zero[Coefficient[blown,a,6]-7s^2(7s(-1+7k)^2-4)^6]];
count[q_,p_]:=Total[Cases[Rest[FactorList[q,Modulus->p]],{g0_,m_}/;Exponent[g0,a]==1:>m]];
survive=Select[Tuples[{{1,2,4},Range[0,6]}],count[L/.{s->#[[1]],k->#[[2]]},7]>=3&];
check["all 21 mod-49 cases",survive==={{1,0},{2,2},{2,5},{4,0},{4,2},{4,5}}];
Print["surviving (s mod 7,w mod 49): ",({First[#],Mod[-1+7Last[#],49]}&/@survive)];
q13=PolynomialMod[h/.{u->0,v->5},13];
check["13-adic cubic",PolynomialMod[q13-12a(a+6)(a+12)(a^3+6a^2+3),13]===0 &&
  IrreduciblePolynomialQ[a^3+6a^2+3,Modulus->13]];
orbit=FixedPoint[Union[#,Function[z,Mod[{-2-z[[1]],1+Total[z]},13]]/@#,
  Function[z,Mod[{z[[1]],1}PowerMod[z[[2]],-1,13],13]]/@#]&,{{0,5}}];
check["six surviving projective charts at 13",orbit==={{0,5},{0,8},{4,11},{7,3},{11,6},{11,9}}];
(* Reciprocal settings, simultaneously solving the two amplitude equations. *)
trans=Cancel[(1-y)^4(f/.{a->(n+d)/2,b->(n-d)/2,t->(1+y)/(1-y)})];
{even,odd}=CoefficientList[PolynomialRemainder[trans,y^2-w,y],y];
diag=3+(18-6n)w+(n^2-4n+3)w^2;
off=3+(20-6n)w+(2n^2-12n+17)w^2;
ds=3n-2-(n-1)(n-2)w;
check["joint reciprocal identities",zero[(even/.d->0)-n(n-2)diag] &&
  zero[odd-4d(n-3)(d^2-ds)] &&
  zero[PolynomialRemainder[even,d^2-ds,d]+2(n-1)(n-2)off]];
q0=w^2-6w+6;q1=2w^2-4w+3;
ell=(3+7w-5w^2-3w k)/(2w); nOff=(3+6w+k)/(2w);
check["radicals for the joint points",zero[Discriminant[diag,n]-4w^2 q0] &&
 zero[Discriminant[off,n]-4w^2 q1] &&
 zero[PolynomialRemainder[Numerator[Together[(ds/.n->nOff)-ell]],k^2-q1,k]] &&
 zero[PolynomialRemainder[Numerator[Together[off/.n->nOff]],k^2-q1,k]]];
check["branch divisors of the cover",Resultant[q0,q1,w]===33 &&
 Discriminant[q0,w]===12 && Discriminant[q1,w]===-8 &&
 zero[PolynomialRemainder[Expand[4w^2 ell(ell/.k->-k)],k^2-q1,k]-
    (1+w)(9+33w-41w^2+7w^3)]];
generic=h/.{u->6,v->1};
check["generic residual a coordinates separate and avoid the base",Discriminant[generic,a]!=0 &&
 And@@Table[(generic/.a->i)!=0,{i,0,3}]];
(* The reference form is X^2-5XY+Y^2. A matrix [[1,j],[k,1+j k]]
   gives the forms used for all exceptional primes and the CRT attempt. *)
form[j_,k_]:=With[{p=(X+j Y)^2-5(X+j Y)(k X+(1+j k)Y)+(k X+(1+j k)Y)^2},
 {Coefficient[p,X,2],-Coefficient[Coefficient[p,X,1],Y,1],Coefficient[p,Y,2]}];
proj[{aa_,bb_,cc_}]:=Expand[aa^12(h/.{u->bb/aa,v->cc/aa})];
(* One root in r+m Z_p follows when the primitive polynomial in z for
   a=r+m z reduces to a linear polynomial with unit leading coefficient. *)
disk[q_,{r_,m_},p_]:=Module[{sub=Expand[q/.a->r+m z],content},
 content=GCD@@CoefficientList[sub,z]; Exponent[PolynomialMod[Expand[sub/content],p],z]===1];
cert[p_,q_,balls_]:=Module[{hh=proj[q]},CoprimeQ[First[q],p] &&
 q[[2]]^2-4q[[1]]q[[3]]==21 && Discriminant[hh,a]!=0 &&
 And@@Table[(hh/.a->i)!=0,{i,0,3}] &&
 And@@(disk[hh,#,p]&/@balls) && And@@(Function[pair,With[{l=First[pair],r=Last[pair]},
   Mod[First[l]-First[r],Min[Last[l],Last[r]]]!=0]]/@Subsets[balls,{2}])];
rows={{2,-6,5,{{62,128},{126,128},{1,4}}},
 {3,-3,6,{{0,3},{1,9},{7,9}}},{5,-7,5,{{2,5},{3,25},{23,25}}},
 {7,-16,-10,{{0,7},{2,7},{3,7},{5,7}}},{13,-6,6,{{0,13},{1,13},{7,13}}}};
check["joint p-adic points at the five exceptional primes",
 And@@(cert[#[[1]],form[#[[2]],#[[3]]],#[[4]]]&/@rows)];
candidate=form[-659262,-361875]; Print["CRT form: ",candidate];
table={{2,{{126,256},{254,256},{1,4},{59,128},{123,128},{7,8}}},
 {3,{{0,3},{1,9},{7,9},{2,3}}},{5,{{2,5},{8,25},{18,25},{4,25},{9,25},{24,25}}},
 {7,{{0,7},{2,7},{3,7},{5,7}}},{13,{{0,13},{1,13},{7,13}}}};
check["CRT attempt at 2,3,5,7,13",And@@(cert[First[#],candidate,Last[#]]&/@table)];
(* In the moved chart the roots of f0 in b are simple modulo seven.
   Identify the correct b residue for each lifted a by testing both
   simultaneous equations. Return to the original ordering afterward. *)
modrat[q_,m_]:=Mod[Numerator[q] PowerMod[Denominator[q],-1,m],m];
lift7[q_,sym_,r_]:=Fold[Function[{old,m},First@Select[old+m Range[0,6],
  modrat[q/.sym->#,7m]==0&]],r,7^Range[1,10]];
moved={candidate[[1]],-2candidate[[1]]-candidate[[2]],Total[candidate]};
hh=proj[moved];hh=Expand[hh/(GCD@@CoefficientList[hh,a])];
ff={f0,f1}/.{u->moved[[2]]/moved[[1]],v->moved[[3]]/moved[[1]]};
paired=Table[Module[{ar=lift7[hh,a,ar0],options,bs},
   options=Table[lift7[First[ff]/.a->ar,b,br],{br,0,3}];
   bs=Select[options,modrat[Last[ff]/.{a->ar,b->#},7^11]==0&];
   {ar0,Mod[3-ar0-#,7],Mod[#,7]}&/@bs],{ar0,{0,2,3,5}}];
check["matched original (a,b,c) reductions at seven",
 Flatten[paired,1]==={{0,1,2},{2,6,2},{3,5,2},{5,5,0}}];
check["global rejection of CRT attempt and reference for Chebotarev",
 And@@(Function[qq,With[{pp=PolynomialMod[proj[qq],47]},
   Exponent[pp,a]==6 && IrreduciblePolynomialQ[pp,Modulus->47]]]/@{candidate,{1,7,7}})];
check["all six real pairs are in the strict physical inequalities",
 And@@(CountRoots[proj[#],{a,4,Infinity}]==6&/@{candidate,Reverse[candidate]})];
(* Real limit: both factors are simple Hermite equations. *)
herm[z_]:=z^4-6z^2+3;
check["positive real scaling limit",And@@Table[zero[
 Limit[Expand[e^4(f/.{a->alpha/e^2,b->rho alpha/e^2-beta/e,t->rho+sgn e})],e->0]-
 ((beta+sgn alpha)^4-6(beta+sgn alpha)^2 rho(rho+1)alpha+3(rho(rho+1)alpha)^2)],
 {sgn,{-1,1}}] && Discriminant[herm[z],z]!=0];
Print["All symbolic and disk checks passed."];
