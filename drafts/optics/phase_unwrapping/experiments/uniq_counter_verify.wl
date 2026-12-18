ClearAll["Global`*"];
passed = True;
assert[condition_, label_] := If[!TrueQ[condition],Print["FAILED: ",label];passed=False];
Print[$Version];

deformation = Array[a,{3,3}];
halfNewton = (Tr[deformation]^2-Tr[deformation . deformation])/2;
assert[Expand[Det[IdentityMatrix[3]+s deformation] -
  (1+s Tr[deformation]+s^2 halfNewton+s^3 Det[deformation])] == 0,
  "determinant variation identity"];
sym = (deformation+Transpose[deformation])/2;
skew = (deformation-Transpose[deformation])/2;
assert[Expand[Tr[deformation . deformation]-Total[Flatten[sym]^2]+
  Total[Flatten[skew]^2]] == 0,"trace square signature"];
Print["determinant and trace-square identities: True"];

hex = {{1,0},{0,1},{1,-1},{-1,0},{0,-1},{-1,1}};
vertices2d = {{1,0},{1,1},{0,1},{-1,0},{-1,-1},{0,-1}};
vertices = Flatten[Table[Prepend[(2-c Abs[t]) v,t],{t,{-1,0,1}},{v,vertices2d}],1];
triplePolys = DeleteDuplicates[Expand[Det /@ Subsets[vertices,{3}]]];
maxDet = Max[3(2-c)^2,4(2-c)];
assert[Resolve[ForAll[c,Implies[0<=c<=1,And @@ Thread[Abs[triplePolys]<=maxDet]]],Reals],
  "full body determinant ceiling"];
assert[MemberQ[triplePolys,Expand[3(2-c)^2]] || MemberQ[triplePolys,-Expand[3(2-c)^2]],
  "first determinant ceiling attained"];
assert[MemberQ[triplePolys,Expand[4(2-c)]] || MemberQ[triplePolys,-Expand[4(2-c)]],
  "second determinant ceiling attained"];
volumeLower = 3-3c/2+c^2/4;
assert[Resolve[ForAll[c,Implies[0<c<=1,maxDet < 4 volumeLower && 4<3 volumeLower]],Reals],
  "exclude index four and three side-facet triples"];
sideVertices = {{0,2,0},{0,2,2},{1,2-c,0},{1,2-c,2-c}};
sidePolys = Factor[Det /@ Subsets[sideVertices,{3}]];
assert[Resolve[ForAll[c,Implies[0<=c<=1,And @@ Thread[Abs[sidePolys]<=4]]],Reals],
  "determinant ceiling of a side facet"];
Print["triple determinant ceiling: ",maxDet,"; side facet polynomials: ",sidePolys];

transversePoint = {-c t,q-c t/2};
sideSection = Abs[t]<=1 && And @@ Thread[c Abs[t]+hex . transversePoint<=2];
planeModel = Abs[t]<=1 && Abs[q]<=2-3 c Abs[t]/2;
assert[Resolve[ForAll[{c,t,q},Implies[0<=c<=1,Equivalent[sideSection,planeModel]]],Reals],
  "section normal to an integral side form"];
jacobian = Abs[Det[{{c/2,1/2,0},{1,0,0},{c/2,0,1}}]];
area = Expand[2 Integrate[2(2-3 c t/2),{t,0,1},Assumptions->0<=c<=1]];
layerBound = Expand[area/(4 jacobian)];
assert[jacobian==1/2 && area==8-3c &&
  Resolve[ForAll[c,Implies[0<c<=1,layerBound>3-c]],Reals],"integral-side lower bound"];
Print["integral side section area: ",area,"; Jacobian: ",jacobian,"; determinant bound: ",layerBound];

