(* Geometry-union counterexample, exact checks. Wolfram Language.
   Two-orbital symbol K on Z^2 and its reversed copy. Real-space open
   boundary = delete bonds leaving the finite set; no disorder or boundary
   feedback. The lattice and energy units are one. E is complex, z,w nonzero
   complex, radii positive, Fourier angles real, row lengths positive integers.
   The DOS uses the distributional Laplacian in the complex energy plane. *)
ClearAll["Global`*"];
check[label_,condition_] := If[TrueQ[condition],Print["OK  ",label],
  Print["FAIL  ",label,"  ",condition];Exit[1]];
a[z_] := 2 z+1/(2 z);
b[z_] := z+5/(2 z);
c[z_] := 3(z+1/z);
sector[z_,w_] := {{a[z],w c[z]},{w c[z],b[z]}};
p[e_,z_] := (e-a[z])(e-b[z]);
f[e_,z_,w_] := p[e,z]-w^2 c[z]^2;
e0=3 I/2;
check["characteristic polynomial",Together[
  Det[e IdentityMatrix[2]-sector[z,w]]-f[e,z,w]]===0];
paired=f[e,z,w] f[e,1/z,1/w];
check["inversion symmetry of the total characteristic polynomial",
  Together[paired-(paired/.{z->1/z,w->1/w})]===0];

(* At z=i the modulus gap |p|-|c|^2 >= 0 for every E, whereas at z=1
   it is strictly negative throughout the target disk |E-3i/2|<=1/4.
   Continuity along the unit circle gives |p|=|c|^2 and then |w|=1. *)
check["two points on the unit circle",
  {a[I],b[I],c[I],a[1],b[1],c[1]}=={3I/2,-3I/2,0,5/2,7/2,6}];
check["disk crossing bound",(7/4+5/2)(7/4+7/2)==357/16 &&
  357/16<36 && 3/2-1/4==5/4];

check["symmetrizing the two open chain hoppings", FullSimplify[
  {right Sqrt[left/right],left/Sqrt[left/right]}==
    {Sqrt[left right],Sqrt[left right]},right>0 && left>0]];
check["open row band edges",2 Sqrt[{2/2,5/2}]=={2,Sqrt[10]}];
check["sine eigen-equation",FullSimplify[
  Sin[(j-1)t]+Sin[(j+1)t]==2 Cos[t] Sin[j t],
  Element[{j,t},Reals]]];

(* For the single directed sector: prove its generic determinant is
   irreducible. The two distinct simple E-zeros of p in C(z)[E] imply p
   is not a square in C(z,E). Its polynomial in w is primitive because
   p is monic in E and c depends only on z. At the witness energy the
   four roots of z^2 p certify the collapsed central gap of the face. *)
check["two distinct generic E zeros",
  Together[a[z]-b[z]]===Together[(z^2-2)/z] &&
  Together[(D[p[e,z],e]/.e->a[z])-(a[z]-b[z])]===0];
face=Factor[z^2 p[e0,z]];
check["row polynomial factorization",Together[
  face-2(z-I)(z+I/4)(z+I)(z-5I/2)]===0];
roots=z/.Solve[face==0,z];
check["ordered root radii",Sort[Abs/@roots]=={1/4,1,1,5/2}];
check["four possible root-free windings",
  Table[Count[Abs/@roots,x_/;x<r]-2,{r,{1/8,1/2,3/2,3}}]=={-2,-1,1,2}];
(* On |z|=1 the canceled expression has removable values at +/-i.
   |c|^2/|p| = |c^2/p| <= 9*2/[2*(3/4)*(3/2)] = 8.
   Therefore at (|z|,|w|)=(1,1/4) the w-Jensen average is the
   1D face value, and this is a genuine finite-radius minimum at e0. *)
check["canceled vertical-to-face ratio", Together[
  c[z]^2/p[e0,z]-9(z^2+1)/(2(z+I/4)(z-5I/2))]===0];
check["finite radius attains the directed-sector minimum",
  9*2/(2*(1-1/4)*(5/2-1))==8 && 8/4^2<1];
(* Jensen: log 2 plus the two largest log root radii; the second-largest
   switches branches. Away from the tie one can choose a root-free middle
   radius and a small positive w-radius. Thus the true minimum exists
   off the tie, enough a.e. for the distributional Laplacian. *)
slopes={Re[I/(z D[a[z],z])/.z->I],Re[I/(z D[b[z],z])/.z->-I]};
check["transverse logarithmic slopes",slopes=={2/5,-2/7}];
check["jump in the normal-direction derivative",First[slopes]-Last[slopes]==24/35];
Print["disk center = ",e0,", radius = 1/4; distance to R >= 5/4"];
Print["ordered face radii = ", Sort[Abs/@roots],"; slopes = ",slopes];

(* Independent example with a split row. The proof for all finite cuts
   is the upper/lower block triangular form after ordering the y rows. *)
cells={{0,0},{1,0},{2,0},{0,1},{2,1},{0,2},{1,2}};
hop[offset_] := Switch[offset,
  {1,0},DiagonalMatrix[{2,1}],{-1,0},DiagonalMatrix[{1/2,5/2}],
  {1,1}|{-1,1},{{0,3},{3,0}},_,ConstantArray[0,{2,2}]];
cut[sign_] := ArrayFlatten[Table[hop[sign(cells[[j]]-cells[[i]])],
   {i,Length[cells]},{j,Length[cells]}]];
pathChar[0,h_] := 1;
pathChar[1,h_] := e;
pathChar[n_Integer,h_] /; n>=2 := Expand[e pathChar[n-1,h]-h pathChar[n-2,h]];
predicted=Times@@(pathChar[#,1]pathChar[#,5/2]&/@{3,1,1,2});
check["both sectors on an irregular cut",And@@Table[
  Expand[CharacteristicPolynomial[cut[sign],e]-predicted]===0,{sign,{-1,1}}]];
Print["All exact checks passed."];
