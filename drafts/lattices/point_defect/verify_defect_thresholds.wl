(* wolframscript -file verify_defect_thresholds.wl
   Infinite translation-invariant lattices before insertion of one on-site
   impurity. Bloch angles are real modulo 2 Pi. Lattice spacings are 1.
   Part 1 energies are in the units of the model 2 cos x+i cos y+2 cos z.
   Part 2 uses a,b>0 (energies), gx,gy real (dimensionless), and gain V>0.
   K takes the PARAMETER m, not the elliptic modulus. *)
ClearAll["Global`*"];
check[what_,test_] := If[TrueQ[test],Print["OK  ",what],
   Print["FAIL  ",what,": ",test]; Exit[1]];

(* Three dimensions: the finite open prism separates exactly, for any
   layer shape. This is an example check of the Kronecker-sum identity. *)
s2={{0,1,0},{1,0,I/2},{0,I/2,0}};
cz={{0,1},{1,0}};
prism=KroneckerProduct[s2,IdentityMatrix[2]]+KroneckerProduct[IdentityMatrix[3],cz];
check["finite-prism spectral factorization", Expand[
   CharacteristicPolynomial[prism,e] -
   Times@@((CharacteristicPolynomial[s2,s] /. s->e-#)& /@ Eigenvalues[cz])]===0];
check["bulk spectrum, forward containment",FullSimplify[
  -4<=2u+2w<=4 && -1<=v<=1,-1<=u<=1 && -1<=w<=1 && -1<=v<=1]];
check["bulk spectrum, constructive converse",FullSimplify[
  -1<=x/4<=1 && -1<=y<=1 && 2(x/4)+2(x/4)==x,-4<=x<=4 && -1<=y<=1]];
angles={kx,ky,kz};eps=2Cos[kx]+I Cos[ky]+2Cos[kz];
critical=Tuples[{0,Pi},3];
check["eight nondegenerate Bloch stationary points",
 And@@(Function[pt,(D[eps,{angles}] /. Thread[angles->pt])=={0,0,0} &&
   (Det[D[eps,{angles,2}]] /. Thread[angles->pt])!=0] /@ critical)];

(* The angular average of exp[z cos k] is I0(z), and that of exp[i z cos k]
   is J0(z). Here we check the general Taylor coefficient using the beta
   integral for the even cosine moments; odd moments vanish by reflection. *)
check["angular Bessel transform coefficients",
  FullSimplify[FunctionExpand[Beta[n+1/2,1/2]/(Pi (2 n)!)] ==
     1/(4^n (n!)^2), Assumptions->Element[n,Integers] && n>=0]];
check["ordinary/modified Bessel continuation",
 FullSimplify[BesselI[0,I t]==BesselJ[0,t],Assumptions->t>0]];
(* For t>0, exp(-t) I0(t)<=sqrt(Pi/(8t)): 1-cos(k)>=2(k/Pi)^2.
   For t>=1, split the J0 Fourier integral at delta=1/sqrt(t), Pi-delta.
   The two endpoint integrals have absolute sum <=2 delta. In the middle
   integration by parts costs at most 4/(t sin(delta)) before dividing by Pi;
   sin(delta)>=2 delta/Pi. Consequently |J0(t)|<=3/sqrt(t).
   On [0,1] the normalized kernels are bounded by 1. *)
check["Gaussian envelope for the normalized I0",
 FullSimplify[Integrate[Exp[-2 t k^2/Pi^2]/Pi,{k,0,Infinity},
   Assumptions->t>0]==Sqrt[Pi/(8t)],Assumptions->t>0]];
check["endpoint and integration-by-parts constant for J0",
  FullSimplify[(2/Sqrt[t]+2 Pi/Sqrt[t])/Pi < 3/Sqrt[t],Assumptions->t>=1]];
(* Right/left exterior: two I0(2t)'s and J0(t). Top/bottom exterior:
   J0(2t)^2 and I0(t). The separating exponential absorbs I0 growth. *)
cReal=FullSimplify[t^(3/2) (Sqrt[Pi/(8 (2t))])^2 (3/Sqrt[t]),t>0];
cImag=FullSimplify[t^(3/2) (3/Sqrt[2t])^2 Sqrt[Pi/(8t)],t>0];
tail=Integrate[t^(-3/2),{t,1,Infinity}];
majorants=FullSimplify[1+tail {cReal,cImag}];
check["two exterior resolvent bounds",majorants=={1+3 Pi/8,1+9 Sqrt[Pi/8]}];
check["phase-independent exclusion for Abs[lambda]<=1/7",
  And@@Thread[majorants<7]];
Print["3D bounds in real-side and imaginary-side regions: ",N[majorants,10]];
(* Dimension crossover. Replace 2 cos(kz) by 2 tau cos(kz), 0<tau<1.
   With time variable t, discard t<1 at O(1) cost. For t>1/tau the
   third factor and the two in-plane factors give O(tau^(-1/2)t^(-3/2)).
   On [1,1/tau] replace that factor by 1 at O(tau t) pointwise cost.
   The leading pair of oscillatory exponentials then has the common
   coefficient below. For every energy outside the rectangular spectrum,
   at most one phase has frequency smaller than 1. The other is bounded
   by integration by parts uniformly in the distance to the rectangle.
   At E=2+3 tau+i the resonant term attains the leading logarithm. *)
planeAmplitude[c_,h_]:=FullSimplify[
  t/Sqrt[2Pi c t] Sqrt[2/(Pi h t)]/2,t>0 && c>0 && h>0];
check["one resonant exponential on each spectral face",
  {planeAmplitude[2,1],planeAmplitude[1,2]}==
  ConstantArray[1/(2Sqrt[2]Pi),2]];
check["logarithm and uniform error bounds",Assuming[0<tau<1,
  FullSimplify[{Integrate[1/t,{t,1,1/tau}],
    Integrate[tau,{t,1,1/tau}],Integrate[1/(Sqrt[tau]t^(3/2)),{t,1/tau,Infinity}]}==
      {Log[1/tau],1-tau,2}]]];
check["only one frequency can resonate",Resolve[ForAll[{w,h},
  Implies[h>=1, Abs[w-h]>=1 || Abs[w+h]>=1]],Reals]];
(* On a periodic finite grid the heat propagator trace is the product of
   the separate angular sums (used only as an independent numerical check). *)
wp=35;grid=N[2 Pi Range[0,143]/144,wp];ct=Cos[grid];qt=7/5;
mean[f_]:=Total[f]/Length[f];
check["numerical check, real-side kernel",
 Abs[mean[Exp[2qt ct]]^2 mean[Exp[I qt ct]]-
   BesselI[0,2qt]^2 BesselJ[0,qt]]<10^-28];
check["numerical check, imaginary-side kernel",
 Abs[mean[Exp[I 2qt ct]]^2 mean[Exp[-qt ct]]-
   BesselJ[0,2qt]^2 BesselI[0,qt]]<10^-28];

(* Two-dimensional classification. For fixed q=ky-kx the reciprocal
   dispersion is a cosine of amplitude R=2 Abs[a+b Exp[I q]]. *)
check["phasor decomposition",FullSimplify[
  2 a Cos[k]+2 b Cos[k+q]==2 ((a+b Cos[q]) Cos[k]-b Sin[q] Sin[k]),
  Element[{a,b,k,q},Reals]]];
d=y^2+4 (a+b)^2;m=16 a b/d;
f[y_,a_,b_]:=2 EllipticK[16 a b/(y^2+4(a+b)^2)]/
             (Pi Sqrt[y^2+4(a+b)^2]);
check["elliptic-integral parameter reduction",FullSimplify[
  y^2+4(a^2+b^2+2a b Cos[q])==d(1-m Sin[q/2]^2),
  Element[{a,b,y,q},Reals]]];
check["physical elliptic branch",FullSimplify[0<m<1,a>0&&b>0&&y>0]];
check["strict monotonicity of every angular integrand",
 FullSimplify[D[(y^2+r^2)^(-1/2),y]<0, y>0&&r>=0]];
(* Contour integral dz/[2 Pi i (w z - A z^2-B)]. Both residues cancel
   if both poles are enclosed. No poles enclosed also gives zero. *)
rat[z_]:=-1/(aa (z-r1) (z-r2));
check["cancellation of both ellipse residues",FullSimplify[
  Residue[rat[z],{z,r1}]+Residue[rat[z],{z,r2}]==0,
  aa!=0&&r1!=r2]];
check["deformation roots rescale together",FullSimplify[
 ((w z-a Exp[g] z^2-a Exp[-g]) /. z->Exp[-g] s)==Exp[-g](w s-a s^2-a)]];
check["ellipse height and real-axis crossing",FullSimplify[
  a(Exp[g+I k]+Exp[-g-I k])==2a(Cosh[g]Cos[k]+I Sinh[g]Sin[k]),
  Element[{g,k,a},Reals]]];
check["reciprocal off-axis roots excluded",
  Resolve[ForAll[{x,y,r,u,v},Implies[y>0 && r>=0 && v>0 &&
   (u^2-v^2==x^2-y^2-r^2) && u v==x y, Sign[u]==Sign[x]]],Reals]];
check["1D zero-bias limit",FullSimplify[1/f[0,a,0]==2a,a>0]];
check["only the square reciprocal case gives elliptic divergence",
 Resolve[ForAll[{a,b,y},Implies[a>0&&b>0&&y>=0,
   Equivalent[y^2+4(a+b)^2==16a b,y==0 && a==b]]],Reals]];
boundV[a_,b_,gx_,gy_]:=1/f[2a Abs[Sinh[gx]]+2b Abs[Sinh[gy]],a,b];
Print["2D thresholds, (a,b,gx,gy)=(1,1/2,0,0) and (1,1/2,Log[2],0): ",
  N[{boundV[1,1/2,0,0],boundV[1,1/2,Log[2],0]},12]];
(* A reciprocal and a biased Brillouin-zone Riemann sum above the highest
   imaginary band energy must give the same point-defect Green function. *)
gGrid[gx_,gy_,energy_]:=mean[Function[kx,mean[
  1/(energy-2Cos[kx-I gx]-Cos[grid-I gy])]] /@ grid];
yr=3;
check["independent 2D resolvent quadratures",Max[Abs[{
  gGrid[0,0,I yr],gGrid[Log[2],0,I yr]}+I f[yr,1,1/2]]]<10^-22];
