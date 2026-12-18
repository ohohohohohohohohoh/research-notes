(* All residues exact: object x is uniform or adversarial in Z/LZ, sensor i
   has only x mod m_i. One collector. For the spatial case the directed log2
   alphabets times nonnegative physical distance are summed. For one erasure
   there are three separate, fixed-length binary packets, no talk between senders,
   decoder is told which packet is absent. No noise or floating-point estimates. *)
Print[$Version];cnt=0;
check[tag_,v_]:=If[TrueQ[v],cnt++;Print["PASS ",tag],Print["FAIL ",tag," ",v];Exit[1]];
Print["A. Distance-weighted residue fusion"];
mods={6,12,18,20};dist={1,3,5,7};period=LCM@@mods;
check["full period",period==180&&FactorInteger[period]=={{2,2},{3,2},{5,1}}];
(* The cumulative-product form avoids numerical comparisons of logarithms. *)
level=Table[period/(LCM@@Prepend[Pick[mods,Thread[dist<=r]],1]),{r,0,6}];
check["sphere cut multiplicities",level=={180,30,30,15,15,5,5}];
need=Times@@level;
send=6^1 2^3 3^5 5^7;
check["digits meet all cuts",need==send];
packet[x_]:={Mod[x,6],Mod[Quotient[x,2],2],Mod[Quotient[x,3],3],Mod[x,5]};
check["distinct spatial packets",Length[DeleteDuplicates[packet/@Range[0,period-1]]]==period];
check["each sender can compute its own digit",And@@Flatten[Table[
 packet[x][[i]]==packet[Mod[x,mods[[i]]]][[i]],{x,0,period-1},{i,4}]]];
plans=Select[Rest[Subsets[Range[4]]],(LCM@@mods[[#]])==period&];
raw=Min[(Times@@(mods[[#]]^dist[[#]]))&/@plans];
check["cheapest raw subset",raw==18^5 20^7];
Print["log2 costs digit, raw subset, send all and saved fraction ",N[{Log[2,send],Log[2,raw],Log[2,Times@@(mods^dist)],1-Log[send]/Log[raw]},12]];
Print["B. Three moduli and one erased sensor"];
mm={12,15,20};L=LCM@@mm;
check["each surviving pair sufficient",L==60&&And@@((LCM@@#)==L&/@Subsets[mm,{2}])];
(* Fix a packet i. A largest fibre includes at least Ceiling[m_i/2^b_i]
   complete classes, each containing L/m_i objects. Every other packet must
   distinguish all those objects. *)
needBits[cap_]:=And@@Flatten[Table[If[i==j,True,
 2^cap[[j]]>=Ceiling[mm[[i]]/2^cap[[i]]] L/mm[[i]]],{i,3},{j,3}]];
vecs=Select[Tuples[Range[0,10],3],Total[#]<=10&];
check["exclude every total of at most ten bits",Length[vecs]==286&&Select[vecs,needBits]=={}];
enc[x_]:=Module[{a=Mod[x,4],b=Mod[x,3],c=Mod[x,5],lo,hi},
 lo=Mod[a,2];hi=Quotient[a,2];
 {4 BitXor[lo,Mod[b,2]]+2hi+Quotient[b,2],5b+c,5lo+Mod[c+hi,5]}];
packets=enc/@Range[0,L-1];sizes=1+(Max/@Transpose[packets]);
check["encoders depend on legal local data",And@@Flatten[Table[enc[x][[i]]==enc[Mod[x,mm[[i]]]][[i]],{x,0,L-1},{i,3}]]];
check["one-object alphabets",sizes=={8,15,10}&&Total[Ceiling[Log[2,sizes]]]==11];
check["all 180 erasures decodable",And@@Table[Length[DeleteDuplicates[Delete[#,i]&/@packets]]==60,{i,3}]];
check["raw packets",Total[Ceiling[Log[2,mm]]]==13];
(* Upper: represent A in 6 bits, B in 5, C in 7. XOR complementary chunks. *)
bk=3;
lens=Ceiling[Log[2,{4,3,5}^bk]];
check["three-object lengths",lens=={6,5,7}];
inc={{1,0,1},{1,1,0},{0,1,1}};
share=LinearSolve[inc,lens];
check["chunk lengths",share=={2,3,4}&&Total[share]==9];
check["three-object lower bound",2^17<60^3<=2^18&&Ceiling[3*18/2]==27];
(* One elementary triple of packets is a binary [3,2] erasure code. *)
gen={{1,0},{0,1},{1,1}};
check["three ways to invert a binary parity triple",And@@Table[Mod[Det[Delete[gen,i]],2]==1,{i,3}]];
check["triangle condition for lengths",3 5>4&&4 5>3&&3 4>5];
check["asymptotic chunk formula",FullSimplify[inc.{(a+b-c)/2,(b+c-a)/2,(a+c-b)/2}=={a,b,c}]];
check["asymptotic cost",FullSimplify[(a+b-c)/2+(b+c-a)/2+(a+c-b)/2==(a+b+c)/2]];
Print["limit bits/object ",N[3 Log[2,60]/2,12]];
Print["DONE ",cnt," fusion checks"];Exit[0];
