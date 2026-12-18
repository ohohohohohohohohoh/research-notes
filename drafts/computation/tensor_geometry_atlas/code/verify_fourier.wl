(* N=2^m, m>=1. One sample and one requested transform coefficient per leaf.
   Each input is an arbitrary element of a field F_q containing a primitive
   Nth root of unity. Fixed directed capacities, total field symbols.
   Unit edge lengths, leaves as terminals, maximum vertex degree 3.
   F_17,N=16 or F_97,N=32 in finite checks. All interval variables real.
   Checks below are algebraic components, not a machine proof of the whole theorem. *)
Print[$Version];cnt=0;
test[tag_,v_]:=If[TrueQ[v],cnt++;Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]];
f[n_,s_]:=s-Floor[s^2/n];
test["pivot average",Simplify[Sum[s/n,{i,1,s}]==s^2/n,Element[{n,s},Integers]&&1<=s<=n]];
test["opposite directions",FullSimplify[(n-s)-(n-2s+u)==s-u]];
test["pivot count symmetric",And@@Flatten[Table[With[{n=2^h},Table[f[n,i]==f[n,n-i],{i,1,n-1}]],{h,1,8}]]];
test["small cut powers",FullSimplify[Implies[n>a^2&&a>=1,0<a^2/n<1],Element[{a,n},Reals]]];
test["half-grid Fourier butterfly",Expand[(x+w y)+(x-w y)]==2x&&Expand[(x+w y)-(x-w y)]==2 w y];
(* U(n,s) is the piecewise linear interpolation through (a,n/a) and (2a,n/(2a)). *)
u0[n_,s_,a_]:=(n/(2a^2))(3a-s);
test["support interpolation anchors",FullSimplify[{u0[n,a,a],u0[n,2a,a]}=={n/a,n/(2a)},a>0]];
test["even odd support induction",Simplify[u0[n,s,a]==2u0[n/2,s,a]&&u0[n,s,a]==u0[n/2,s/2,a/2],a>0]];
test["support excludes subcritical central interval",FullSimplify[u0[2a^2,s,a]>s,a>0&&a<=s<3a/2]];
test["rank at odd-log central interval by chord",
 Reduce[a>=2&&3a/2<=s<2a&&s-1<s-2(s-a)/a,{a,s},Reals]===False];
test["interpolated rank at odd-log middle endpoints",
 Simplify[{s-2(s-a)/a/.s->a,s-2(s-a)/a/.s->2a}=={a,2a-2},a>0]];
test["quadratic dominates chord",
 Simplify[(s-s^2/n)-((2a-s)(a-a^2/n)+(s-a)(2a-4a^2/n))/a==(s-a)(2a-s)/n,a>0&&n>0]];
test["slope increment of branch bound",
 FullSimplify[((2(2h+u)+v)-(2h+u))/a-((2h+u)-h)/(a/2)==(v-u)/a,a>0]];
test["centroid linearization",Simplify[3((2h1+h2)/3)==2h1+h2]];
test["thresholds of rank chord by enumeration",
 And@@Flatten[Table[With[{n=2^m,a=2^j},
  Table[Max[f[n,s],If[u0[n,s,a]>s,s,0]]>=((2a-s)f[n,a]+(s-a)f[n,2a])/a,
   {s,a,2a}]],{m,2,11},{j,0,m-2}]]];
test["nondecreasing rank at powers",And@@Flatten[Table[
  Table[f[2^m,2^j]<=f[2^m,2^(j+1)],{j,0,m-2}],{m,2,18}]]];
cost[m_]:=With[{n=2^m},2(f[n,n/2]+Sum[n/2^j f[n,2^j],{j,0,m-2}])];
regular[m_]:=(2m-1)2^m;
test["optimal tree costs",Table[cost[m],{m,1,12}]=={2,10,36,96,256,624,1504,3488,8000,17984,40064,88192}];
test["contiguous tree and savings",regular[4]==112&&regular[10]==19456&&1-cost[4]/regular[4]==1/7&&1-cost[10]/regular[10]==23/304];
(* Independent tree-DP test. Root at one labeled leaf, include the edge to the parent. *)
dp[n_]:=Module[{v=ConstantArray[0,n]},
 v[[1]]=1;Do[v[[j]]=f[n,j]+Min[Take[v,j-1]+Reverse[Take[v,j-1]]],{j,2,n-1}];2 v[[n-1]]];
test["any shape DP agrees",And@@Table[dp[2^m]==cost[m],{m,1,10}]];
Do[
  {dim,prime}=pair;w=PowerMod[PrimitiveRoot[prime],(prime-1)/dim,prime];
  test["primitive root N="<>ToString[dim],MultiplicativeOrder[w,prime]==dim];
  mat=Table[PowerMod[w,i j,prime],{i,0,dim-1},{j,0,dim-1}];
  test["invertible Fourier matrix N="<>ToString[dim],MatrixRank[mat,Modulus->prime]==dim];
  test["all dyadic blocks in two placements N="<>ToString[dim],And@@Flatten[Table[
   With[{s=2^j},Table[
     With[{con=Range[i s+1,(i+1)s],res=Range[i+1,dim,dim/s]},
      MatrixRank[mat[[Complement[Range[dim],con],con]],Modulus->prime]==s&&
      MatrixRank[mat[[Complement[Range[dim],res],res]],Modulus->prime]==f[dim,s]],
     {i,0,dim/s-1}]],{j,0,Log[2,dim]-1}]]],
 {pair,{{16,17},{32,97}}}];
Print["cost and ordinary at powers of two ",Table[{2^m,cost[m],regular[m]},{m,1,12}]];
Print["DONE ",cnt," Fourier checks"];Exit[0];
