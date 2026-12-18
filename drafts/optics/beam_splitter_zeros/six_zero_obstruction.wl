(* Four photons in the fixed input port, a,b nonnegative integer outputs,
   a+b >= 4, real dimensionless 0<T<1, r=T/(1-T). Test the case where
   r and its other algebraic conjugate s are roots of t^2-u t+v, with
   rational u,v, positive r,s, and nonzero discriminant. Reductions
   over finite fields use the same symbols for the residue classes. *)
ClearAll["Global`*"];
assert[name_, test_] := If[TrueQ[test], Print["PASS  ",name],
  Print["FAIL  ",name,": ",ToString[test,InputForm]]; Exit[1]];
vanishes[expr_] := Numerator[Together[expr]] === 0;
fall[y_, k_Integer] := Product[y-i,{i,0,k-1}];
f[aa_,bb_,tt_] := Sum[Binomial[4,i]fall[aa,i]fall[bb,4-i]tt^i(-1)^(4-i),{i,0,4}];
q=t^2-u t+v; delta=u^2-4v;
{f0,f1}=CoefficientList[PolynomialRemainder[f[a,b,t],q,t],t];
base=a^4(a-1)^3(a-2)^2(a-3);
raw=Resultant[f0,f1,b];
h=PolynomialQuotient[raw,base,a];
Print["Wolfram kernel  ",$Version];
assert["universal projection factors",PolynomialRemainder[raw,base,a]===0];
assert["monic after division by discriminant^6",Exponent[h,a]===6 &&
  vanishes[Coefficient[h,a,6]-delta^6]];
x0=u(u+2)/delta; y0=u(u+2v)/delta; z0=-(u+2)(u+2v)/delta;
assert["three trace coordinates sum to one",vanishes[x0+y0+z0-1]];
assert["first elementary symmetric function",vanishes[Coefficient[h,a,5]+delta^6(2+12x0)]];
assert["second elementary symmetric function",
  vanishes[Coefficient[h,a,4]-delta^6(51x0^2+30x0-1-5x0(x0-1)^2/(y0 z0))]];
assert["swap output coordinates",vanishes[f[a,b,t]-t^4 f[b,a,1/t]]];
assert["third barycentric coordinate",vanishes[f[a,b,t]-f[a,3-a-b,-1-t]]];
swap={u->u/v,v->1/v};
third={u->-(2+u)/(1+u+v),v->1/(1+u+v)};
assert["coordinate permutations act on trace variables",
  And@@(vanishes /@ Join[({x0,y0,z0}/.swap)-{y0,x0,z0},({x0,y0,z0}/.third)-{z0,x0,y0}])];
assert["three normalized squares",And@@(vanishes /@
  {-x0 y0/z0-u^2/delta,-x0 z0/y0-(u+2)^2/delta,-y0 z0/x0-(u+2v)^2/delta})];

(* H mod p has all six roots in F_p, with multiplicities allowed,
   iff it divides (a^p-a)^6. The leading coefficient of h is a unit. *)
splits[uu_,vv_,p_] := Module[{hMod=PolynomialMod[h/.{u->uu,v->vv},p]},
  Exponent[hMod,a]===6 && PolynomialRemainder[(a^p-a)^6,hMod,a,Modulus->p]===0];
expected={{7,21,{{6,3}}},{13,78,{}},{47,1081,{{46,7},{46,20},{46,39},{46,44}}}};
Do[
 {p,number,survivors}=row;
 params=Select[Tuples[Range[0,p-1],2],JacobiSymbol[#[[1]]^2-4#[[2]],p]===-1&];
 one=Select[params,splits[#[[1]],#[[2]],p]&];
 both=Select[one,MemberQ[one,Mod[{#[[1]],1} PowerMod[#[[2]],-1,p],p]]&];
 Print["p=",p,"   irreducibles=",Length[params],"   first projection=",ToString[one,InputForm],
   "   both=",ToString[both,InputForm]];
 assert["all residue classes accounted for",Length[params]===number && one===survivors && both==={}],
 {row,expected}];
witnesses={{2,13},{3,7},{5,13},{6,13},{10,47},{15,13},{30,47}};
assert["each squarefree part has an inert good-reduction witness",
  And@@(Last[#]>5&&JacobiSymbol@@#===-1& /@ witnesses)];
