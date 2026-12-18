(* Three-track score. Alphabet Z/5Z. Every beat contains each ordered pair
   of the first two symbols once. A fresh uniform random order would make
   the whole ordered pair sequence identically distributed in each case.
   The audio player uses reproducible fixed shuffles, not cryptography.
   Sample rate 48000 Hz, N=1152 samples per grain, q=5 choices, no noise.
   Discrete periodic Hann window on samples 0..N-1. Internal beat pitch label s.
   Complex tensor entries when Fourier factored. *)
Print[$Version];cnt=0;
test[tag_,v_]:=If[TrueQ[v],cnt++;Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]];
words[s_]:=Flatten[Table[{a,b,Mod[s-a-b,5]},{a,0,4},{b,0,4}],1];
test["all pairs once in every key",And@@Flatten[Table[Sort[words[s][[All,ab]]]==Tuples[Range[0,4],2],{ab,Subsets[Range[3],{2}]},{s,0,4}]]];
test["three-party recovery",And@@Table[Union[Mod[Total/@words[s],5]]=={s},{s,0,4}]];
test["disjoint supports for distinct notes",Length[Union[Join@@Table[words[s],{s,0,4}]]]==125];
matrix[s_]:=Table[Boole[Mod[a+b+c-s,5]==0],{a,0,4},{b,0,4},{c,0,4}];
test["rank witness all labels",And@@Table[With[{m=ArrayReshape[matrix[s],{5,25}]},m.Transpose[m]==5 IdentityMatrix[5]],{s,0,4}]];
test["every two-party marginal has rank one",And@@Table[MatrixRank[Total[matrix[s]]]==1,{s,0,4}]];
cyclo=1+x+x^2+x^3+x^4;
test["Fourier tensor decomposition",And@@Table[
 PolynomialRemainder[Sum[x^Mod[j t,5],{j,0,4}]-5Boole[t==0],cyclo,x]==0,{t,0,4}]];
test["linear inverse both sides",And@@Flatten[Table[
 PolynomialRemainder[Sum[x^Mod[j(a-b),5],{j,0,4}]-5Boole[a==b],cyclo,x]==0,{a,0,4},{b,0,4}]]];
test["periodic Hann tones, exact sidebands",FullSimplify[
 (1-Cos[t])Sin[k t+p]/2==Sin[k t+p]/2-Sin[(k-1)t+p]/4-Sin[(k+1)t+p]/4,
 Element[{p,t,k},Reals]]];
ks=Flatten[Table[start+2j,{start,{6,17,28}},{j,0,4}]];
test["pilot centers separated",Min[Differences[ks]]>=2&&Min[ks]>1&&Max[ks]<1152/2-1];
test["no center aliases",Intersection[ks,Mod[Join[ks-1,ks+1,-ks,-ks+1,-ks-1],1152]]=={}];
test["timing at 48 kHz",1152/48000==3/125&&25*1152/48000==3/5&&8*25*1152/48000==24/5];
test["PCM headroom",3(29/200)<1&&1152/(2*32767)<1152(29/200)/8];
Print["carrier center frequencies Hz ",(48000/1152)ks];
Print["DONE ",cnt," audio score checks"];Exit[0];
