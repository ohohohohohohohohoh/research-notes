(* Real dimensionless normalized coordinates (t,z1,z2), r=2 lambda.
   0<r<=1 except in the final prism check; d is the positive stationary
   root, 1/8<d<1/6. B acts on integer column coefficients. *)
ClearAll["Global`*"];
Print[$Version];
ok[label_,expr_]:=(Print[label," = ",expr];If[!TrueQ[expr],Exit[1]]);
f[r_,u_]:=(6-2r+r u)(2-r u+2r u^2)/4;
quad=3r d^2+(12-5r)d+r-2;
g=f[r,d];
region=0<r<=1 && 1/8<d<1/6 && quad==0;
all[expr_]:=With[{q=region&&!expr},Resolve[Exists[{r,d},q],Reals]===False];
ok["rational-cell target strictly exceeds critical value",
 all[f[r,1/6]>g && 3-r>f[r,1/6]]];
rem=Factor[f[r,u]-g - r(12-5r+2r(u+2d))(u-d)^2/4-r(u-d)quad/2];
ok["exact tangent-cubic gap",rem===0];
b={{1,(1+d)/2,(1-d)/2},{-r d,2-r(1+d)/2,1-r/2},
   {r d,1-r/2+r d,2-r(1-d)/2}};
ok["oriented covolume",Expand[Det[b]-g]===0 && all[g>0]];
hex={{1,0},{1,1},{0,1},{-1,0},{-1,-1},{0,-1}};
plane=Select[Partition[#,2]& /@ Tuples[Range[-1,1],4],
  Sort[hex.Transpose[#]]===Sort[hex]&];
lift[s_,p_]:=Join[{{s,0,0}},Prepend[#,0]& /@ p];
group=Flatten[Table[lift[s,p],{s,{-1,1}},{p,plane}],1];
ok["cap-preserving linear body group",Length[plane]===12 && Length[group]===24];
coeff=Join[IdentityMatrix[3],{{0,1,-1},{-1,0,1},{1,-1,0}}];
times=Expand[coeff.b[[1]]];
ok["only the first contact pair meets the two caps",
  times[[1]]===1 && all[And@@(Abs[#]<1& /@Rest[times])]];
axis={-1,1};
capfix=Select[group,#[[2;;,2;;]].axis===#[[1,1]]axis&];
reflect=lift[1,{{0,-1},{-1,0}}];
move={{1,1,1},{0,0,-1},{0,-1,0}};
ok["at most four stabilizers from the unique cap contact",
  Sort[capfix]===Sort[{IdentityMatrix[3],-IdentityMatrix[3],reflect,-reflect}]];
ok["both generators are actual lattice stabilizers",
  Expand[reflect.b-b.move]===ConstantArray[0,{3,3}] && Det[move]===-1 &&
  move.move===IdentityMatrix[3]];
Print["number of distinct optimal lattices in fixed body coordinates = ",Length[group]/Length[capfix]];
euclid=Select[group,Transpose[#].#===IdentityMatrix[3]&];
metric={{2,0,0},{0,2,-1},{0,-1,2}};
ok["affine-regular hexagon metric",And@@(Transpose[#].metric.#===metric& /@ group)];
double[s_]:=DeleteDuplicates[Flatten[Table[e.s.h,{e,euclid},{h,capfix}],1]];
doubleCosets=DeleteDuplicates[Sort[double[#]]& /@group];
doubleCounts=Sort[Length /@ doubleCosets]/Length[capfix];
rotation=lift[1,{{1,-1},{1,0}}];
ok["ordinary coordinate-Euclidean group and its two oriented-lattice orbits",
 Length[euclid]===8 && doubleCounts==={2,4} && MemberQ[group,rotation] &&
 FreeQ[double[IdentityMatrix[3]],rotation,{1}]];
third=d/.First[Solve[(quad/.r->1/2)==0 && 1/8<d<1/6,d,Reals]];
last=d/.First[Solve[(quad/.r->1)==0 && 1/8<d<1/6,d,Reals]];
gmid=RootReduce[f[1/2,third]]; gend=RootReduce[f[1,last]];
ok["quarter: strict separation from seven contacts",TrueQ[3>gmid]];
ok["pure calibration: strict separation from isolated seven-contact case",
  TrueQ[2>gend] && RootReduce[gend-(901-61Sqrt[61])/216]===0];
Print["special {lambda,stationary coordinate,det,seven-contact gap}: ",
  InputForm[FullSimplify[{{1/4,third,gmid,3-gmid},{1/2,last,gend,2-gend}}]]];
prism={{1,alpha,beta},{0,2,1},{0,1,2}};
ok["two free shears at lambda zero",Det[prism]===3];
ok["no nonzero transverse coefficient in the open hexagon at lambda zero",
  Resolve[Exists[{p,q}, (p!=0||q!=0)&&Abs[2p+q]<2&&Abs[p+2q]<2&&Abs[p-q]<2],Integers]===False];
Print["All rigidity, stabilizer and endpoint checks passed."];
