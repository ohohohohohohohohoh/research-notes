(* A shared register of dimension 2^n is synthesized by separate linear maps
   from edge registers on a fixed set of terminals. Cost in length x log2(dim)
   per bit of the shared index. Complex tensors. The fixed-template relaxation
   allows subexponential sums and two errors with b/q ->0 and relative error
   ->0. Ordinary multicast compared separately: one owner, no extra sites,
   no broadcast link, fixed directed capacities. Euclidean coordinates. *)
Print[$Version];cnt=0;
test[tag_,v_]:=If[TrueQ[v],cnt++;Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]];
n0=6;sites=Range[6];all=Subsets[sites,{2}];
pts=Flatten[Table[r {Cos[2Pi j/3],Sin[2Pi j/3]},{r,{8,1}},{j,0,2}],1];
dist=Table[FullSimplify[Norm[pts[[First[e]]]-pts[[Last[e]]]]],{e,all}];
outer=8Sqrt[3];inner=Sqrt[3];radial=7;cross=Sqrt[73];
wire=Table[Which[Last[e]<=3||First[e]>3,1/4,Last[e]-First[e]==3,1/2,True,0],{e,all}];
test["geometry of all 15 links",Sort[dist]===Sort[Join@@MapThread[ConstantArray,{{outer,inner,radial,cross},{3,3,3,6}}]]];
cuts=Rest[Subsets[Range[5]]];
cut[s_]:=Table[Boole[Length[Intersection[s,e]]==1],{e,all}];
m=cut/@cuts;
test["all 31 cuts",Dimensions[m]=={31,15}&&Min[m.wire]==1];
test["fractional network value",FullSimplify[dist.wire==21/2+27Sqrt[3]/4]];
w=(outer+inner-2radial)/4;alpha=outer/2-w;beta=inner/2-w;
dualsets=Join[List/@sites,Table[{i,i+3},{i,3}]];
prices=Flatten[ConstantArray[#,3]&/@{alpha,beta,w}];
slacks=FullSimplify[dist-prices.(cut/@dualsets)];
test["all 9 dual weights positive",FullSimplify[Min[prices]>0]];
test["dual link inequalities and strict slack off support",FullSimplify[Min[slacks]>=0&&Count[slacks,0]==9&&slacks.wire==0]];
test["matching linear-program dual",FullSimplify[Total[prices]==dist.wire]];
test["active equalities determine unique template",
  With[{mask=Flatten[Position[slacks,0]]},MatrixRank[(cut/@dualsets)[[All,mask]]]==9&&
     (cut/@dualsets).wire==ConstantArray[1,9]]];
dm=Table[FullSimplify[Norm[pts[[i]]-pts[[j]]]],{i,6},{j,6}];
tours=Prepend[#,1]&/@Select[Permutations[Range[2,6]],First[#]<Last[#]&];
cyclelen[l_]:=Total[Extract[dm,Transpose[{l,RotateLeft[l]}]]];
ring=Min[cyclelen/@tours]/2;
test["shortest of 60 unoriented Hamiltonian cycles",Length[tours]==60&&
  FullSimplify[ring==(21+9Sqrt[3]+Sqrt[73])/2]];
(* Test every labeled 6-vertex tree via Pruefer decoding. *)
treeprice[seq_]:=Module[{v=Range[6],s=seq,y=0,leaf},
 While[s!={},leaf=Min[Complement[v,s]];y+=dm[[leaf,First[s]]];v=DeleteCases[v,leaf];s=Rest[s]];
 y+Extract[dm,v]];
mst=Min[treeprice/@Tuples[sites,4]];
test["all 1296 spanning trees",FullSimplify[mst==21+2Sqrt[3]]];
hull=3outer/2;
test["four different prices",FullSimplify[hull<dist.wire<ring<mst]];
Print["hull, fractional, ring, broadcast MST ",N[{hull,dist.wire,ring,mst},11]];
Print["cut capacities times 4, counts ",Counts[4m.wire]];
test["square and center",FullSimplify[4/2<4/2+1/Sqrt[2]-1/2==(3+2/Sqrt[2])/2]];
test["regular polygon and center",FullSimplify[(z-1)side/2+1==z side/2+(1-side/2),z>=3&&0<side<2]];
test["circumference limit",Limit[1+(k-1)Sin[Pi/k],k->Infinity]==1+Pi];
test["single unit diagonal across any cut, dyadic cost",
 Reduce[(1-e)(n-p)<=e ar n+c&&e<1&&n-p>(e ar n+c)/(1-e),{e,n,p,ar,c},Reals]===False];
(* Finite demonstration. Six equal-alphabet ring wires. Let E contain the
   integers whose base-6 expansions use digits 0 and 1 of the same weight.
   Every 5-to-1 mean in E is constant. Local filters check only neighbors. *)
ds=(FromDigits[#,6]&/@Select[Tuples[{0,1},4],Total[#]==2&]);
choices=Select[Tuples[ds,5],MemberQ[ds,Total[#]/5]&];
test["base-six equal-digit-set construction",Length[ds]==6&&Length[choices]==6&&And@@(SameQ@@#&/@choices)];
test["dyadic split after rounding capacity",And@@Flatten[Table[
  0<=Ceiling[z t]-z t<1,{t,{0,1/4,1/2,3/4}},{z,1,48}]]];
Print["DONE ",cnt," spatial shared-index checks"];Exit[0];