representative[v_] := Sign[First[DeleteCases[v,0]]] v;
missing = Import["experiments/uniq_counter_arithmetic.json","RawJSON"];
assert[missing[[1,3]]==={},"every index-one spectrum has a Minkowski test set"];
indexTwoSix = Join @@ (Select[#[[3]],Length[#]==6 &] & /@ Rest[missing]);
sameParity[a_,b_,group_] := VectorQ[(a-b)/2,IntegerQ] && MemberQ[group, Mod[(a-b)/2,2]];
Do[
  assert[AllTrue[Select[entry[[3]],Length[#]==6 &],
    AnyTrue[Subsets[#,{2}],sameParity[#[[1]],#[[2]],entry[[2]]] &] &],
    "each missing-test six-pair spectrum has repeated parity"],
  {entry,Rest[missing]}];
assert[Length[indexTwoSix]==14,"fourteen rank exclusions"];
indexTwo = Join @@ (Select[#[[3]],Length[#]>6 &] & /@ Rest[missing]);
assert[Length[indexTwo]==6 && AllTrue[indexTwo,Length[#]==7 &],
  "six seven-pair arithmetic survivors with index two"];
tripleShell[a_,x_,y_] := Sort[representative /@ {a,a+x,a-x,x,y,x+y,x-y}];
shellWitnesses = Table[
  Select[Tuples[{Select[contacts,First[#]==2 &],{{0,1,1},{0,1,-1}},{{0,1,1},{0,1,-1}}}],
    Abs[Det[#]]==4 && (tripleShell @@ #)==Sort[contacts] &],
  {contacts,indexTwo}];
assert[AllTrue[shellWitnesses,Length[#]>0 &],"every index-two exceptional shell has the same layered form"];
Print["layered shell witness count: ",Length[shellWitnesses]];

reference = {{1,(1+d)/2,(1-d)/2},{-c d,2-c(1+d)/2,1-c/2},
  {c d,1-c/2+c d,2-c(1-d)/2}};
rectangle = 0<c<=1 && 1/8<d<1/6;
branch = rectangle && 3c d^2+(12-5c)d+c-2==0;
rows = Join[{{1,0,0},{-1,0,0}},
  Flatten[Table[Prepend[f,sgn c]/2,{sgn,{1,-1}},{f,hex}],1]];
refDet = Expand[Det[reference]];
adjugate = Transpose[Table[(-1)^(i+j) Det[
  reference[[Delete[Range[3],i],Delete[Range[3],j]]]],{i,3},{j,3}]];
assert[Expand[adjugate . reference-refDet IdentityMatrix[3]]==ConstantArray[0,{3,3}],
  "adjugate identity"];
inverseNumerator = Abs[adjugate] . {1,2,2};
assert[Resolve[ForAll[{c,d},Implies[rectangle,refDet>0 && And @@ Thread[inverseNumerator < 3 refDet]]],Reals],
  "reference inverse coefficient box"];
directions = {{1,0,0},{0,1,0},{0,0,1},{1,-1,0},{1,0,-1},{0,1,-1}};
active = {{1,0,0},{c/2,1/2,0},{c/2,0,1/2},{c/2,-1/2,0},
  {c/2,0,-1/2},{c/2,1/2,-1/2}};
assert[Expand[MapThread[#1 . reference . #2 &,{active,directions}]] == ConstantArray[1,6],
  "reference six exact contacts"];
otherFaces = MapThread[Thread[DeleteCases[rows,#1] . reference . #2 < 1] &,
  {active,directions}];
assert[Resolve[ForAll[{c,d},Implies[rectangle,And @@ Flatten[otherFaces]]],Reals],
  "each reference contact in a unique facet"];
allPairs = Select[DeleteCases[Tuples[Range[-2,2],3],{0,0,0}],representative[#]===# &];
noncontacts = Complement[allPairs,directions];
corners = Flatten[Table[{c->cx,d->dx},{cx,{0,1}},{dx,{1/8,1/6}}],1];
uniformSeparator[poly_] := Module[{values = (poly /. #)& /@ corners},
  Exponent[poly,c] <= 1 && Exponent[poly,d] <= 1 && Min[values] >= 0 &&
    Max[values[[3;;4]]] > 0];
unresolved = Select[noncontacts,!AnyTrue[Expand[rows . reference . #-1],uniformSeparator]&];
assert[AllTrue[unresolved, With[{ineqs = And @@ Thread[rows . reference . # <= 1]},
  Resolve[Exists[{c,d},branch && ineqs],Reals] === False] &],
  "the reference has exactly these six contact pairs"];
Print["reference contact count: ",Length[directions],"; strictly separated others: ",Length[noncontacts]];

hexSymmetries = Select[Partition[#,2]& /@ Tuples[Range[-1,1],4],
  Abs[Det[#]]==1 && Sort[hex . #]===Sort[hex]&];
bodySymmetries = Flatten[Table[
  {{sgn,0,0},{0,h[[1,1]],h[[1,2]]},{0,h[[2,1]],h[[2,2]]}},
  {sgn,{1,-1}},{h,hexSymmetries}],1];
capDirections = DeleteDuplicates[(#[[1,1]] (# . {1,-1,1})) & /@ bodySymmetries];
capStabilizer = Select[bodySymmetries,# . {1,-1,1} === #[[1,1]] {1,-1,1} &];
flip = {{1,0,0},{0,0,-1},{0,-1,0}};
change = {{1,1,1},{0,0,-1},{0,-1,0}};
assert[Abs[Det[change]]==1 && Expand[flip . reference-reference . change]==ConstantArray[0,{3,3}],
  "stabilizer reflection is integral on the lattice"];
assert[Sort[capStabilizer]==Sort[{IdentityMatrix[3],-IdentityMatrix[3],flip,-flip}],
  "cap stabilizer equals lattice stabilizer"];
assert[Length[bodySymmetries]==24 && Length[capDirections]==6,"six fixed coordinate reference lattices"];
Print["body group/stabilizer/orbit: ",{Length[bodySymmetries],Length[capStabilizer],Length[capDirections]}];
Print["normalized positive cap contact directions: ",Sort[capDirections]];
Print["all uniqueness counterchecks pass: ",passed];
If[!passed,Exit[1]];
