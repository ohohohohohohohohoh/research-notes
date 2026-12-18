(* Resource identities and independent integer checks for the reported workloads.
   Continuous attention has t>=1 previous positions and an additional self item.
   MoE counts one visit per distinct remote destination, no metadata. The peak
   cap is on assignments, not wire traffic. All used weights here are fixed.
   Integer placement optimality is checked separately by Python. *)
Print[$Version];num=0;
ok[tag_,p_]:=(num++;If[TrueQ[p],Print["PASS ",tag],Print["FAIL ",tag," ",p];Exit[1]]);
st=4096;mh=32;
ok["Qwen independent singleton module",mh st(st-1)/2==268369920&&mh st(st+1)/2==268500992];
ok["Qwen one layer illustrative bytes",2*st*2048==16 2^20&&2*st*2048*32==2^29];
ok["Marian independent module",8*512*511/2==1046528&&8*512*513/2==1050624];
ok["Qwen rank witnesses",36*3+6*(8+3)==174];
ok["two-group independence in a mixed Hessian",
  Module[{xx=Array[x,3],yy=Array[y,3],u=Array[uu,{2,3}],v=Array[vv,{2,3}],w=Array[ww,{2,2}],bil},
    bil=(u.xx).w.(v.yy)-(u.xx).w.(v.xx);
    Simplify[Outer[D,(D[bil,#]&/@xx),yy]==Transpose[u].w.v]]];
ok["reads/writes and temporal distance",Sum[t,{t,1,4095}]==4096*4095/2&&
  2048 Sum[t,{t,1,4095}]==17175674880];
ok["mixed gate count lower bound rational ratio",1052928*2>2101888 && 1052928*1996/1000<2101888];
ok["compressed public key lengths",2815^1000>1&&3334^1000<2815^1022];
ok["exact scalar vs high dimensional ratios",528384/644>82047/100&&528384/640==4128/5&&644/640==161/160];
ring[w_,a_,b_]:=1+Sum[(2^(s b)-2^((s-1)b)) 2^(s a),{s,1,w}];
ok["ring D=P=1,w=2 exact matrix rank",ring[2,1,1]==11&&Ceiling[Log[2,11]]==4];
ok["private gate signs",FullSimplify[x*x/(1+Exp[-x])>0,x>0]];
ok["grouped cost units",2816*2*2==11*1024&&8*16==128&&8*4096/8==4096];
opt=6760;cap=19916;id=21018;fit=6777;balanced=20042;
ok["capacity and peak",Max[{5113,5120,5120,5104,3674,3565,5072,0}]==5120&&
  Total[{5113,5120,5120,5104,3674,3565,5072,0}]==8*4096];
ok["partition reconstruction",25026+910+5==25941&&46+5==51&&19916==4061+3953+3762+2648+2063+1619+1810];
ok["fractional gaps",1<fit/opt<10026/10000&&1<balanced/cap<10064/10000&&294/100<cap/opt<295/100];
Print["id/unconstrained, fit/unconstrained, cap/unconstrained, balanced/cap, fractional reduction ",
 N[{id/opt,fit/opt,cap/opt,balanced/cap,1-opt/id},10]];
Print["KiB per token in row order ",N[11{21018,6760,6777,19916,20042}/4096,10]];
ok["greedy integer radius witness",(10-1)/4096>2/1000&&(411-1)/4096>2/20&&2^15<44726<64999<2^16];
ok["history bytes per token and total",511*24576==12558336&&511*12288==6279168&&511*2==1022];
common=2*4096*(128+128)+128+128;
mult=(common+2101888)/(common+1052928);
ok["joint equal-cost example",1<mult<1334/1000 && common==2097408];
ok["positive affine gate-price monotonicity",FullSimplify[
 (b+v u)/(b+v l)<=u/l && D[(b+v u)/(b+v l),b]<=0,
 b>=0&&u>=l&&l>0&&v>0]];
Print["equal unit prices, retained+read+write+gates ratio at most ",N[mult,10]];
Print["DONE ",num," metric checks"];Exit[0];
