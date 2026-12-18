(* Single spectral frequency, known thermal mean mu > 0, external vacuum.
   theta and phases are real in radians; eta=Sin[theta]^2 is power.
   All photon occupations are dimensionless.  Equal priors throughout.
   Run with wolframscript -file crosstalk.wl. *)
ClearAll["Global`*"];
check[name_, value_] := If[TrueQ[value], Print["PASS  ", name],
  Print["FAIL  ", name, "  ", value]; Exit[1]];

vertices = Subsets[Range[5], {2}];
a = Table[Boole[Intersection[vertices[[i]], vertices[[j]]] === {}],
  {i,10},{j,10}];
p = a/3;
f = UnitVector[10,1]; b = (ConstantArray[1,10]-f)/3;
thetaStar = ArcTan[3];
w = Cos[theta] f + Sin[theta] b;
h = 2 Cos[theta] Sin[theta]/3 + 8 Sin[theta]^2/9;
check["spatial overlap and eigenmode endpoint",
  TrigExpand[w.p.w-h] == 0 && FullSimplify[h /. theta -> thetaStar] == 1];
hEta[eta_] := 2 Sqrt[eta (1-eta)]/3+8 eta/9;
check["weak-power leakage", Assuming[x>0,
  FullSimplify[Normal[Series[hEta[x^2],{x,0,2}]] == 2 x/3+8 x^2/9]]];
check["positive slope in the interior",
  FullSimplify[D[(2 y/3+8 y^2/9)/(1+y^2),y] ==
    2(3-y)(1+3y)/(9(1+y^2)^2)]];

(* For a geometric photon count with mean m, the count sum is
   negative-binomial. The likelihood ratio increases with its sum. *)
countMeans[eta_] := (1 + {1,-1} hEta[eta])/20;
errorOnePort[eta_,m_Integer] := Module[{lo,hi,k},
  {hi,lo} = N[countMeans[eta],48];
  If[lo == 0, Return[(1+hi)^(-m)/2]];
  k = Ceiling[m Log[(1+hi)/(1+lo)]/Log[hi(1+lo)/(lo(1+hi))]];
  (BetaRegularized[1/(1+hi),m,k] + BetaRegularized[lo/(1+lo),k,m])/2
];
firstShots[eta_] := Module[{l=0,r=1,k},
  While[errorOnePort[eta,r]>1/3, r*=2];
  While[r-l>1, k=Quotient[l+r,2];
    If[errorOnePort[eta,k]<=1/3,r=k,l=k]]; r
];
testPowers={1/1000,1/500,1/100,1/20,1/10,1/4,1/2,2/3};
Print["Single nominated output: power, minimum shots, five-shot error"];
Do[Print[N[eta,6],"  ",firstShots[eta],"  ",N[errorOnePort[eta,5],10]],
  {eta,testPowers}];
oneClickError[y_] := ((1+(1+y)/20)^-5+1-(1+(1-y)/20)^-5)/2;
root= y/.FindRoot[oneClickError[y]==1/3,{y,9/10},WorkingPrecision->50];
rootEta=eta/.FindRoot[hEta[eta]==root,{eta,3/5},WorkingPrecision->50];
Print["One-port 5-shot crossing (h, theta rad, eta): ",
  N[{root,ArcSin[Sqrt[rootEta]],rootEta},14]];
check["bracket of one-port crossing", 0 < rootEta < 9/10 &&
 errorOnePort[Round[rootEta*10^6-1]/10^6,5]>1/3 &&
 errorOnePort[Round[rootEta*10^6+1]/10^6,5]<1/3];
check["exact rational power witness for five direct shots",
  FullSimplify[oneClickError[hEta[315389/500000]] < 1/3]];
(* Bhattacharyya overlap for two thermal marginals, regular at h=0. *)
mPlus=mu (1+y)/2; mMinus=mu (1-y)/2;
affinity=1/(Sqrt[(1+mPlus)(1+mMinus)]-Sqrt[mPlus mMinus]);
check["weak-leakage affinity coefficient", Assuming[mu>0,
  FullSimplify[(D[-Log[affinity],{y,2}]/2 /. y->0)==mu/(2 (2+mu))]]];

(* A calibrated coherent receiver can measure the simultaneous eigenbasis
   of E+ and E-. The two optical states then commute. Group photon counts
   across the 1,5,4 degenerate modes. Plus-only events in group 1 are
   decided without error. The tails omitted below have a rigorous bound. *)
nb[k_,n_,m_] := Binomial[k+n-1,k] m^k/(1+m)^(k+n);
optimalErrorBounds[m_,cap_] := Module[{mass,tail},
  mass = Sum[Min[(10/11)^m nb[i,5m,1/15] nb[j,4m,1/60],
                 nb[i,5m,1/30] nb[j,4m,1/12]],{i,0,cap},{j,0,cap}]/2;
  tail=1-Sum[nb[i,5m,1/30],{i,0,cap}] Sum[nb[j,4m,1/12],{j,0,cap}];
  {mass,mass+tail/2}
];
calibrated=Table[optimalErrorBounds[m,12],{m,1,5}];
Print["All-output coherent eigenbasis, five truncation brackets (M=1..5): ",
 N[calibrated,10]];
bestM=First@FirstPosition[calibrated,{_,u_}/;u<1/3];
check["quantum optimum is bracketed",bestM==1 || calibrated[[bestM-1,1]]>1/3];
Print["Minimum shots with calibrated coherent access: ",bestM];
(* Matching of disjoint reciprocal couplers. Probe = sum of weighted
   port-count differences; untouched ports receive zero weight.
   In a rotated pair the diagonal difference is sign * mu v/d,
   where v=Sin[2 theta] Cos[phi]. *)
mat={{Cos[z],Exp[I phi] Sin[z]},{-Exp[-I phi] Sin[z],Cos[z]}};
c2=mu/2 {{1,sg/d},{sg/d,1}};
rot=mat.c2.ConjugateTranspose[mat];
ass=Element[{z,phi,sg},Reals] && mu>0 && d>0;
check["matched pair difference and brightness",FullSimplify[{
  rot[[1,1]]-rot[[2,2]],Tr[rot]}=={sg mu Sin[2z] Cos[phi]/d,mu},ass]];
