(* Inputs are nonnegative integer symbol counts. Real ratios refer to fixed
   calibration scenarios and a positive per-scenario optimum. No time units.
   Run from the project root, which contains the data folder. *)
Print[$Version];cnt=0;
test[tag_,v_]:=If[TrueQ[v],cnt++;Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]];
folder="data";
get[name_]:=Import[FileNameJoin[{folder,name<>".json"}],"RawJSON"];
rp=get["robust"];pp=get["plans"];ff=get["fourier_trees"];vv=get["independent"];
test["unlabeled partitions",16!/(4!)^5==2627625==rp["n"]];
test["independent splits",Binomial[15,7]Binomial[7,3]^2==3 rp["n"]==vv["partitions_with_repeats"]];
test["same optima",Values[rp["oracle"]]==vv["minima"]];
items=rp["relocation"];tags={"cn_fit","code","single"};
comps=Table[With[{c=r["actual"]},{r["moves"],Max[Table[c[t]/rp["oracle"][t],{t,tags}]],c["cn_test"]}],{r,items}];
test["move frontier",comps[[All,1]]=={0,2,3,4,5,6,7,8}&&And@@Thread[Differences[comps[[All,2]]]<0]];
test["exact regret factors",comps[[All,2]]=={7946/4471,2944/2069,6241/4471,6020/4471,2580/2069,2422/2069,2394/2069,2352/2069}];
test["holdout values",comps[[{1,6,8},3]]=={11388,12079,12859}];
test["holdout screening",Table[pp["modes"]["star4"]["cn_fit"][v]["real"]["cn_test"],{v,{"2","4","6","8"}}]=={11569,11388,11388,11388}];
test["code screening",Table[pp["modes"]["star4"]["cn_fit"][v]["real"]["code"],{v,{"2","4","6","8"}}]=={7415,7946,7946,7946}];
test["mixing scenarios preserves guarantee",Expand[r(s a+t b+u c)-(s x+t y+u z)-(s(r a-x)+t(r b-y)+u(r c-z))]==0];
Print["{moved, excess percent, holdout} ",Table[{v[[1]],N[(v[[2]]-1)100,7],v[[3]]},{v,comps}]];
test["tree count",27!!==213458046676875==Last[ff]["trees"]];
test["exact minimizer count and savings",Last[ff]["optimal_trees"]==243&&Last[ff]["minimum"]==96&&Last[ff]["contiguous"]==112];
test["3-photon polarization construction",
 And@@Table[With[{v={{1,0},{1,1}/Sqrt[2],{1,I sign}/Sqrt[2]}},
 With[{g=Conjugate[v].Transpose[v]},And@@Flatten[Table[Abs[g[[i,j]]]^2==1/2,{i,1,2},{j,i+1,3}]]&&g[[1,2]]g[[2,3]]g[[3,1]]==(1+I sign)/4]],
 {sign,{-1,1}}]];
test["optimal three-port sector probabilities",
 FullSimplify[Table[(1+2 Re[(1+I)/4 Exp[2Pi I j/3]])/3,{j,0,2}]=={1/2,(3-Sqrt[3])/12,(3+Sqrt[3])/12}]];
test["spectral lower examples four-agent selection",Binomial[8,4]/2==35&&2^4/4==4&&35-8==27];
test["legal support for exact cut parity examples",Reduce[n>=2&&2<=k<=n-s&&1<=s<=n/2&&1<=rr<=s&&n<k+rr,{n,k,s,rr},Reals]===False];
test["HOM rates in the optimum",(1-1/2)/2==1/4&&FullSimplify[(1/2+Sqrt[3]/12)100>64]];
Print["DONE ",cnt," empirical accounting checks"];Exit[0];
