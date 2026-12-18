(* A_ij,B_jk in {0,1}; i,j,k in 0..31 in the files, 1..32 internally.
   T_ijk=A_ij B_jk. Subrank uses separate linear maps over C; the binary
   coefficient matrices have the same ranks over Q and C. Product alphabets
   use Cartesian powers. Combinatorial selections are not linear mixing.
   LP-proposed basis distributions are checked over exact rational numbers.
   Run at project root after seams.py and labels.py. *)
Print[$Version];cnt=0;
test[tag_,v_]:=If[TrueQ[v],cnt++;Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]];
get[name_]:=Import[FileNameJoin[{"data",name<>".json"}],"RawJSON"];
z=get["seams"];p=get["seams_proof"];lab=get["labels"];
matrix[rows_]:=Table[Boole[MemberQ[rows[[i]],j-1]],{i,32},{j,32}];
rank[mat_,cols_]:=If[cols==={},0,MatrixRank[mat[[cols]]]];
valid[mat_,base_,pool_,d_,mixture_]:=And@@Table[
  With[{which=1+mix[[1]]},SubsetQ[pool,which]&&Length[which]==d&&
   rank[mat,Join[base,which]]==rank[mat,base]+d],{mix,mixture}];
dist[w_,d_]:=Total[Table[With[{v=1+u[[1]],mass=u[[2]]/u[[3]]},Table[Boole[MemberQ[v,j]]mass/d,{j,32}]],{u,w}]];
powers[blocks_,n_]:=Total[Min@@(Times@@#)&/@Tuples[blocks,n]];
testdiag[l_,r_,triples_]:=With[{sel=Transpose[triples]+1},
  l[[sel[[1]],sel[[2]]]]==IdentityMatrix[Length[triples]]&&
  r[[sel[[2]],sel[[3]]]]==IdentityMatrix[Length[triples]]];
tritest[mat_,pairs_]:=With[{sel=Transpose[pairs]+1},With[{out=mat[[sel[[2]],sel[[1]]]]},
 LowerTriangularize[out]==out&&Union[Diagonal[out]]=={1}]];
Do[
 {aa,bb}=matrix/@z["seams"][name];lt=Transpose[aa];rt=bb;
 rec=p[name];flag=rec["flag"];blocks=rec["blocks"];active=Flatten[(1+#["middle"])&/@flag];
 test["live middle support "<>name,Sort[active]==Select[Range[32],Total[lt[[#]]]Total[rt[[#]]]>0&]];
 test["weakly increasing slopes "<>name,OrderedQ[(First[#]/Last[#])&/@blocks]];
 test["input triples "<>name,Total[Flatten[aa.bb]]==rec["nonzero"]];
 Do[
   current=flag[[i]];pre=Flatten[(1+#["middle"])&/@Take[flag,i-1]];
   post=Flatten[(1+#["middle"])&/@Drop[flag,i]];pool=1+current["middle"];
   {a,b}=blocks[[i]];key=name<>"."<>ToString[i];
   test["quotient ranks "<>key,rank[lt,Join[pre,pool]]-rank[lt,pre]==a&&
        rank[rt,Join[post,pool]]-rank[rt,post]==b];
   left=current["left_bases"];right=current["right_bases"];
   test["every quotient basis "<>key,valid[lt,pre,pool,a,left]&&valid[rt,post,pool,b,right]];
   test["exact matched probabilities "<>key,dist[left,a]==dist[right,b]&&Total[dist[left,a]]==1&&
     Min[(#[[2]]/#[[3]])&/@Join[left,right]]>0],
   {i,Length[flag]}];
 test["first five powers "<>name,Table[powers[blocks,j],{j,5}]==rec["Q"]];
 test["one-copy labels are diagonal "<>name,testdiag[aa,bb,lab[name]["one_copy"]]];
 test["double-copy labels are diagonal "<>name,
  testdiag[KroneckerProduct[aa,aa],KroneckerProduct[bb,bb],lab[name]["two_copies"]]];
 test["two independent triangular choices "<>name,tritest[aa,lab[name]["triangular"][[1]]]&&
  tritest[Transpose[bb],lab[name]["triangular"][[2]]]&&
  Sort[lab[name]["triangular"][[1,All,1]]]==Sort[lab[name]["triangular"][[2,All,1]]]];
 (* Independent finite-field lower witnesses. Nonzero minors modulo 1009
    are nonzero over C. Integer diagonals are deterministic. *)
 test["prime check",PrimeQ[1009]];
 Do[leftProd=If[k==1,aa,KroneckerProduct[aa,aa]];rightProd=If[k==1,bb,KroneckerProduct[bb,bb]];
   scalars=Table[PowerMod[17,j^2+31j,1009],{j,1,32^k}];
   mm=leftProd.(scalars rightProd);
   rk=MatrixRank[mm,Modulus->1009];Print["n=",k," tol=",name," rank=",rk];
   test["contraction lower "<>name<>"."<>ToString[k],rk==rec["Q"][[k]]],{k,2}],
 {name,{"2","4"}}];
g[t_]:=Total[(First[#]^t Last[#]^(1-t))&/@p["4"]["blocks"]];
test["four-block formula",FullSimplify[g[t]==4(1/2)^t+3(2/3)^t+12+2 2^t,Element[t,Reals]]];
test["convexity (one nonconstant summand)",FullSimplify[D[a0^v b0^(1-v),{v,2}]==a0^v b0^(1-v)(Log[a0]-Log[b0])^2,a0>0&&b0>0&&Element[v,Reals]]];
test["derivative endpoints",FullSimplify[g'[0]<0&&g'[1]>0]];
root=t/.FindRoot[g'[t]==0,{t,4/5},WorkingPrecision->50];
Print["four-centimeter minimizer & capacity ",N[{root,g[root]},15]];
test["stationary point numeric",Abs[g'[root]]<10^-32&&Abs[g[root]-19.9480025285001]<10^-12];
(* Independent multinomial expansion of the n=32 value in the figure. *)
q32=Sum[With[{ll=32-i-j-hh},
 Multinomial[i,j,hh,ll] Min[2^(i+j)12^hh 4^ll,4^i 3^j 12^hh 2^ll]],
 {i,0,32},{j,0,32-i},{hh,0,32-i-j}];
test["32-fold subrank",q32==217886072058803593351174589363092888125440&&
 (195803/10000)^32<q32<(195804/10000)^32];
test["rational parameter rigorous bound",FullSimplify[g[9/11]<1994801/100000]];
test["two-centimeter all powers",FullSimplify[Sum[Binomial[n,j]9^j,{j,0,n}]==10^n,n>=1&&Element[n,Integers]]];
test["pair strictly beats two individual codes",Length[lab["2"]["two_copies"]]>6^2&&Length[lab["4"]["two_copies"]]>8^2];
test["fixed order sum bins",Expand[(n (m-1)+1)^2-(n m-n+1)^2]==0];
test["subexponential number of bins",Limit[Log[(n(15-1)+1)^2]/n,n->Infinity]==0];
test["bounded entropy squeeze",FullSimplify[Log[x^s y^(1-s)]==s Log[x]+(1-s)Log[y],x>0&&y>0&&0<=s<=1]];
Print["DONE ",cnt," compatibility tensor checks"];Exit[0];
