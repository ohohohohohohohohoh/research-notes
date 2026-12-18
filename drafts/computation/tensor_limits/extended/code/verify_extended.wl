(* Reproduce with WolframScript -file code/verify_extended.wl.
 Exact, deterministic, public clock, uncharged local operations and no reread.
 Attention: h=128, 1<=t<=4096, d positive, ||q||_2,||k||_2<=sqrt(h),
 ||v||_infty<=1, dot scores divided by sqrt(h), includes current item.
 Worst error in each output coordinate; continuous retained state over the reals.
 Gate communication: real continuous fixed-slot protocols with private expert
 parameters, or the finite ring Z/(2^w) with fixed bit slots (separate models).
 This program checks identities, inequalities and finite instances. The topological
 and communication arguments are proved in the accompanying text. *)
ClearAll["Global`*"];
Print[$Version];
count=0;
expect[tag_,x_] := (count++;If[TrueQ[x],Print["PASS ",tag],Print["FAIL ",tag," ",x];Exit[1]]);
Print["I. Construct the 4096 base vectors by an exact finite enumeration."];
(* Use coefficients in little-endian order. Field multiplication and Walsh signs
   are separate operations. The certificate only needs this table and its sums. *)
modpoly=u^7+u+1;
expect["field polynomial irreducible",IrreduciblePolynomialQ[modpoly,Modulus->2]];
repr[j_]:=FromDigits[IntegerDigits[j,2,7],u];
cube[j_]:=FromDigits[Reverse@CoefficientList[PolynomialRemainder[repr[j]^3,modpoly,u,Modulus->2],u],2];
cubes=Table[cube[j],{j,0,127}];
hh=KroneckerProduct@@ConstantArray[{{1,1},{1,-1}},7];
expect["orthogonal Walsh columns",Transpose[hh].hh==128 IdentityMatrix[128]];
ss=hh[[1;;32,1+cubes]];
mat=Join@@Table[hh.DiagonalMatrix[s],{s,ss}];
expect["sign alphabet and 4096 rows",Dimensions[mat]=={4096,128} && Union[Flatten[mat]]=={-1,1}];
expect["U^T U=4096 I", Transpose[mat].mat==4096 IdentityMatrix[128]];
(* Rows form a group under pointwise product, so all Gram rows have the
   distribution of the first one. Verify XOR closure through the Walsh table. *)
expect["Walsh XOR identity for every pair",And@@Flatten@Table[
  hh[[a+1]] hh[[b+1]]==hh[[1+BitXor[a,b]]],{a,0,127},{b,0,127}]];
hist=SortBy[Tally[mat.mat[[1]]],First];
expect["all off-diagonal multiplicities",hist=={{-16,868},{0,2111},{16,1116},{128,1}}];
Print["Gram histogram for unscaled sign vectors ",hist];
Print["II. Rational enclosures. No numerical decision on an exponential."];
(* exp on [0,12] via positive series, then a geometric upper tail. *)
order=54;
lo[x_]:=1+Sum[x^j/j!,{j,1,order}];
hi[x_]:=lo[x]+(x^(order+1)/(order+1)!)/(1-x/(order+2));
rootL=11313708/10^6;rootU=rootL+1/10^6;
expect["sqrt enclosure", 0<rootL && rootL^2<128<rootU^2 && rootU<12 && 12<order+2];
rad=4/25; co=63/65;si=16/65;eps=1/1000;
expect["unit angle",co^2+si^2==1 && 0<si<co];
expect["tilt can observe unit perturbation",
 Resolve[ForAll[{p,q},p>=0&&q>=0&&p^2+q^2==1,co p+si q>=si],Reals]];
aL=rootL-rad;aU=rootU-rad;lL=co aL;lU=co aU;gL=si aL;gU=si aU;
zUpper[x1_,x2_]:=2111+1116 hi[x2/8]+868/lo[x1/8];
zu=zUpper[lL,lU];z2u=zUpper[2 lL,2 lU];
rho0=zUpper[aL,aU]/lo[aL];
(* ceil(sqrt(32 z2u)) can be obtained by an integer square test. *)
ru=Ceiling[Sqrt[32 z2u]];
expect["square root bound",ru^2>=32 z2u && ru>0];
rho=(zu+gU ru+32 hi[lU/8] (hi[gU]-1-gL))/lo[lL];
expect["base and tilted off-mass bounds",0<rho0<1/10 && 0<rho<207/1000];
sh=(hi[rad]-1/hi[rad])/2;
expect["hyperbolic sine and exp enclosure",sh<1607/10000 && hi[rad]<1174/1000];
keyMargin=(rad si-207/1000 1607/10000)/(1+(1+207/1000)1174/1000)^2;
valueMargin=(1000/1174-1174/10000)/(1+11/10 1174/1000);
expect["both margins exceed .001",keyMargin>eps && valueMargin>eps];
Print["base off-mass max, tilted max, key and value guaranteed half-separations ",
  N[{rho0,rho,keyMargin,valueMargin},10]];
