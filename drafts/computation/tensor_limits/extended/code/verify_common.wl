(* One shared task, all data in [-1,1]^d, d>=1 integer (demo d=128).
   E=128 public groups of m=32 samples, Euclidean h=128,
   q_j=sqrt(h)e_j, k_i=log(128)e_i, exact real softmax, denominator 8160.
   Allowed uniform error 0<=eps<=1/10000, continuous local cell updates.
   A second task uses the unnormalized numerators mod 2^v, v>=8 integer,
   exact integer words. Full setup in the report, pp.23-26.
   Costs s,r,w,W are nonnegative integers in whole d-word units.
   Prices a,b,c real nonnegative. No scheduling, overhead or FLOP charges. *)
Print[$Version];checks=0;
check[tag_,val_]:=(checks++;If[TrueQ[val],Print["PASS ",tag],Print["FAIL ",tag," ",val];Exit[1]]);
n=128;m=32;t=n m;g=127;den=m (g+n);err=1/10000;
id=IdentityMatrix[n];j1=ConstantArray[1,{n,n}];a0=g id+j1;
check["legal queries and keys",Log[128]<Sqrt[n]&&Exp[Log[128]]==128&&den==8160];
check["softmax row mass and integer magnitudes",Total/@a0==ConstantArray[255,n]&&128<2^8];
ainv=(id-j1/(g+n))/g;
check["full inverse",ainv.a0==id&&a0.ainv==id];
check["full determinant",Det[a0]==g^(n-1)(g+n)&&OddQ[Det[a0]]];
m2={{g+1,1},{1,1}};m3={{g+1,1,1},{1,g+1,1},{1,1,1}};
check["two and three restricted determinants",Det[m2]==g&&Det[m3]==g^2&&And@@(OddQ[Det[#]]&/@{m2,m3})];
check["mixed restrictions are actual submatrices",
 a0[[{1,3},{1,2}]]==m2&&a0[[{1,2,4},{1,2,3}]]==m3];
inf[q_]:=Max[Total/@Abs[q]];
invnorm={1,inf[ainv],inf[Inverse[m2]],inf[Inverse[m3]]};
check["all max-row inverse norms",invnorm=={1,1/85,129/127,131/127}];
check["uniform error leaves every cut distinguishable",And@@Thread[1/(den invnorm)>err]];
Print["cut half-separations ",1/(den invnorm)," approx ",N[1/(den invnorm),9]];
check["initial rank inversion mod 256",Mod[Inverse[a0,Modulus->256].a0,256]==id];
check["star counting constants",n>4&&n-1-2>2&&n-1>=3];
(* Verify supporting inequalities for all admissible integral read limits
   independently of the cut proof. q stands for the allowed peak reads.
   u is the number of groups containing some single-cell update. *)
ww[1]=n t;ww[n]=t;
ww[q_Integer]:=If[q<=n/2,2t-m(q-2),2t-m(q-1)];
rows=Table[ww[q],{q,n}];
check["write totals at breakpoints",rows[[{1,2,3,16,32,64,65,127,128}]]==
 {524288,8192,8160,7744,7232,6208,6144,4160,4096}];
check["strictly decreasing tradeoff",Max[Differences[rows]]<0];
check["ordinary singleton bound at every legal boundary",
 And@@Flatten[Table[2t-m u>=ww[q],{q,2,n-1},{u,0,If[q<=n/2,q-2,q-1]}]]];
check["last difficult singleton case has enough spare leaves",
 And@@Table[(n-(q-1))>=65&&n-2(q-1)>=2,{q,2,n/2}]];
check["forced expensive groups strengthen the bound",
 And@@Table[2t-m(q-1)+m(n-2(q-1))>ww[q],{q,2,n/2}]];
check["pair construction has enough hosts",
 And@@Table[1<=n-(q-1)<=q-1,{q,n/2+1,n-1}]];
check["recover pivot from stored pair",Simplify[(xi+xp)-xp==xi]];
check["no r between 2 and 128 beats the chord",And@@Table[ww[q]>=2t-(q-2)t/(n-2),{q,2,n}]];
check["three attained endpoints on the central chord",
 Select[Range[2,n],ww[#]==2t-(#-2)t/(n-2)&]=={2,65,128}];
check["cumulative price thresholds",t/(n-2)==2048/63&&t(n-2)==516096&&
 (n b+t c/.b->t c/(n-2))==(2b+2t c/.b->t c/(n-2))&&
 (b+n t c/.b->t(n-2)c)==(2b+2t c/.b->t(n-2)c)];
check["all three rate regimes",
 And@@{FullSimplify[n x+t<=2 x+2t<=x+n t,0<=x<=t/(n-2)],
       FullSimplify[2 x+2t<=Min[n x+t,x+n t],t/(n-2)<=x<=t(n-2)],
       FullSimplify[x+n t<=2 x+2t<=n x+t,x>=t(n-2)]}];
(* Price proofs. a=storage rental, b=read, c=write/accumulate. *)
check["redundancy price bound",
 FullSimplify[(n a+a+v)/(n a+v)<=129/128,a>=0&&v>=0&&n a+v>0]];
check["equal-price exact peak case",
 FullSimplify[n a+2(b+c)+Min[b,c]>=(n+1)a+2(b+c),0<=a<=b&&a<=c]];
profiles={{t,t,1,t},{n,n,1,t},{n,1,n,t n},{n+1,2,2,2t}};
check["peak cost totals",Total/@profiles[[All,{1,2,3}]]=={8193,257,257,133}];
check["peak and cumulative comparisons",(t+1)/(2+2)==4097/4&&8193/133>616/10&&
 8193/133<6161/100&&257/133<1933/1000&&(n+1)/(2+2)==129/4&&
 (t+t)/(n+t)==64/33];
check["storage count in real coordinates",
 {n,n+1,t}*128=={16384,16512,524288}];
Print["standard / best peak-cost ratios all prices one ",N[{8193,257,257,133}/133,11]];
Print["cumulative lower hull reads, writes ",Table[{q,ww[q]},{q,{1,2,65,128}}]];
Print["DONE ",checks," common-task checks"];
Exit[0];
