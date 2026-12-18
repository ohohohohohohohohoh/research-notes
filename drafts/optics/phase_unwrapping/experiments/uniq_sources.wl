ClearAll["Global`*"];

(* Real 3D columns. Integer coordinates for cases I/II and the index-two
   superlattice Z^3 + Z (1,1,1)/2 in case 20 of the 1904 paper. *)
check[label_, result_] := (
  Print[label, ": ", ToString[result, InputForm]];
  If[result =!= True, Exit[1]]
);
unit = IdentityMatrix[3];
{e1, e2, e3} = unit;
setOfPairs[points_] := Union[Join[points, -points]];
set1 = setOfPairs[Join[unit, {e2 - e3, e3 - e1, e1 - e2}]];
set2 = setOfPairs[Join[unit, {e2 + e3, e3 + e1, e1 + e2}]];

map19 = {{0, 0, 1}, {1, -1, 0}, {0, 1, -1}};
contacts19 = Join[unit, {{1, 1, 1}, {1, 1, 0}, {0, 1, 1}}];
check["No. 19 is an integer change of basis to test set I", Abs[Det[map19]] == 1 &&
  setOfPairs[map19.# & /@ contacts19] == set1];

map20 = {{0, 1, 1}, {1, 0, 1}, {1, 1, 0}};
halfShift = {1, 1, 1}/2;
halfContacts = {{-1, 1, 1}, {1, -1, 1}, {1, 1, -1}}/2;
check["No. 20 maps the index-two superlattice generators to integer vectors", 
  MatrixQ[map20.Transpose[Append[unit, halfShift]], IntegerQ]];
check["Inverse images of all new unit vectors are in that superlattice", 
  Inverse[map20] == Transpose[halfContacts] && MatrixQ[Transpose[halfContacts] -
    Transpose[ConstantArray[halfShift, 3]], IntegerQ]];
check["No. 20 contact vectors become test set II, with the possible test set III contact", 
  setOfPairs[map20.# & /@ Join[unit, halfContacts]] == set2 &&
  map20.halfShift == {1, 1, 1}];

(* Immovable points lie in the fixed plane, and scaling the third coordinate
   by a positive factor tau scales the oriented basis determinant by tau. *)
mat = Array[a, {3, 3}];
check["No. 8 determinant under one-coordinate compression", 
  Expand[Det[DiagonalMatrix[{1, 1, tau}].mat] - tau Det[mat]] == 0];

(* Replacing one vertex pair of a free cross-polytope replaces one column.
   The coefficients are real and the original columns are independent. *)
coefficients = {u, v, w};
replacement = mat.coefficients;
check["No. 9 determinant after replacement of one contact pair", And @@ Table[
  Expand[Det[Transpose[ReplacePart[Transpose[mat], i -> replacement]]] -
    coefficients[[i]] Det[mat]] == 0, {i, 3}]];

Exit[0];
