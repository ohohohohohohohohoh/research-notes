// Rational elliptic curve, dimensionless inputs.  The four points below
// are the basis used by the archimedean and height certificate.
SetColumns(0);
SetSeed(1);
E := EllipticCurve([0,1,0,-4281,185175]);
A,h,rank_proved,group_proved := MordellWeilGroup(E);
assert rank_proved and group_proved and AbelianInvariants(A) eq [0,0,0,0];
B := [E![-33,-540], E![57,360], E![21,-324], E![-69,-396]];
// Verify equality of the generated groups even when a new Magma version
// orders its generators differently. Two meet-in-the-middle pairs suffice.
lb := 12;
D := AssociativeArray();
for i,j in [-lb..lb] do
    D[Eltseq(i*B[1]+j*B[2])] := [i,j];
end for;
rows := [];
for g in [h(A.i): i in [1..4]] do
    found := false;
    for k,l in [-lb..lb] do
        key := Eltseq(g-k*B[3]-l*B[4]);
        if IsDefined(D,key) then
            Append(~rows,D[key] cat [k,l]); found := true; break k;
        end if;
    end for;
    assert found;
end for;
assert Abs(Determinant(Matrix(Integers(),rows))) eq 1;
print "Rank and full-group flags:", rank_proved, group_proved;
print "Basis change:", rows;
