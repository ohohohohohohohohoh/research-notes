(* Dimensionless real variables: s,y on the affine quartic. Its elliptic
   map uses s!=0. The optical filter uses integer s,y and a,b>=0,a+b>=4.
   The large-|s| estimates use the branch y>0, |s|>25000. *)
ClearAll["Global`*"];
ok[name_,v_]:=If[TrueQ[v],Print["PASS  ",name],Print["FAIL  ",name];Exit[1]];
fq=6s^4-48s^3+118s^2-228s+441;
xx=39-228/s+42(y+21)/s^2;
yy=-1008+4956/s-(228y+14364)/s^2+(1764y+37044)/s^3;
zeroOnCurve[f_]:=Expand[PolynomialRemainder[Numerator[Together[f]],y^2-fq,y]]===0;
ok["forward map",zeroOnCurve[yy^2-xx^3-xx^2+4281xx-185175]];
ok["inverse identity",zeroOnCurve[s(38xx+7yy+5574)-6(49xx+2427)]];
ok["invariant differential",zeroOnCurve[y D[xx,s]+D[xx,y]D[fq,s]/2+yy]];
ok["quartic at large s",Resolve[ForAll[s,Abs[s]>=25000,
  4s^4<fq<16s^4],Reals]];
ok["j and coefficient heights",
 With[{aa=-12844/3,bb=5038256/27},
  Max[Abs[Numerator[#]],Denominator[#]]<2^100& @
    (1728*4aa^3/(4aa^3+27bb^2))]];
ok["short Weierstrass equation",Expand[(v+1/3)^3-(12844/3)(v+1/3)+5038256/27
  -(v^3+v^2-4281v+185175)]===0];
ok["quartic height and David constants",
  8!(2*10^7)^7 < Exp[160] && 54/2+Log[250]/2<30 &&
  (29/10)10^42 2^14 4^72 7^(1383/10)1000^6 < 10^225];
points={{-60,9411},{-39,4113},{-12,477},{-3,63},{-2,43},{-1,29},{0,21},
 {1,17},{2,13},{3,3},{5,1},{6,27},{9,111},{12,237},{19,701},{24,1179},{3133,24012737}};
ok["all listed quartic points, both signs",And@@Flatten[
 Table[With[{v=pt[[1]],w=sgn pt[[2]]},(fq/.s->v)===w^2],{pt,points},{sgn,{-1,1}}]]];
aaOut[v_,w_]:=(w+3v^2-5v+21)/36;
phys=Sort@Flatten[Table[With[{v=pt[[1]],w=sgn pt[[2]]},
 With[{a0=aaOut[v,w],b0=3aaOut[v,w]-v},If[IntegerQ[a0]&&Min[a0,b0]>=0&&a0+b0>=4,
   {{a0,b0}},{}]]],{pt,points},{sgn,{-1,1}}],2];
ok["75:25 four physical events",phys==={{1,15},{78,210},{247,780},{1484560,4450547}}];
amp[m_,a_,b_,r_]:=Sum[(-1)^(m-i)Binomial[a,i]Binomial[b,m-i]r^i,{i,0,m}];
ok["original amplitudes",And@@(amp[4,#[[1]],#[[2]],3]===0& /@phys)];
ok["two-photon tightness",PolynomialRemainder[amp[2,2,2,t],t^2-4t+1,t]===0];
Print["All quartic points (up to sign): ",Length[points],". Physical events: ",phys];
