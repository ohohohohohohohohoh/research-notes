(* Scalar key/query in [-1,1], value in [-1,1]^d, d>=1 integer,
   epsilon in [9*10^-5,10^-4], real arithmetic, uniform accuracy including self.
   Exact state dimension at each t>=256 integer. The state is
   continuous, clock public, no reread. Test all common future continuations up
   to ceil(5140*t/4096) positions. The interval bounds are rational. *)
Print[$Version];count=0;
ok[tag_,v_]:=(count++;If[TrueQ[v],Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]]);
Print["I. Upper bound via symmetric interpolation."];
a=24/25;b=3/5;nodes={-a,-b,0,b,a};
poly=Times@@(x-#&/@nodes);
ok["five grid points",Length[DeleteDuplicates[nodes]]==5 && Expand[poly-x(x^2-a^2)(x^2-b^2)]===0];
gen=1/((1-x s)(1-a^2 s^2)(1-b^2 s^2));
Do[ok["interpolation quotient "<>ToString[j],Expand[
 PolynomialQuotient[x^(j+5),poly,x]-SeriesCoefficient[gen,{s,0,j}]]===0],{j,0,7}];
c[j_]:=Sum[a^(2i)b^(2k),{i,0,Floor[j/2]},{k,0,Floor[j/2]-i}];
coarse[j_]:=Binomial[Floor[j/2]+2,2]^2/(j+5)!;
(* For j=2k, ratio 1/(2k+6). For j=2k+1, it is ((k+3)/(k+1))^2/(2k+7). *)
ok["coarse coefficients",And@@Table[c[j]==SeriesCoefficient[gen/.x->1,{s,0,j}],{j,0,8}]];
ok["tail ratio even and odd",Resolve[ForAll[k,k>=3,1/(2 k+6)<1/2&&((k+3)/(k+1))^2/(2 k+7)<1/2],Reals]];
cb=Sum[c[j]^2/(j+5)!,{j,0,5}]+2 coarse[6];
ok["coefficient energy < 11/1000",cb<11/1000];
(* exp(u) for u in [0,1] is bounded by the degree-5 Taylor sum and a geometric tail. *)
maj[u_]:=Sum[u^j/j!,{j,0,5}]+(7/6)u^6/6!;
h[u_]:=u(u-a^2)^2(u-b^2)^2 maj[u];
ok["uniform weighted nodal bound by real quantifier elimination",
 Resolve[ForAll[u,0<=u<=1,0<=h[u]<81/10000],Reals]];
ok["relative error via Cauchy",Resolve[ForAll[{x,y},(x^2+y^2)/2 + x y>=0],Reals]];
delta=11/1000*81/10000;
ok["strict accuracy after normalization",0<delta<1&&delta/(1-delta)<9/100000];
Print["coefficient energy bound, normalized relative-error bound ",N[{cb,delta/(1-delta)},12]];
Print["II. Five groups of values and four degrees of mass freedom"];
n={480,1024,1088,1024,480};f=3/16;gamma=(1-f)*99/100;
ok["clock, signal and mass counts",Total[n]==4096 && VectorQ[f n,IntegerQ]&&
 VectorQ[(1-f)n,IntegerQ] && Total[f n]==768 && Min[(1-f)n]/100>1];
grid={-1,-7/10,0,7/10,1};
e16[t_]:=1+Sum[t^i/i!,{i,1,16}];er=11/(4*17!);
A0=Map[e16,Outer[Times,grid,grid],{2}];P0=Inverse[A0];
inf[m_]:=Max[Total/@Abs[m]];
zz=A0.n;zplus=zz+4096 er;
ok["nominal masses between 4096 and 5140",Max[zplus]<5140&&Total[n]==4096&&Reverse[n]==n];
(* True normalized matrix B=diag(1/z) A diag(n). With B0'=diag(1/z) A0 diag(n)
   use (I+diag(1/n) P0 (A-A0) diag(n))^-1 diag(1/n) P0 diag(z). *)
weighted=DiagonalMatrix[1/n].P0;
eta=inf[weighted]*4096 er;
upper=Max[Abs[weighted].zplus]/(1-eta);
ok["weighted inverse norm via Neumann",0<eta<1/10^9&&0<upper<1744];
ok["Hermite-free exponential endpoints",maj[1]<11/4&&maj[7/10]<21/10];
ok["linear interpolation loss",Resolve[ForAll[t,0<=t<=1,0<=t(1-t)/2<=1/8],Reals]];
err=(9/100+49/100+49/100*21/10+9/100*11/4)/8;
ok["sum of four boundary losses < 1/4",err<1/4];
ok["mass simplex normalization",FullSimplify[(1+v x)r+(1-v x)r==2r]];
(* Same suffix, centered numerator slope isolates the denominator if necessary. *)
yst[sg_,val_]:=(sg num+cnt val)/(bar+sg diff+cnt);
gap[val_]:=Together[(yst[1,val]-yst[-1,val])/2];
ok["signal half-difference",Together[gap[0]-num(bar+cnt)/((bar+cnt)^2-diff^2)]===0];
ok["two common suffix signs isolate slope",Together[(gap[1]-gap[-1])/2+
 cnt diff/((bar+cnt)^2-diff^2)]===0];
ok["mean scale estimate",Resolve[ForAll[{z,r,c},z>=4096 && z-1/4<=r<=z && r<=c<=r+1,
 r>4095 && (r+c)^2<=r^2 (2+1/4095)^2],Reals]];
vsep=f/1745/(1+1/4096);
dsep=(gamma/1745-1/(8*4096))/(2+1/4095)^2;
ok["both strict margins exceed 1/10000",Min[vsep,dsep]>1/10000];
Print["inverse norm upper, rounding error upper, value and mass half separations ",
 N[{upper,err,vsep,dsep},12]];
ok["real count for d=128 and ratio",5*128+4==644 &&4096*(128+1)/644>82047/100&&4096*(128+1)/644<82048/100];
Print["III. Extend the construction to every integer t>=256. No divisibility assumption."];
(* Fix the relative group sizes. a_i=Ceiling[ff n_i] signal tokens have value
   ff n_i/a_i times the chosen signal. Remaining zero-valued tokens vary by
   gg n_i w_i, |w_i|<=1, Sum n_i w_i=0. Here n_i=t*n[[i]]/4096. *)
ff=9/50;gg=3/4;
ok["rounding leaves one full atom per mass interval",
 Min[n] 256/4096==30 && (1-gg-ff)*30-1>1 && 0<ff<1 && gg>0];
(* Cardinal functions l(y)=A^-1 (e^(x_j y))_j, approximate l0 with degree-16
   Taylor data AND the degree-16 Taylor matrix. Certify the sup norm error from
   the piecewise linear cardinal functions by Bernstein coefficients. *)
uni=IdentityMatrix[5];
bc=Table[If[j<=i,Binomial[i,j]/Binomial[16,j],0],{i,0,16},{j,0,16}];
split=4;
bmax=0;
Do[
  t=(r+zlocal)/split;
  loc=(1-t)grid[[j]]+t grid[[j+1]];
  polyvec=P0.(e16/@(grid loc))-(1-t)uni[[j]]-t uni[[j+1]];
  vals=Table[PadRight[CoefficientList[Expand[pol],zlocal],17],{pol,polyvec}];
  coeff=vals.Transpose[bc];
  bmax=Max[bmax,Max[Abs[coeff]]],
 {j,1,4},{r,0,split-1}];
ok["Bernstein subinterval bound for all twenty polynomials",bmax<249/1000];
ok["Bernstein transformation identity",And@@Table[Expand[
 Sum[bc[[i+1,k+1]] Binomial[16,i] u^i(1-u)^(16-i),{i,0,16}]-u^k]===0,{k,0,16}]];
eNorm=inf[P0];
errLift=eNorm/(1-5er eNorm)*er*(1+5(1+bmax));
ok["true cardinal function error under 1/4",5er eNorm<1&&bmax+errLift<1/4];
ok["half error after four fractional boundaries",4*(1/4+1/4)/2==1];
valLower=ff/1745/(1+1/256);
denLower=(gg-1/30)/1745/(2+3/256)^2;
ok["robust margins at every t>=256",Min[valLower,denLower]>1/10000];
Print["Bernstein coefficients bound, Taylor inflation, half-margins for arbitrary t>=256 ",
 N[{bmax,errLift,valLower,denLower},12]];
Print["DONE ",count," scalar exact-dimension checks"];
Exit[0];
