"""Make independent, directly checkable real-algebraic decisions for residual cells.

The convex hulls are read from round2_cells.py. Projecting to independent
original coordinates makes the affine chart injective. Exact cddlib converts
the projected V-description to its H-description; Wolfram checks existence
of a determinant smaller than G0 on the full closed polytope.
"""
import csv
import json
from fractions import Fraction
import sympy as sp
from round2_cells import HERE, cdd, det

def wolfram(expr):
    return sp.mathematica_code(expr)

def affine_cell(cell):
    cols = sp.Matrix([[sp.Rational(x,v[0]) for x in v[1:]] for v in cell])
    delta = cols-sp.ones(cols.rows,1)*cols[0,:]
    coordinates = list(delta.rref()[1])
    rows = list(delta.T.rref()[1])
    x = sp.Matrix(1,len(rows),sp.symbols("x1:"+str(len(rows)+1)))
    if rows:
        change = delta.extract(rows,coordinates).inv()*delta.extract(rows,list(range(9)))
        entries = cols[0,:]+(x-cols.extract([0],coordinates))*change
        assert all((cols.extract([i],coordinates)-cols.extract([0],coordinates))*change
                   + cols[0,:] == cols[i,:] for i in range(cols.rows))
    else:
        entries=cols[0,:]
    signed_det=sp.factor(sp.Matrix(3,3,list(entries)).det()*sp.sign(det(cell[0])))
    vertices=[[1]+[Fraction(int(cols[i,j].p),int(cols[i,j].q)) for j in coordinates]
              for i in range(cols.rows)]
    hmat=cdd.copy_inequalities(cdd.polyhedron_from_matrix(
        cdd.matrix_from_array(vertices,rep_type=cdd.RepType.GENERATOR)))
    assert not hmat.lin_set
    forms=[sp.expand(sum(sp.Rational(c)*s for c,s in zip(r,[1]+list(x)))) for r in hmat.array]
    return x, forms, signed_det

def main():
    wl=['(* Generated from exact vertices by round2_final_cells.py. *)',
        'Clear["Global`*"]; threshold=(901-61 Sqrt[61])/216;',
        'failed=False; Print[$Version];',
        'check[id_,vars_,domain_,f_]:=Module[{answer},',
        'answer=Resolve[Exists[Evaluate[vars],Evaluate[domain && f<threshold]],Reals];',
        'Print[{id,answer}]; If[answer=!=False, failed=True]];']
    checks = []
    for kind,size in [('U1',921),('U2',5186),('U3',3612)]:
        path=HERE/f'round2_cells_{kind}_0_{size}.jsonl'
        records=[json.loads(line) for line in path.read_text().splitlines()]
        with (HERE/f'round2_orbits_{kind}.csv').open(newline='') as stream:
            original=list(csv.reader(stream))[1:]
        assert len(records)==len(original)==size
        for number,r in enumerate(records):
            assert r['id']==number and r['labels']==list(map(int,original[number]))
            assert r['singular']==0
            for k,cell in enumerate(r["pending"]):
                xs,forms,f=affine_cell(cell)
                test_id=kind+'.'+str(r['id'])+'.'+str(k)
                checks.append(test_id)
                domain=' && '.join('('+wolfram(g)+'>=0)' for g in forms) or 'True'
                wl.append('check["'+test_id+'",{'+','.join(map(str,xs))+'},'+domain+','+wolfram(f)+'];')
                print(test_id,len(cell),len(xs),len(forms),flush=True)
    assert checks==['U1.281.0', *[f'U1.282.{i}' for i in range(4)], 'U1.307.0','U1.307.1']
    wl.append('If[failed,Exit[1],Exit[0]];')
    (HERE/'round2_final_cells.wl').write_text('\n'.join(wl)+'\n',encoding='utf-8')

if __name__=='__main__': main()
