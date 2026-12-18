(* Wolfram Language. Length unit fixed. x,s,R,h are real lengths, k and
   delta are inverse lengths, epsilon is a phase in radians. Other shapes
   below are dimensionless. All inequalities use exact real arithmetic. *)
ClearAll["Global`*"];
results = <||>;
check[label_, value_] := (AssociateTo[results, label -> value]; Print[label, " = ", value]);
Print["Wolfram ", $Version];
check["intersection of two lifted closed arcs",
 Resolve[ForAll[{a,b,z}, Implies[a>=0 && b>=0,
   Equivalent[Exists[u,-a<=u<=a && z-b<=u<=z+b],-a-b<=z<=a+b]]],Reals]];
check["worst pair is at right endpoint",
 Resolve[ForAll[{s,r,t,e,v},Implies[0<=s<=r && v>=0 && e>=0 && 0<=t<=r-s,
   2e+v(2t+s)<=2e+v(2r-s)]],Reals]];
check["radius of a real interval",
 Resolve[ForAll[{a,b,h},Implies[a<=b && h>=0,
  Equivalent[Exists[c,c-h<=a && b<=c+h],b-a<=2h]]],Reals]];
check["projection of three-coordinate cube",
 Resolve[ForAll[{u,v},Equivalent[Exists[w,-1<=w<=1 &&
   -1<=u-w<=1 && -1<=v-w<=1],Max[Abs[u],Abs[v],Abs[u-v]]<=2]],Reals]];
check["taper integral",FullSimplify[Integrate[(1-l t)^d,{t,0,1},
 Assumptions->d>=1 && Element[d,Integers] && 0<l<1] ==
 (1-(1-l)^(d+1))/(l(d+1)),d>=1 && Element[d,Integers] && 0<l<1]];
check["hexagon volume factor and signed basis determinant",
 Integrate[(1-l t),{t,0,1}]==1-l/2 &&
 FullSimplify[Det[{{1/2,1-l/2},{-1/2,1-l/2}}]==1-l/2]];
check["three-channel volume bound and staggered basis",
 Integrate[(1-t/2)^2,{t,0,1}]==7/12 &&
 Det[{{1,1/3,2/3},{0,5/3,5/6},{0,5/6,5/3}}]==25/12];
norm2[u_,v_]:=Max[Abs[2u+v],Abs[u+2v],Abs[u-v]]/2;
check["all short hexagonal vectors have a nonzero layer offset",
 Resolve[ForAll[{u,v},Implies[(u!=0 || v!=0) && norm2[u,v]<3/2,
     norm2[u,v]==1 && Mod[u+2v,3]!=0]],Integers]];
check["three-channel bracket",3/25 < 1/7 && 1/(4 (25/12))==3/25 &&
  1/(4 (3 7/12))==1/7];
check["two-channel common additive limiting period",
 FullSimplify[hh+(2Pi-2eta)/(eta/hh)==hh(2Pi-eta)/eta,
  hh>0 && 0<eta<Pi]];
check["synthetic frequency intervals join",
 FullSimplify[1/w==(3tau)/(3tau w),
  tau>0 && w>0]];
check["transverse contraction along each component",
 Resolve[ForAll[{r,u,v}, Implies[0<r<=1 && -1<=u<=1 && -1<=v<=1,
   With[{c=(1+r)/2}, Abs[c v-(1-c) u]<=1 &&
      c v-(1-c) u-r u==c(v-u)]]],Reals]];
check["unique three-channel optimal limiting direction",
 Resolve[ForAll[{k,a,b,c},Implies[0<a<=b<=k && a<=c<=k && k>a,
   (k+b)(k+c)/(4k)>= (k+a)^2/(4k)>a]],Reals]];
check["three-channel admissible family range gap",
 FullSimplify[1<(4 ((901-61 Sqrt[61])/216)/7)^(1/3)<104/100]];
check["exact wavelength-to-angular-wavenumber error endpoints",
 FullSimplify[{
    2Pi/(length+tol)-2Pi/length,
    2Pi/(length-tol)-2Pi/length} ==
   {-2Pi tol/(length(length+tol)),2Pi tol/(length(length-tol))},
   length>tol>=0]];
If[!AllTrue[Values[results], TrueQ],Exit[1]];
