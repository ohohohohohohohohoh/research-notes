(* Model and domains: 0<T<1, r=T/(1-T). Under the five-point
   hypothesis r is quadratic, with distinct positive conjugates and
   monic minimal polynomial t^2-u*t+v over Q. a,b >= 0 are integer
   outputs, a+b>=4. The sixth point in the residual intersection
   initially need not be physical, integral or distinct. All
   quantities are dimensionless. For the algebra below u,v can be
   indeterminates with u^2-4v != 0. *)
With[{dirs={DirectoryName[$InputFileName],Directory[],FileNameJoin[{Directory[],"beam_splitter_zeros"}]}},
  With[{source=SelectFirst[FileNameJoin[{#,"six_zero_obstruction.wl"}]& /@ dirs,FileExistsQ]},
    If[MissingQ[source] || Get[source]===$Failed,
      Print["Cannot load six_zero_obstruction.wl. Run from the directory containing both scripts."]; Exit[1]]]];
If[!ValueQ[h] || DownValues[assert]==={},Print["Missing resultant or assertion helper."]; Exit[1]];

(* h from the preceding computation is delta^6 times the monic
   residual sextic, after removing the ten universal points. *)
coef[j_]:=(-1)^j Coefficient[h,a,6-j];
lead=Coefficient[h,a,6];
assert["primitive cubic and quartic leading coefficients are coprime",GCD[115,2729]===1];

g3=360+284 s-146 s^2-115 s^3+96(4+5 s)p2-960 p3;
g4=78000+57280 s+9816 s^2-7968 s^3-2729 s^4+
   24(1220+868 s+233 s^2)p2+12096 p2^2-172800 p4;
symmetricRules={s->coef[1]/lead,p2->coef[2]/lead,p3->coef[3]/lead,p4->coef[4]/lead};
assert["cubic identity in the original parameters u,v",vanishes[g3/.symmetricRules]];
assert["quartic identity in the original parameters u,v",vanishes[g4/.symmetricRules]];

(* Recovery of the identities in a simpler set of rational coordinates.
   Let X=x, Y=y, Z=1-x-y and W=X(X-1)^2/(YZ). *)
zw=1-x-y; wfun=x(x-1)^2/(y zw);
paramRules={u->2 y/(x-1),v->y(y-1)/(x(x-1))};
g2x=51x^2+30x-1; g3x=99x^3+126x^2+15x-2;
g4x=369x^4+836x^3+330x^2+12x+1;
compact={2+12x,g2x-5wfun,g3x-(7+30x)wfun,
   g4x/4-(2+36x+59x^2)wfun+7wfun^2/4};
assert["rational-coordinate derivation of the four coefficients",And@@
  Table[vanishes[(coef[j]/lead/.paramRules)-compact[[j]]],{j,1,4}]];

(* k_j are the elementary symmetric functions of any five integral
   projected coordinates (repetitions allowed). The last coordinate
   is s-k1. The resulting polynomials in s retain constant leading terms. *)
affineRules={p2->k2+(s-k1)k1,p3->k3+(s-k1)k2,p4->k4+(s-k1)k3};
assert["degree three after selecting five roots",With[{g=Expand[g3/.affineRules]},
  Exponent[g,s]===3 && Coefficient[g,s,3]===-115]];
assert["degree four after selecting five roots",With[{g=Expand[g4/.affineRules]},
  Exponent[g,s]===4 && Coefficient[g,s,4]===-2729]];
Print["Remaining projection root has rational denominator dividing gcd(115,2729) = 1."];

assert["three distinct conjugates span all degree-five leading forms",
 Module[{forms,mat,ratio,zz},
  forms=Flatten[Table[{(tt zz-1)^4,zz(tt zz-1)^4},{tt,{r1,r2,r3}}]];
  mat=Table[Coefficient[forms[[j]],zz,i],{i,0,5},{j,6}];
  ratio=Cancel[Det[mat]/((r1-r2)(r1-r3)(r2-r3))^4];
  IntegerQ[ratio] && ratio!=0]];
assert["two dark outputs for the stated transmissions",
 And@@Flatten[Table[RootReduce[f[aa,8-aa,tr/(1-tr)]]===0,
    {tr,{(1-1/Sqrt[7])/2,(1+1/Sqrt[7])/2}},{aa,{2,6}}]]];
