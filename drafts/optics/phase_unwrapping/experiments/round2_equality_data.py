"""Export the exact affine coordinates of the remaining determinant cells."""

import json

import sympy as sp

from round2_final_cells import HERE, affine_cell, det, wolfram


def basis_in_chart(cell, variables, signed_det):
    vertices = sp.Matrix([[sp.Rational(n, vertex[0]) for n in vertex[1:]] for vertex in cell])
    origin = vertices[0, :]
    directions = vertices - sp.ones(vertices.rows, 1) * origin
    pivots = list(directions.rref()[1])
    independent = list(directions.T.rref()[1])
    indices = list(range(9))
    chart = directions.extract(independent, pivots)
    coefficients = chart.inv() * directions.extract(independent, indices)
    coordinates = variables - origin.extract([0], pivots)
    entries = origin + coordinates * coefficients
    basis = sp.Matrix(3, 3, list(entries)).T
    assert sp.factor(basis.det() * sp.sign(det(cell[0])) - signed_det) == 0
    for row in range(vertices.rows):
        vertex_point = dict(zip(variables, vertices.extract([row], pivots)))
        assert entries.subs(vertex_point) == vertices[row, :]
    return basis


def main():
    count = 0
    output = ["(* Generated from the exact pending contact cells. *)"]
    for path in sorted(HERE.glob("round2_cells_*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            for number, cell in enumerate(row["pending"]):
                variables, forms, signed_det = affine_cell(cell)
                basis = basis_in_chart(cell, variables, signed_det)
                name = f"{path.name.split('_')[2]}.{row['id']}.{number}"
                conditions = " && ".join(f"({wolfram(form)} >= 0)" for form in forms) or "True"
                variables_wl = "{" + ",".join(str(var) for var in variables) + "}"
                output.append(f'equality["{name}",{variables_wl},{conditions},{wolfram(signed_det)},{wolfram(basis)}];')
                count += 1
    if count != 7:
        raise RuntimeError(f"Expected seven pending cells, obtained {count}")
    (HERE / "round2_equality_cells.wl").write_text("\n".join(output) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
