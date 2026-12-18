(* Run with wolframscript -file coherent_multimode.wl.
   Units: hbar=1. n is a positive integer (number of modes); k is the
   nonnegative homogeneous degree. u=r^2/2>0, v>=0, r,S>0, 0<d<1.
   z,a,b are complex vectors; the parity check uses one real pair for
   each vector since its exponent is a sum over coordinates.
   Gamma[n,u] is the upper incomplete gamma function. *)
failed = {};
total = 0;
check[name_, result_] := (total++; Print[name, "  ", result];
  If[!TrueQ[result], AppendTo[failed, name]]);
Print[$Version];
nm = Element[n, Integers] && n >= 1;
deg = Element[k, Integers] && k >= 0;
shell[r_] := 2^(1-n) r^(2n-1) Exp[-r^2/2]/Gamma[n];
fockShell[r_] := 2 r^(2n-1) Exp[-r^2]/Gamma[n];
q[u_] := Exp[-u] u^(n-1)/(2 Pi Gamma[n]);
tail[u_] := Gamma[n,u]/Gamma[n];
rad[expr_] := 2 D[expr,u] + 2 u D[expr,{u,2}];
check["slice normalization", FullSimplify[
  Integrate[shell[r],{r,0,Infinity},Assumptions->nm]==1,nm]];
check["plane density and radial tail", FullSimplify[
  2 Pi r q[r^2/2] == shell[r] && -D[tail[u],u] == 2 Pi q[u],
  nm && r>0 && u>0]];
check["planar Green density away from zero", FullSimplify[
  2 D[u (-tail[u]/(4 Pi u)),u]==q[u],nm && u>0]];
check["Green pole flux", FullSimplify[
  Limit[-tail[u],u->0,Direction->"FromAbove",Assumptions->nm]==-1,nm]];
check["one-mode kernel", FullSimplify[
  D[ExpIntegralE[1,u]/(4 Pi),u]==-Exp[-u]/(4 Pi u),u>0]];
check["log curvature of each kernel component", FullSimplify[
  rad[-u-v+(j-1) Log[u+v]] == -2+2(j-1)v/(u+v)^2,u>0 && v>=0]];
check["component curvature bound", Resolve[ForAll[{u,v,j},
  u>=1 && v>=0 && j>=0, -2+2(j-1)v/(u+v)^2 >= -5/2],Reals]];
check["cutoff logarithmic curvature", FullSimplify[
  -s[x,y]^2 Tr[D[Log[s[x,y]^2],{{x,y},2}]] ==
   2 (D[s[x,y],x]^2+D[s[x,y],y]^2) - 2 s[x,y] Tr[D[s[x,y],{{x,y},2}]],
  s[x,y]>0]];
switch[v_] := 10 v^3-15 v^4+6 v^5;
check["switch bounds and endpoint jets",
  Resolve[ForAll[v,0<=v<=1,0<=switch[v]<=1 && 0<=switch'[v]<=2 &&
    -15<=switch''[v]<=15],Reals] &&
  {switch[0],switch[1],switch'[0],switch'[1],switch''[0],switch''[1]} ==
    {0,1,0,0,0,0}];
check["outer curvature and Green error constants",
  Resolve[ForAll[ss,ss>=2,4 (5/2+42/ss^2)<=52],Reals] &&
  FullSimplify[52*45/(2 Pi)<373]];
check["Green moment on a disk", FullSimplify[
  Integrate[k^2 r^(2k-1) Log[t/r],{r,0,t},
    Assumptions->t>0 && k>0] == t^(2k)/4,t>0 && k>0]];
check["truncated shell rescaling", FullSimplify[
  Sqrt[2] shell[Sqrt[2] r] (Sqrt[2] r)^(2k)==2^k fockShell[r] r^(2k),
  r>0 && nm && deg]];
check["full homogeneous moment", FullSimplify[
  Integrate[shell[r] r^(2k),{r,0,Infinity},Assumptions->nm && deg] ==
    2^k Gamma[n+k]/Gamma[n], nm && deg]];
check["Gaussian tail exponential moment", FullSimplify[
  Integrate[shell[r] Exp[r^2/4],{r,0,Infinity},Assumptions->nm]==2^n,nm]];
psi[r_] := Sqrt[1+r^2]-1;
check["subharmonic Orlicz comparison", FullSimplify[
  D[psi[r],{r,2}]+D[psi[r],r]/r==(2+r^2)/(1+r^2)^(3/2), r>0] &&
  Resolve[ForAll[r,r>=0,Min[r^2,r]<=(1+Sqrt[2]) psi[r]],Reals]];
check["Husimi maximum removes each linear coefficient",
  (D[Exp[-x^2-y^2] ((1+p x-q0 y)^2+(q0 x+p y)^2),{{x,y}}] /.
    {x->0,y->0})=={2p,-2q0}];
z=x+I y; a=ax+I ay; b=bx+I by;
amp = Conjugate[z] a + Conjugate[b] z - Conjugate[b] a -
       (Abs[z]^2+Abs[a]^2+Abs[b]^2)/2;
check["cross-Wigner envelope and linear phase", FullSimplify[ComplexExpand[{
  Re[amp]+Abs[z-a-b]^2/2,
  Im[amp]-Im[(Conjugate[b]-Conjugate[a])z-Conjugate[b]a]}]]=={0,0}];
check["Gaussian-vacuum product normalization", FullSimplify[
  (2 Pi)^(-n) Pi^n (2^n)^2 == 2^n,nm]];
check["moving radius powers", FullSimplify[
  Sqrt[d] Exp[2 Log[1/d]/8]==d^(1/4) &&
  Exp[-Log[1/d]/256]==d^(1/256),0<d<1]];
radialMean = Integrate[Cos[t],{t,0,Pi/2}]-Integrate[Cos[t],{t,Pi/2,Pi}];
check["fringe mean", radialMean/Pi==2/Pi];
pairWeight = n t + n(n-1)t^2/2;
check["full-rank coherent simplex", FullSimplify[
  ((1+n t)^2-(1+n t^2))==2 pairWeight &&
  (4/Pi) pairWeight/((1+n t)^2-(1+n t^2))==2/Pi,nm && t>0]];
check["tangent spectral gap (base and positive increment)", FullSimplify[
  2^2/2-1==1 && (2^(k+1)/2-1)-(2^k/2-1)==2^(k-1) && 2^(k-1)>0,
  Element[k,Reals]]];
Print["Passed ",total-Length[failed],"/",total];
If[failed==={},Exit[0],Print[failed];Exit[1]];
