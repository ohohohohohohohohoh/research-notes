(* Independent internal states of k photons, one per input, no access to the
   internal labels, ideal unitary F[s,j]=Exp[2 Pi I s j/k]/Sqrt[k]. All
   phases real. For the block embedding D=k n and real n by n matrices with
   operator norm <1; division-free exact real arithmetic. Formal polynomials
   below are checked on unrestricted indeterminates. No error model. *)
Print[$Version];cnt=0;
test[tag_,v_]:=If[TrueQ[v],cnt++;Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]];
coeff[k_]:=Module[{w,ls,pairs,score,u},
 w=Exp[2 Pi I/k];ls=Permutations[Range[k]];pairs=Tuples[ls,2];
 u[v_]:=w^(Range[0,k-1].(v-1))/k^(k/2);
 score[t_]:=u[t[[1]]] Conjugate[u[t[[2]]]];
 Map[FullSimplify[Total[score/@#]]&,GroupBy[pairs,Function[t,t[[1,Ordering[t[[2]]]]]]]]];
p3=coeff[3];Print["36 ordered path pairs, coefficients by relative permutation ",p3];
test["three-port coefficients",And@@KeyValueMap[#2==If[Signature[#1]==1,2/9,-1/9]&,p3]];
test["HOM beamsplitter coefficients",With[{c=coeff[2]},c[{1,2}]==1/2&&c[{2,1}]==-1/2]];
p4=coeff[4];
test["four-port oriented cycle coefficients",p4[{2,3,4,1}]==-3/32&&p4[{4,1,2,3}]==-3/32];
test["cyclic phase exponent",FullSimplify[Sum[j,{j,0,k-1}]==k(k-1)/2,Element[k,Integers]&&k>=3]];
gram={{1,1/2,Exp[-I ph]/2},{1/2,1,1/2},{Exp[I ph]/2,1/2,1}};
triad=gram[[1,2]]gram[[2,3]]gram[[3,1]];
test["Gram determinant",FullSimplify[ComplexExpand[Det[gram]]==(1+Cos[ph])/4,Element[ph,Reals]]];
test["Gram corners",And@@Table[FullSimplify[Det[gram[[ii,ii]]]]==3/4,{ii,Subsets[Range[3],{2}]}]];
test["three Gram ranks",Table[MatrixRank[gram/.ph->q],{q,{0,Pi/2,Pi}}]=={3,3,2}];
test["pair coincidence fixed",(1-(1/2)^2)/2==3/8];
pure=FullSimplify[(2-3/4+4 ComplexExpand[Re[triad]])/9,Element[ph,Reals]];
test["coincidence depends on full phase",FullSimplify[pure==(5+2Cos[ph])/36]];
test["two extreme probabilities and difference",{pure/.ph->0,pure/.ph->Pi,(pure/.ph->0)-(pure/.ph->Pi)}=={7/36,1/12,1/9}];
Print["P111(phi) ",pure];
(* Densities are symmetric with trace one. The full product sees exactly one
   closed path in block order. Proper subcycles carry no phase information. *)
density[mat_,s_,k_]:=Module[{n=Length[mat],e,t},t=Mod[s,k]+1;
  e=SparseArray[{{s,t}->1},{k,k}]//Normal;
  (IdentityMatrix[n k]+KroneckerProduct[e,mat]+KroneckerProduct[Transpose[e],Transpose[mat]])/(n k)];
testcase[k_,n_]:=Module[{mats,dens,dim,eye,prod,trfull,proper,kcycles,s,b,msel,pt,dd},
 dim=k n;mats=Table[Array[h[i],{n,n}],{i,k}];
 dens=Table[density[mats[[j]],j,k],{j,k}];
 prod=Dot@@mats;trfull=Expand[Tr[Dot@@dens]];
 test["symmetric unit trace "<>ToString[{k,n}],And@@(SymmetricMatrixQ[#]&&Tr[#]==1&/@dens)];
 proper=Flatten[Table[Subsets[Range[k],{i}],{i,2,k-1}],1];
 test["all proper cycle traces "<>ToString[{k,n}],And@@Flatten[Table[
   Expand[Tr[Dot@@dens[[Prepend[q,First[p]]]]]]==dim^(1-Length[p]),{p,proper},{q,Permutations[Rest[p]]}]]];
 test["full trace "<>ToString[{k,n}],Expand[trfull-dim^(1-k)-Tr[prod]/dim^k]==0];
 kcycles=Prepend[#,1]&/@Permutations[Range[2,k]];
 test["only orientations of the ring depend on data "<>ToString[{k,n}],And@@Table[
   Expand[Tr[Dot@@dens[[seq]]]-If[MemberQ[{Range[k],Prepend[Reverse[Range[2,k]],1]},seq],trfull,dim^(1-k)]]==0,{seq,kcycles}]];
 If[k==3,
   pt=(2-Sum[Tr[dens[[i]].dens[[j]]],{i,1,2},{j,i+1,3}]+4trfull)/9;
   test["one matrix product from a scalar derivative n="<>ToString[n],
    And@@Flatten[Table[Expand[D[pt,mats[[3,i,j]]]-4 (mats[[1]].mats[[2]])[[j,i]]/(9dim^3)]==0,{i,n},{j,n}]]];
   test["baseline and join sum n="<>ToString[n],Expand[pt-(2-3/dim+4/dim^2)/9-
     4 Sum[mats[[1,i,j]]mats[[2,j,l]]mats[[3,l,i]],{i,n},{j,n},{l,n}]/(9dim^3)]==0]]];
Do[testcase@@par,{par,{{3,2},{3,3},{4,2},{5,2}}}];
test["trace amplitude scaling",FullSimplify[4n/(9(3n)^3)==4/(27(3n)^2),n>0]];
Print["DONE ",cnt," optical and cycle arithmetic checks"];Exit[0];
