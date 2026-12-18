"""Check the finite-field obstruction using only Python's standard library.

No symbolic resultant, precomputed sextic or Wolfram output is an input.
Polynomials in one variable are stored with coefficients in ascending order.
"""

from math import comb, factorial, prod


def times_linear(poly, root):
    """Multiply by (X-root)."""
    out = [0] * (len(poly) + 1)
    for i, value in enumerate(poly):
        out[i] -= root * value
        out[i + 1] += value
    return out


def determinant(matrix):
    """Fraction-free elimination over the integers (Bareiss)."""
    size = len(matrix)
    rows = [row.copy() for row in matrix]
    previous, sign = 1, 1
    for col in range(size - 1):
        if not rows[col][col]:
            swap = next((i for i in range(col + 1, size) if rows[i][col]), None)
            if swap is None:
                return 0
            rows[col], rows[swap] = rows[swap], rows[col]
            sign = -sign
        pivot = rows[col][col]
        for i in range(col + 1, size):
            for j in range(col + 1, size):
                numerator = rows[i][j] * pivot - rows[i][col] * rows[col][j]
                assert numerator % previous == 0
                rows[i][j] = numerator // previous
        previous = pivot
    return sign * rows[-1][-1]


def residual_value(a, u, v):
    """Integer value at a of the unnormalized residual sextic."""
    falling = [[1]]
    for k in range(4):
        falling.append(times_linear(falling[-1], k))
    f0, f1 = [0] * 5, [0] * 4
    constant, linear = 1, 0  # t^i modulo t^2-u*t+v
    for i in range(5):
        weight = comb(4, i) * prod(a - j for j in range(i)) * (-1) ** (4 - i)
        for k, value in enumerate(falling[4 - i]):
            f0[k] += weight * constant * value
            if linear:
                f1[k] += weight * linear * value
        constant, linear = -v * linear, constant + u * linear
    assert f0[4] == 1
    # Norm of f1 in Z[b]/(f0): successive columns are b^j f1 mod f0.
    columns = []
    column = f1
    for j in range(4):
        columns.append(column)
        shifted = [0] + column
        column = [shifted[k] - shifted[4] * f0[k] for k in range(4)]
    norm = determinant([list(row) for row in zip(*columns)])
    base = a**4 * (a - 1) ** 3 * (a - 2) ** 2 * (a - 3)
    assert norm % base == 0
    return norm // base


def residual_coefficients(u, v):
    """Interpolate in characteristic zero before reducing modulo a prime."""
    differences = [residual_value(a, u, v) for a in range(4, 11)]
    scaled = [0] * 7
    basis = [1]
    for j in range(7):
        scale = (720 // factorial(j)) * differences[0]
        for i, value in enumerate(basis):
            scaled[i] += scale * value
        basis = times_linear(basis, 4 + j)
        differences = [right - left for left, right in zip(differences, differences[1:])]
    assert all(value % 720 == 0 for value in scaled)
    coefficients = [value // 720 for value in scaled]
    assert coefficients[-1] == (u * u - 4 * v) ** 6
    return coefficients


def splits_completely(coefficients, p):
    current = [value % p for value in coefficients]
    assert len(current) == 7 and current[-1]
    for root in range(p):
        while len(current) > 1:
            quotient = current[1:].copy()
            for j in range(len(quotient) - 2, -1, -1):
                quotient[j] = (quotient[j] + root * quotient[j + 1]) % p
            if (current[0] + root * quotient[0]) % p:
                break
            current = quotient
    return len(current) == 1


def verify():
    for p, expected in ((7, [(6, 3)]), (13, []), (47, [(46, 7), (46, 20), (46, 39), (46, 44)])):
        good = []
        total = 0
        for u in range(p):
            for v in range(1, p):
                if pow((u*u - 4*v) % p, (p - 1) // 2, p) != p - 1:
                    continue
                total += 1
                if splits_completely(residual_coefficients(u, v), p):
                    good.append((u, v))
        both = [(u, v) for u, v in good if (u * pow(v, -1, p) % p, pow(v, -1, p)) in good]
        print(f"p={p}, irreducibles={total}, first projection={good}, both={both}")
        assert total == p * (p - 1) // 2 and good == expected and not both
    for d, p in ((2,13), (3,7), (5,13), (6,13), (10,47), (15,13), (30,47)):
        assert p > 5 and pow(d % p, (p - 1) // 2, p) == p - 1


if __name__ == "__main__":
    verify()
