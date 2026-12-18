"""Prove the two projection identities by exact polynomial interpolation.

After clearing the sextic's leading coefficient, both residuals have degree
at most 84 in each of u,v.  The 85-by-85 grid is therefore an identity
certificate.  These are formal interpolation nodes, not physical parameters.
Run from this directory together with check_six_zero_certificate.py.
"""

from math import gcd

from check_six_zero_certificate import residual_coefficients, verify


def check_identities(u, v):
    coef = residual_coefficients(u, v)
    lead, s, e2, e3, e4 = coef[6], -coef[5], coef[4], -coef[3], coef[2]
    cubic = (
        360 * lead**3 + 284 * s * lead**2 - 146 * s**2 * lead - 115 * s**3
        + 96 * (4 * lead + 5 * s) * e2 * lead - 960 * e3 * lead**2
    )
    quartic = (
        78000 * lead**4 + 57280 * s * lead**3 + 9816 * s**2 * lead**2
        - 7968 * s**3 * lead - 2729 * s**4
        + 24 * (1220 * lead**2 + 868 * s * lead + 233 * s**2) * e2 * lead
        + 12096 * e2**2 * lead**2 - 172800 * e4 * lead**3
    )
    assert cubic == quartic == 0, (u, v, cubic, quartic)


if __name__ == "__main__":
    # t^i mod (t^2-u*t+v), i <= 4, has parameter degree at most 3.
    # The 7-by-7 Sylvester determinant has degree at most 21.  Division
    # by the monic universal factor in a does not raise parameter degree.
    degree_bound = 4 * 7 * 3
    for u in range(1, degree_bound + 2):
        for v in range(-degree_bound - 1, 0):
            check_identities(u, v)
    print(f"Two exact polynomial identities certified at {(degree_bound + 1)**2} grid nodes.")
    assert gcd(115, 2729) == 1
    print("gcd(115, 2729) = 1")
    verify()
