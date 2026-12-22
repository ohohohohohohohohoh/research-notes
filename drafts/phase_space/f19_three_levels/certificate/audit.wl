(* hbar=1, x,y real standard normal, z=x+i y. All unassigned scalar
   coefficients below are real. mu is the 2D Gaussian probability law.
   u in [0,1] is tan(theta/2) within a quadrant. 0<l<=1/16 is the
   vacuum scale. No normalization of P is required; m>0. *)
Print[$Version]; hits=0; lost={};
ck[name_,expr_]:=If[TrueQ[expr],hits++;Print["PASS ",name],
 AppendTo[lost,name];Print["FAIL ",name," ",expr]];
z=x+I y; a=ar+I ai;b=br+I bi;c=cr+I ci;
sq[w_]:=ComplexExpand[Re[w]^2+Im[w]^2];
p=a+b z+c z^2;
rad=x^2+y^2;
q0=ComplexExpand[{sq[a],sq[b],sq[c],
 2Re[Conjugate[a] b],-2Im[Conjugate[a] b],
 2Re[Conjugate[a] c],-2Im[Conjugate[a] c],
 2Re[Conjugate[b] c],-2Im[Conjugate[b] c]}];
sh={1,rad-1,rad^2-4rad+2,x,y,x^2-y^2,2x y,x(rad-2),y(rad-2)};
ck["all nine Cartesian features",Expand[q0.sh-sq[p]+sq[b+2c z]-2sq[c]]===0];
h=1+u^2; zz=1-u^4+I(2u+2u^3); zz2=1-6u^2+u^4+I(4u-4u^3);
ck["four polar rotations",And@@Table[
 Together[(sh/.{x->r ComplexExpand[Re[I^j zz]]/h^2,y->r ComplexExpand[Im[I^j zz]]/h^2})h^2-
 ComplexExpand[{h^2,(r^2-1)h^2,(r^4-4r^2+2)h^2,r Re[I^j zz],r Im[I^j zz],
 r^2 Re[(-1)^j zz2],r^2 Im[(-1)^j zz2],(r^3-2r)Re[I^j zz],(r^3-2r)Im[I^j zz]}]]==ConstantArray[0,9],{j,0,3}]];
v0=ArcTan[u]; v1=u/(2h)+v0/2; v2=u/(4h^2)+3v1/4;
anti={v2,-1/(4h^2),v1-v2,-1/(2h)+1/(4h^2),v0-2v1+v2};
ck["polar angular primitives",Together[D[anti,u]-Table[u^j/h^3,{j,0,4}]]==ConstantArray[0,5]];
ck["polar support moments",Together[D[{v0,u/h,-(1-u^2)/(2h)},u]-
 {1/h,(1-u^2)/h^2,2u/h^2}]=={0,0,0}];
ck["Gaussian recurrence",And@@Table[FullSimplify[
 D[-x^(j-1)Exp[-x^2/2],x]+(j-1)x^(j-2)Exp[-x^2/2]==x^j Exp[-x^2/2]],{j,2,5}]];
ck["peak at unit radius",FullSimplify[D[r Exp[-r^2/2],r]==(1-r^2)Exp[-r^2/2]]];
ck["angular Jacobian",Together[D[2ArcTan[u],u]-2/h]===0];
ck["all Bernstein scalings integral",And@@Table[IntegerQ[12/Binomial[4,j]],{j,0,4}]];
ck["projection penalty identity",
 Expand[(1-w)(a0^2-m0)+w((a0+t)^2-(m0+m1+m2))-
 ((a0+w t)^2-(m0+w m1+w^2 m2))-w(1-w)(t^2-m2)]===0];
ck["monotonicity in j",FullSimplify[D[j^2/(4(d+j)),j]>0,j>0&&d>0]];
ck["vacuum midpoint three cases",Resolve[ForAll[{l,b1,c1},
 0<l<=1/16 && b1>=0&&c1>=0&&b1<=l&&c1<=l^2&&(b1==l||c1==l^2),
 (2c1-b1^2>=l^3/4||b1^2-2c1>=l^3/4||b1 c1>=l^3/4)],Reals]];
ck["vacuum D and central disk",FullSimplify[
 1+l^2+4l^4+l^3/4<4 && (l^3/4)^2/16==l^6/256 && 2l<1/4,0<l<=1/16]];
ck["vacuum outside integral",FullSimplify[2Integrate[(2l^2+8l^4 r^2)r Exp[-r^2/2],
 {r,1/(2l),Infinity},Assumptions->l>0]==(8+32l^2)l^2 Exp[-1/(8l^2)],l>0]];
ck["vacuum ratio below 1/2",FullSimplify[D[l^(-4)Exp[-1/(8l^2)],l]>0&&
 8+32l^2<9,0<l<=1/16] && 2304*16^4*1267/10^17<1/2];
ck["tail weights",Table[Integrate[r^(2j+1)Exp[-r^2/2],{r,8,Infinity}],{j,0,2}]==Exp[-32]{1,66,4360} &&
 Sum[32^j/j!,{j,0,70}]>10^17/1267];
ck["Cauchy-Schwarz defect identity",
 Expand[((1-t)ax^2+t bx^2)((1-t)ay^2+t by^2)-((1-t)ax ay+t bx by)^2-t(1-t)(ax by-ay bx)^2]===0];
Print["passed=",hits," failed=",lost]; Exit[If[lost==={},0,1]];
