(* Unknown nonnegative traffic weights w_S, |S|>=2. A query partitions a
   fixed set of labeled sites into two or three nonempty parts. In this model
   the meter sums w_S times (# parts meeting S minus one). All exact counts.
   Complex tensors for the symmetrization, log base 2. *)
Print[$Version];cnt=0;
test[tag_,v_]:=If[TrueQ[v],cnt++;Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]];
cost[s_,rooms_]:=Count[rooms,r_/;Intersection[s,r]=!={}]-1;
x=Tuples[{0,1},3];v6=Range[6];ev[code_]:={1,3,5}+code;
traces=Table[ev/@Select[x,Mod[Total[#],2]==par&],{par,0,1}];
bin=({#,Complement[v6,#]}&)/@Rest[Subsets[Range[5]]];
read[s_,rows_]:=Total[Table[cost[t,s],{t,rows}]];
test["all pair counts",And@@Table[
 Count[traces[[1]],t_/;SubsetQ[t,p]]==Count[traces[[2]],t_/;SubsetQ[t,p]],{p,Subsets[v6,{2}]}]];
test["all 31 binary cuts",Length[bin]==31&&And@@Table[read[b,traces[[1]]]==read[b,traces[[2]]],{b,bin}]];
parts={{1},{3,5},{2,4,6}};
test["one ternary partition",Table[read[parts,t],{t,traces}]=={4,5}];
pt=Table[Count[cost[#,parts]&/@t,v],{t,traces},{v,1,2}];
test["two- and three-room tasks",pt=={{4,0},{1,2}}];
forms={d0==2p+3t,z==9p/4+3t};
sol=First[Solve[forms,{p,t}]];
test["recover all counts from asymptotic rank",Simplify[({p,t,p+2t}/.sol)=={4(z-d0),3d0-8z/3,2d0-4z/3}]];
test["rank and copies decouple",pt.{{2,9/4,1},{3,3,2}}=={{8,9,4},{8,33/4,5}}];
test["geometric recurrence upper",FullSimplify[
 (w^(n+1)+r (w^(n+1)-1)/(w-1))==w(w^n+r(w^n-1)/(w-1))+r,
 w>1&&r>=1&&Element[n,Integers]&&n>=0]];
test["equality when no asymptotic gain",Simplify[1+(j+1)r==1+j r+r]];
(* Each occupancy type of three rooms. *)
test["indicator identity",And@@Table[
 cost[t,{{1},{2,3}}]+cost[t,{{2},{1,3}}]-cost[t,{{1},{2},{3}}]==
 Boole[SubsetQ[{1,2},t]]-Boole[SubsetQ[{1},t]]-Boole[SubsetQ[{2},t]],{t,Rest[Subsets[Range[3]]]}]];
sub=Subsets[v6,{2,6}];
tern=({{First[#]},Rest[#],Complement[v6,#]}&)/@Subsets[Range[5],{2,5}];
eq=Table[cost[s,a],{a,Join[bin,tern]},{s,sub}];
test["number of measurements",Dimensions[eq]=={57,57}&&Length[tern]==26];
test["integer inverse",MatrixRank[eq]==57&&Abs[Det[eq]]==1];
test["all binary cuts independent",MatrixRank[Take[eq,31]]==31];
test["factor counts",FullSimplify[(2^(n-1)-1)+(2^(n-1)-n)==2^n-n-1]];
test["possible eight-site masks",Binomial[128,8]==1429702652400&&10125+11942==22067];
test["inclusion exclusion for short side",And@@Flatten[Table[
 Sum[(-1)^(j+1)Binomial[u,j],{j,1,s}]-Binomial[u,k]==Boole[0<u<k],
 {k,2,12},{s,1,8},{u,0,Min[k,s]}]]];
(* Fixed side size s<=n/2 and k<=n-s. Threshold r=Min[s,2Floor[k/2]].
   One opposite pair per bit of a parity example. When r<k add k-r
   permanently selected outsiders. A cut is split iff 0<weight<k. *)
test["sharp order obstruction on bounded blocks",And@@Flatten[Table[
 With[{r=Min[s,2Floor[k/2]]},
  Abs[Sum[(-1)^j Binomial[r,j] Boole[0<j<k],{j,0,r}]]==If[r==k,2,1]],
 {k,2,24},{s,1,24}]]];
test["sparse and full readings at sixteen sites",2^16-16-1==65519&&1115+1126==2241];
Print["57 x 57 incidence matrix determinant ",Det[eq]];
Print["DONE ",cnt," tomography checks"];Exit[0];
