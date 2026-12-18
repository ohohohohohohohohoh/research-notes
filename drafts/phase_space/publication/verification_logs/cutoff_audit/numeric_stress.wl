(* Numerical stress test only. Single-mode pure inputs 1+b z^n with b>0,
   n a positive even integer, eta in (1/2,1], hbar=1. A uses complex gamma
   with unit component variance. D_phys is D/m. Angle integration is exact;
   the remaining radial integrals are numerical and lack an interval certificate. *)
Print[$Version];
gain[w_?NumericQ] := Which[
  w < 0, Indeterminate,
  w <= 1/10, w^2 HypergeometricPFQ[{1/2,1/2,1},{2,2},w^2]/4,
  w > 10, w-1+w gain[1/w],
  True, 2(1+w) EllipticE[4 w/(1+w)^2]/Pi-1];
negative[a_?NumericQ,b_?NumericQ] := Which[
  a >= b, 0,
  a <= -b, -a,
  True, (Sqrt[(b-a)(b+a)]-a ArcCos[a/b])/Pi];
oneCase[n_Integer, coefficient_, eta_, goal_:18] := Module[
  {b, h, massTail, diag, cross, j, neg, dd, aa, pts, split, pp=65, s},
  b = SetPrecision[coefficient, pp];
  h[u_?NumericQ] := b (2u)^(n/2);
  massTail = b^2 n!;
  diag[u_?NumericQ] := 1 + massTail (1-2eta)^n LaguerreL[n,2eta u/(2eta-1)];
  cross[u_?NumericQ] := 2 eta^(n/2) h[u];
  j[u_?NumericQ] := Exp[-u] gain[h[u]];
  neg[u_?NumericQ] := Exp[-u] negative[diag[u],cross[u]];
  split = N[(1/(2b))^(2/n)/(2eta),pp];
  pts = Join[{u,0},Sort[DeleteDuplicates[Select[
     Join[{n/4,n/2,n,n+20},Table[split+s,{s,-4,4}]], #>0&]]],{Infinity}];
  aa = NIntegrate[j[u],Evaluate[pts],WorkingPrecision->pp,
    AccuracyGoal->goal+25,PrecisionGoal->goal,MaxRecursion->30,
    Method->{"GlobalAdaptive","SymbolicProcessing"->0}];
  dd = aa(2+aa)-massTail;
  {N[dd/(1+massTail), 9], N[2 NIntegrate[neg[u],Evaluate[pts],
    WorkingPrecision->pp,AccuracyGoal->goal+25,PrecisionGoal->goal,
    MaxRecursion->30,Method->{"GlobalAdaptive","SymbolicProcessing"->0}]/dd,9]}
];
Print["columns: family  L_or_U  n  eta  D_phys  ratio  asymptotic target"];
Do[
  k = Ceiling[l+l^(3/4)];
  b0 = N[Exp[-l]/(2^k k!),65];
  Do[vals = oneCase[2k,b0,eta];
    Print["number ",l," ",2k," ",N[eta,6]," ",vals[[1]]," ",vals[[2]],
      " ",N[(2/Pi) Exp[-(1-eta)l],9]],
    {eta,{1,1-1/l,1-2/l}}],{l,{12,24,48}}];
Do[
  k = Floor[c u0/2];
  vals = oneCase[2k,(2u0)^(-k),1];
  Print["boundary layer ",u0," ",2k," 1 ",vals[[1]]," ",vals[[2]],
    " ",N[2^(2/c)/Beta[1/2,1-1/c],9]],
  {c,{6/5,3/2,9/5}}, {u0,{20,45}}];

Print["sqrt-L witness columns: L  n  D_phys  ratio  L*(ratio-2/Pi)  limiting target"];
Do[
  s0=1;
  k=Ceiling[l+s0 Sqrt[l]];
  vals=oneCase[2k,N[Exp[-l]/(2^k k!),65],1,22];
  Print[l," ",2k," ",vals[[1]]," ",vals[[2]]," ",N[l(vals[[2]]-2/Pi),6],
    " ",N[Pi s0 PDF[NormalDistribution[0,1],s0]/
      (12 CDF[NormalDistribution[0,1],s0]),9]],
  {l,{20,40,80}}];

