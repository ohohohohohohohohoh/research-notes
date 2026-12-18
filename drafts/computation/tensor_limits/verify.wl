(* Run with wolframscript -file verify.wl in a fresh kernel.
   Real independent Q,K,V. t past items; include the next pair; no rereading.
   d,h,r,t positive integers. Memory counts real coordinates across a time cut.
   Scalar approximation: q,k in [-1,1], each value coordinate in [-1,1].
   Absolute per-coordinate worst-case error tol = 3/10000. t >= 15 for converse.
   Fixed binary wires. Table sizes u,v >= 2; private functions on a tree.
   Arithmetic example mod 2^b. All certificates exact except decimal display. *)
Print[$Version];
numTests = 0;
assert[name_, test_] := (numTests++;
   If[TrueQ[test],Print["PASS  ",name],Print["FAIL  ",name,"   ",test];Exit[1]]);
normInf[a_] := Max[Total /@ Abs[a]];
Print["I  Observability of attention"];
assert["separate mass and numerator",
  FullSimplify[1/((s+1)/(z+1)-s/(z+1))-1==z && (z+1) s/(z+1)==s,z>0 && Element[s,Reals]]];
(* Power sums for z_i = Exp[eta k_i], 0<z1<...<zm. *)
Do[vars=Array[w,m]; vm=Table[vars[[j]]^i,{i,m},{j,m}];
   ps=Total[Transpose[vm]];
   jac=Table[D[ps[[i]],vars[[j]]],{i,m},{j,m}];
   van=Times@@Flatten[Table[vars[[j]]-vars[[i]],{j,2,m},{i,1,j-1}]];
   assert["power sums and value Vandermonde m="<>ToString[m],
      Expand[Det[jac]-m! van]===0 && Expand[Det[vm]-(Times@@vars) van]===0],
   {m,1,5}];
cum=Sum[j,{j,1,r}]+(n-1-r) r;
assert["sum min(t,r) and KV",Simplify[cum==r(2n-1-r)/2 && Sum[j,{j,1,n-1}]==n(n-1)/2]];
Print["II  Five-feature kernel and uniform error"];
tol=3/10000; exUp=11/4;
assert["exp(1) geometric tail from 1/5!",Sum[1/j!,{j,0,4}]+(1/5!)/(1-1/6)<exUp];
roots=Table[Cos[(2j-1) Pi/10],{j,1,5}];
poly=Expand[Times@@(x-roots)];
assert["monic Chebyshev polynomial and zero root",FullSimplify[poly==ChebyshevT[5,x]/16 && roots[[3]]==0]];
(* Interpolating x^(l+5): coefficient identity for l=0..8.
   For general l the generating function proof is in the report. *)
den0=1-5 u^2/4+5 u^4/16;
assert["paired roots",FullSimplify[Times@@(1-u roots)==den0]];
assert["interpolation residuals for degrees 5..13",
   And@@Table[Expand[PolynomialQuotient[x^(5+j),ChebyshevT[5,x]/16,x]-
    SeriesCoefficient[1/((1-x u) den0),{u,0,j}]]===0,{j,0,8}]];
assert["all consecutive tail ratios for l>=2",
  FullSimplify[1/(2m+6)<=1/2 && ((m+3)/(m+1))^2/(2m+7)<=1/2,Element[m,Reals]&&m>=1]];
errKernel=(1/5!+1/6!+2*9/7!)/16^2;
delta=exUp errKernel; errSoft=2delta/(1-delta);
assert["positive weights and normalized error", 0<delta<1 && errSoft<tol];
Print["kernel, relative, normalized bounds = ", {errKernel,delta,errSoft},"  approx ",N[{errKernel,delta,errSoft},10]];
Print["III  Robust lower bound by a rational enclosure"];
nodes={-1,-7/10,0,7/10,1};
p16[y_]:=1+Sum[y^j/j!,{j,1,16}];
a0=Map[p16,Outer[Times,nodes,nodes],{2}];
p=Inverse[a0]; row0=Total[Transpose[a0]];
e17=exUp/17!; eta=5 e17 normInf[p];
assert["inverse residual and Neumann perturbation", p.a0==IdentityMatrix[5] && Min[Flatten[a0]]>0 && 0<eta<1];
(* n_i in {f,f+1}; f=Floor[t/5]>=3.
   Norm of D_n^(-1) A^(-1) D_(A n + 1) via a weighted inverse. *)