expect["two current values isolate self mass",
  FullSimplify[1/(1+a)-1/(1+b)==(b-a)/((1+a)(1+b)),a>=0&&b>=0]];
(* Finite-bit variant: public keys b_i sqrt(128), queries can include zero self
   keys and values. Only V histories vary. B is measured in bits. *)
rpub=zUpper[rootL,rootU]/lo[rootL];
marginPub=(1-rpub)/(1+rpub+1/lo[rootL]);
ePub=3/10000; ngrid=2815; nbin=3334;
expect["public keys and packed values",marginPub/(ngrid-1)>ePub && 1/nbin<=ePub];
(* use integer powers to enclose the logarithmic gap without real rounding *)
expect["public-key rate gap",nbin^1000<ngrid^1022];
Print["public-key visibility and log2 rates per scalar ",N[{marginPub,Log[2,ngrid],Log[2,nbin]},10]];
ng=8444;nb=10000;numval=4096*128;
expect["matched precision 1e-4 packing and rounding",marginPub/(ng-1)>1/10000&&nb^1000<ng^1019];
blo=IntegerLength[ng^numval,2];bhi=IntegerLength[nb^numval,2];
expect["ceil bit counts because neither base is a power of 2",Mod[ng,3]!=0&&ng==4*2111&&nb==16*625&&1000 bhi<1019 blo];
Print["public keys at 1e-4 lower, upper, ratio ",{blo,bhi,N[bhi/blo,10]}];
Print["III. Exact state and projected multihead modules."];
expect["odd moduli used by the projection rank certificate",And@@(PrimeQ/@{65521,65519,65497,65479})];
expect["binary64 integer range for every 4096-term identity dot product",4096 65520^2 < 2^45 < 2^53];
expect["radial RMS with positive epsilon is invertible",
 FullSimplify[D[r/Sqrt[r^2/h+ep],r]==ep/(r^2/h+ep)^(3/2)&&
  (r/Sqrt[r^2/h+ep])^2<h,ep>0&&h>0&&r>=0]];
expect["Schur complement inverse, illustrative scalar blocks",
  FullSimplify[{{a,b},{c,d}}.{{1/a+b c/(a^2 (d-c b/a)),-b/(a (d-c b/a))},
       {-c/(a (d-c b/a)),1/(d-c b/a)}}==IdentityMatrix[2],a!=0 && a d-b c!=0]];
expect["projected-state factors",2*8*64/512==2&&2*8*128/2048==1];
expect["single head instance",4096(128+128)==1048576&&4096*2*8*128==8388608];
Print["IV. Private GeGLU or SwiGLU with two intermediate channels."];
(* Use h(x)=x1 sigma(x1)>0 near x1=0+, Phi(x)=sigma(2 x1) x/h(x).
   The first coordinate sigma(2 x1)/sigma(x1) has nonzero derivative. *)
sw[x_]:=x/(1+Exp[-x]);
ge[x_]:=x(1+Erf[x/Sqrt[2]])/2;
gt[x_]:=x(1+Tanh[Sqrt[2/Pi](x+44715 x^3/10^6)])/2;
Do[
 rat=Cancel[ff[2 x]/ff[x]];
 slope=Limit[D[rat,x],x->0,Direction->"FromAbove"];
 Print["ratio derivative ",ff," ",slope];
 expect["gate local invertibility "<>ToString[ff],FullSimplify[slope>0]];
 ,{ff,{sw,ge,gt}}];
r1=Array[z,3];r2=Array[w,3];
expect["crossed transcripts force zero squared distance",
 Expand[((r1-r2).r1+b)-((r1-r2).r2+b)-(r1-r2).(r1-r2)]===0];
expect["two-channel identity",FullSimplify[(x h b+g dot)/(x h)==b+g dot/(x h), x>0 && h>0]];
Print["V. Private affine experts on a finite ring."];
(* a,b positive integer vector dimensions. Character order 2^s. *)
Do[
 m=2^bits;
 cols=Tuples[Range[0,m-1],aa bb+bb];
 xs=Tuples[Range[0,m-1],aa];
 ys=Tuples[Range[0,m-1],bb];
 vals=Table[Flatten@Table[Boole[#==Mod[Partition[Take[col,aa bb],aa].xx+Take[col,-bb],m]]&/@ys,
     {xx,xs}],{col,cols}];
 form=1+Sum[(2^(s bb)-2^((s-1)bb)) 2^(s aa),{s,1,bits}];
 expect["Fourier rank instance "<>ToString[{aa,bb,bits}],MatrixRank[vals]==form && 2^(bits(aa+bb)-1)<form<=2^(bits(aa+bb))],
 {aa,1,2},{bb,1,2},{bits,1,If[aa bb+bb<=4,2,1]}];
expect["2^b>=2 for integer b>=1, base and induction step",2^1==2 && FullSimplify[2 z0>=2,z0>=2]];
expect["top-order characters already reach half",FullSimplify[(q-q/z0)r>=q r/2,r>0&&q>0&&z0>=2]];
Print["DONE ",count," exact checks"];
Exit[0];
