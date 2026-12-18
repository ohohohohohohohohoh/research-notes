(* Four indistinguishable photons, a,b nonnegative integers, a+b >= 4,
   0<T<1 irrational and r=T/(1-T). All variables are dimensionless.
   A t^2-B t+C is primitive; u=B/A, v=C/A. For local computations
   u,v are transformed by integral barycentric coordinate permutations.
   x,w,i,j below are formal indeterminates on the specified p-adic balls. *)
ClearAll["Global`*"];
check[name_, test_] := If[TrueQ[test], Print["PASS  ",name], Print["FAIL  ",name]; Exit[1]];
fall[x_, n_] := Product[x-i,{i,0,n-1}];
amp = Sum[Binomial[4,i] fall[a,i] fall[b,4-i] (-1)^(4-i) t^i,{i,0,4}];
{f0,f1}=CoefficientList[PolynomialRemainder[amp,t^2-u t+v,t],t];
raw=Resultant[f0,f1,b]; base=a^4(a-1)^3(a-2)^2(a-3);
h=PolynomialQuotient[raw,base,a];
check["sextic with multiplicities",Expand[raw-base h]===0 &&
  Factor[Coefficient[h,a,6]]===(u^2-4v)^6];
zero[q_]:=Expand[Numerator[Together[q]]]===0;
check["coordinate permutations",zero[amp-t^4(amp/.{a->b,b->a,t->1/t})] &&
  zero[amp-(amp/.{b->3-a-b,t->-1-t})]];
check["ordinary double root",zero[(h/.v->u^2/4)-27u^6(u+2)^6/4]];
g1=Expand[(h/.{u->x w,v->x})/x^4];
g2=Expand[(h/.{u->x w,v->x^2 w})/(x^6 w^4)];
g3=Expand[(h/.{u->x,v->x^2 w})/x^6];
check["three integral charts",And@@(PolynomialQ[#,{a,x,w}]&/@{g1,g2,g3})];
check["first chart",zero[(g1/.x->0)-256(2a+3w)(14a+3w-4)]];
check["second chart",zero[(g2/.x->0)-1152(w-1)(w-2)]];
check["third chart constant",zero[(g3/.x->0)-1152(1-w)(1-2w)]];
check["third chart slope",zero[Coefficient[Coefficient[g3,a,1],x,1]+
   96(1-4w)(29-70w+32w^2)]];
check["third chart degree filtration",And@@Table[
   PolynomialQ[Expand[Coefficient[g3,a,k]/x^k],{w,x}],{k,1,6}]];
(* Ball substitutions are polynomial identities, so every unsampled higher
   p-adic digit is retained as a formal variable. An anchor is a coefficient
   of a^j that is a nonzero constant modulo p. *)
primitiveMod[q_,p_] := Module[{content=Apply[GCD,Last/@CoefficientRules[q,{a,i,j}]]},
   PolynomialMod[Expand[q/p^IntegerExponent[content,p]],p]];
cap[q_,p_,depth_:0] := Module[{r=primitiveMod[q,p],top,anchor},
  top=Exponent[r,a]; anchor=AnyTrue[CoefficientList[r,a],IntegerQ[#] && #!=0&];
  If[!anchor, Return[6]];
  If[top<=2 || depth==0,Return[top]];
  Min[top,Sum[cap[Expand[q/.a->d+p a],p,depth-1],{d,0,p-1}]]];
ball[q_,s_,t0_,m_] := Expand[q/.{x->s+m i,w->t0+m j}];
two1=Table[cap[ball[g1,s,t0,4],2],{s,{0,2}},{t0,0,3}];
two2=Table[cap[ball[g2,s,t0,4],2],{s,{0,2}},{t0,{0,2}}];
check["dyadic charts I and II",two1==={{2,0,2,0},{2,6,2,6}} && two2==={{0,6},{0,6}}];
(* In chart III for the unramified nonsplit class at 2, x is even and w
   odd. Cells with 64|x are covered by the symbolic slope above. *)
leaves=0; deep=0;
walk[s_,t0_,m_] := Which[
  cap[ball[g3,s,t0,m],2,2]<=2, leaves++; True,
  m>=64 && Mod[s,64]==0, deep++; True,
  m>=64, False,
  True, And@@Flatten[Table[walk[s+m l,t0+m k,2m],{l,0,1},{k,0,1}]]];
check["dyadic chart III for squareclass 5",walk[0,1,2] && leaves==48 && deep==4];
three2=Flatten[Table[cap[ball[g2,s,t0,9],3],{s,{0,3,6}},{t0,{0,3,6}}]];
three3=Flatten[Table[cap[ball[g3,s,t0,9],3],{s,{0,3,6}},{t0,{4,7}}]];
ordinary=h/.{u->x,v->w};
threeOrd=Flatten[Table[If[Mod[s^2-4t0,9]==0,cap[ball[ordinary,s,t0,9],3],Nothing],
  {s,{2,5,8}},{t0,{1,4,7}}]];
check["ternary high discriminant charts",Sort[three2]==={0,0,0,2,2,2,2,2,2} &&
   three3===ConstantArray[0,6] && threeOrd==={0,0,0}];
linearCount[q_,p_] := Total[Cases[Rest[FactorList[PolynomialMod[q,p],Modulus->p]],
   {g_,m_}/;Exponent[g,a]==1:>m]];
testPrime[p_] := Module[{params,n,rows},
  params=Select[Tuples[Range[0,p-1],2],JacobiSymbol[#[[1]]^2-4#[[2]],p]==-1&];
  n[s_,t0_] := linearCount[h/.{u->s,v->t0},p];
  rows=Function[z,With[{s=z[[1]],t0=z[[2]]},
    Min[n[s,t0],n[Mod[s PowerMod[t0,-1,p],p],PowerMod[t0,-1,p]],
       n[Mod[-(2+s)PowerMod[1+s+t0,-1,p],p],PowerMod[1+s+t0,-1,p]]]]]/@params;
  Print["p=",p,"  histogram (cap -> number of forms) ",Sort[Normal[Counts[rows]]],
    "  three-root forms ",Pick[params,rows,3]];
  {Length[params],Max[rows]}];
check["inert primes",testPrime[5]==={10,2} && testPrime[13]==={78,3}];
check["local obstruction is sharp at 13",
   PolynomialMod[(h/.{u->0,v->5})-12 a (a+6)(a+12)(a^3+6a^2+3),13]===0 &&
   IrreduciblePolynomialQ[a^3+6a^2+3,Modulus->13]];
check["fixed-field lower-bound witness",And@@Table[PolynomialRemainder[
   amp/.{a->z[[1]],b->z[[2]]},t^2-5t+1,t]===0,{z,{{3,5},{5,3}}}]];
Print["Certificate complete.  Dyadic terminal cells: ",{leaves,deep}];