bound=Max[Abs[p].(4/3 (row0+5 e17)+1/3)]/(1-eta);
Print["||P||inf, defect, ||B^-1||inf bound, separation = ",N[{normInf[p],eta,bound,1/bound},12]];
assert["strict margin for t>=15",bound<3294 && 1/3300>tol && eta<16/10^12 && errSoft<286/10^6];
assert["balanced group bound",FullSimplify[(f+1)/f<=4/3 && 1/f<=1/3,f>=3]];
Print["IV  Finite alphabets, tensor rank, bit-distance"];
Do[{u,v}=pair;fs=Tuples[Range[v],u];
   mx=Transpose[(Flatten[UnitVector[v,#]& /@ #]&)/@fs];
   assert["function evaluation rank "<>ToString[{u,v}],MatrixRank[mx]==1+u(v-1)],
   {pair,{{2,2},{4,2},{3,4},{4,4},{8,2}}}];
Clear[u,v];
assert["rank forces full integer bit count",FullSimplify[u v/2<1+u(v-1)<=u v,u>=2&&v>=2]];
Do[mm={{1,1},{1,1+2^s}};el={{1,0},{-1,1}};
   assert["dyadic block image b,s="<>ToString[{b,s}],
      el.mm.Transpose[el]==DiagonalMatrix[{1,2^s}] &&
      Length[DeleteDuplicates[Mod[Tuples[Range[0,2^b-1],2].mm,2^b]]]==2^(b+Max[0,b-s])],
   {b,1,4},{s,{0,2,5}}];
assert["triangle price", Total[Norm /@ {{1,0},{1/2,Sqrt[3]/2},{-1/2,Sqrt[3]/2}}]/2==3/2];
(* A causal scalar stream y=L x over Z/(2^b). Check state classes on each cut,
   their one-step updates, and Smith image lengths at the same time. *)
lt={{1,0,0,0},{2,3,0,0},{1,1,1,0},{1,5,2,1}};
Do[
 ring=Range[0,2^b-1];
 bits=Table[
    block=lt[[j+1;;,1;;j]];
    prefixes=Tuples[ring,j]; images=Mod[prefixes.Transpose[block],2^b];
    sm=SmithDecomposition[block];
    assert["Smith residual at b,j="<>ToString[{b,j}],
      sm[[1]].block.sm[[3]]==sm[[2]] &&
       Abs[Det[sm[[1]]] Det[sm[[3]]]]==1];
    size=Times@@((2^b/GCD[#,2^b])& /@ Diagonal[sm[[2]]]);
    assert["Smith image and recurrence b,j="<>ToString[{b,j}],
      size==Length[DeleteDuplicates[images]] &&
      And@@Table[
         Mod[(Append[#,xx]& /@ prefixes).Transpose[lt[[j+1;;,1;;j+1]]],2^b]==
           Mod[(#+xx lt[[j+1;;,j+1]]& /@ images),2^b],{xx,ring}]];
    Log[2,size],{j,1,3}];
    Print["bit widths for b=",b," : ",bits],
 {b,1,3}];
Print["V  Instances"];
assert["triangle gap and inverse observation bound",
 FullSimplify[2 amp ss-2 rem>2 err,
 amp>0 && ss>0 && err>=0 && 0<=rem && amp ss-rem>err]];
assert["typical score materialization ratio, w is cache size",
 FullSimplify[(n^2)/(n^2 d^2/w)==w/d^2 && n d<=n^2 d^2/w,
    n>=d && d>0 && d^2<=w<=n d]];
assert["binary retrieval leakage including zero self key",
 FullSimplify[2 t Exp[-2 (Log[4t/eps]/2)]==eps/2 && -h beta<=-2 beta,
    t>0 && 0<eps<1/2 && h>=2 && beta>0]];
assert["balanced selector circuit count",
 FullSimplify[Sum[2^(h-j),{j,1,h}]==2^h-1 && d(2^h-1)+h<=3d(2^h-1)+h,
  Element[{h,d},Integers]&& h>=2 && d>0]];
assert["tree aggregation ratio",
 FullSimplify[(k (u+v))/(g (u+v))==k/g && k/g>=1,
  u>0 && v>0 && k>=g && g>0]];
Print["retrieval bits, scan factor, circuit gate interval, depth interval = ",
 {4096*128,4096,{128*4095+12,3*128*4095+12},{12,25}}];
{tt,dd,rr}={4096,128,8}; kv=tt (dd+1); lo=5dd; hi=5dd+4;
Print["KV, lower, upper, KV/lower, KV/upper, upper/lower = ", {kv,lo,hi}, "  ", N[{kv/lo,kv/hi,hi/lo},12]];
assert["full precision ratio and epsilon example",tt/rr==512 && kv==528384 && lo==640 && hi==644 && hi/lo==161/160];
Print["MoE naive and grouped KiB = ", (2*4096*16)/(8*1024)*{8,2}];
assert["remote round trips", 2*4096*16*{8,2}==8*1024*{128,32}];
Print["DONE  ",numTests," exact checks"];
Exit[0];
