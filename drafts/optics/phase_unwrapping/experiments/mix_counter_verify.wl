ClearAll["Global`*"];
failed = False;
assert[condition_, label_] := If[!TrueQ[condition], Print["FAILED: ",label]; failed=True];
hex = {{1,0},{0,1},{1,-1},{-1,0},{0,-1},{-1,1}};
planar = {{2,1},{1,2}};
inside[v_] := And @@ Thread[hex . v <= 2];
side[v_] := Or @@ Thread[hex . v == 2];
first = {2,u};
second = {v,w};
planarContacts = inside[first] && inside[second] && inside[second-first] &&
  side[second] && side[second-first] && (2 w-u v == 3 || 2 w-u v == -3);
planarResult = Reduce[planarContacts,{u,v,w},Reals];
planarExpected = u==1 && v==1 && (w==-1 || w==2);
assert[Resolve[ForAll[{u,v,w},Equivalent[planarResult,planarExpected]],Reals],
  "unique planar lattice after the first contact normal is fixed"];
Print[$Version];
Print["planar contact reduction: ",planarResult];
Print["planar contact basis change: ",Inverse[planar] . Transpose[{first,second}] /.
  {u->1,v->1,w->-1}];

projected = {{2+h1, 1+(h1+h2-h3)/2 + r},{1+(h1+h2-h3)/2-r,2+h2}};
threeSupports = 3+h1+h2+h3+h1 h2-(h1+h2-h3)^2/4;
assert[Expand[Det[projected]-threeSupports-r^2] == 0,"projected determinant identity"];
Print["projected determinant residual: ",Expand[Det[projected]-threeSupports-r^2]];

triangle = 0<=y<=x<=1;
lpVertices = {{0,0},{0,-2},{2,0}};
linearS1 = -2x+y;
linearS2 = x-2y;
ell[s1_,s2_] := -4x+linearS1 (s1+2-4x)+linearS2 (s2+2-4y)+
  Max[0,s1]+Max[0,s2]+Max[0,s1-s2-2];
shiftedA = -linearS1;
shiftedB = -linearS2;
thirdWeight = Max[0,shiftedA-1,-shiftedB];
weights = {shiftedA-thirdWeight,shiftedB+thirdWeight,thirdWeight};
assert[Resolve[ForAll[{x,y},Implies[triangle,And @@ Join[
  Thread[0<=weights],Thread[weights<=1]]]],Reals],"bounded hinge linear program"];
quadratics = Expand[ell @@ #] & /@ lpVertices;
minima = Minimize[{#,triangle},{x,y},Reals] & /@ quadratics;
expected = {{-13/6,{x->7/12,y->5/12}},{-13/6,{x->7/12,y->1/6}},
  {-13/6,{x->5/6,y->5/12}}};
assert[minima == expected,"unique three quadratic slope minima"];
Print["hinge vertex quadratics: ",quadratics];
Print["three slope minima: ",minima];
Print["single degenerate shear slope: ",Minimize[{-8x(1-x),0<=x<=1},x,Reals]];

changes = {{{1,1},{0,-1}},{{-1,0},{1,1}}};
targetShears = {{7/12,1/6},{5/6,5/12}};
baseShear={7/12,5/12};
Do[
  geometry = planar . Inverse[changes[[k]]] . Inverse[planar];
  assert[Sort[hex . geometry] === Sort[hex],"candidate shear body equivalence"];
  assert[AllTrue[targetShears[[k]]-baseShear . changes[[k]],IntegerQ],
    "candidate shear integer equivalence"];
  Print["shear ", targetShears[[k]]," equals base via ",geometry," and ",changes[[k]]],
  {k,2}];

local = {{1+s1,x,y},{c(1+s1-2x)+s2-s4,2-c x+s2,z},
  {c(1+s1-2y)+s3-s5,2-z-2c y+s2+s3-s6,2-c y+s3}};
slacks = {s1,s2,s3,s4,s5,s6};
forms = {local[[1,1]],c x+local[[2,2]],c y+local[[3,3]],
  c (local[[1,1]]-x)-local[[2,1]]+local[[2,2]],
  c (local[[1,1]]-y)-local[[3,1]]+local[[3,3]],
  c(x-y)+local[[2,2]]-local[[2,3]]-local[[3,2]]+local[[3,3]]};
assert[Expand[forms-{1,2,2,2,2,2}-slacks] == ConstantArray[0,6],
  "local slack coordinates"];
assert[MatrixRank[Outer[D,Flatten[local],Join[{x,y,z},slacks]] /. c->0] == 9,
  "local coordinate rank"];
zeroSlacks = Thread[slacks->0];
prism = Join[{c->0,x->7/12,y->5/12,z->1},zeroSlacks];
partials = (D[Det[local], #] & /@ slacks) /. prism;
assert[Min[partials] > 0,"positive limiting slack derivatives"];
Print["slack derivatives at the limiting prism: ",partials];
zeroDet = Expand[Det[local] /. zeroSlacks /. {x->(1+a+d)/2,y->(1+a-d)/2}];
branchDet = 3-c-c d+c^2d/2+3c d^2-5c^2d^2/4+c^2d^3/2;
assert[Expand[zeroDet-branchDet-c(2-c d)a^2/2-(z-1+c(1+a)/2)^2] == 0,
  "exact zero-slack determinant square decomposition"];
branchDifference = 2(2-c)/(12-5c+Sqrt[144-96c+13c^2]);
assert[FullSimplify[0<branchDifference<=1/6,0<=c<=1],
  "stationary branch lies in the certified rectangle"];
assert[FullSimplify[(D[branchDet,d] /. d->branchDifference)==0,0<c<=1],
  "exact stationary branch"];
assert[Limit[(branchDet /. d->branchDifference),c->0] == 3,
  "endpoint branch limit"];
derivative = FullSimplify[Limit[( (branchDet /. d->branchDifference)-3)/(c/2),c->0,
  Direction->"FromAbove"]];
assert[derivative == -13/6,"endpoint branch right derivative"];
Print["branch derivative in lambda: ",derivative];

stableBasis = local /. zeroSlacks /. {x->(1+d)/2,y->(1-d)/2,z->1-c/2};
rectangle = 0<=c<=1 && 0<=d<=1/6;
inverseBound = Abs[Inverse[stableBasis]] . {1,2,2};
boxResult = Resolve[ForAll[{c,d},Implies[rectangle,And @@ Thread[inverseBound < 3]]],Reals];
assert[boxResult,"uniform integer coefficient bound"];
normalRows = Join[{{1,0,0},{-1,0,0}},Flatten[Table[Prepend[horizontal,sgn c]/2,
  {sgn,{-1,1}},{horizontal,hex}],1]];
indices = DeleteCases[Tuples[Range[-2,2],3], {0,0,0}];
indices = Select[indices,First[DeleteCases[#,0]]>0 &];
intruders = Select[indices,
  With[{ineqs = And @@ Thread[normalRows . stableBasis . # < 1]},
    Resolve[Exists[{c,d},rectangle && ineqs],Reals] =!= False] &];
assert[intruders === {},"admissibility for entire rectangular subfamily"];
Print["uniform coefficient bound: ",boxResult,"; tested pairs: ",Length[indices],
  "; possible intruders: ",intruders];
Print["all mixed slope checks pass: ",!failed];
If[failed,Exit[1]];
