"""Certified integral points on y^2 = 6s^4-48s^3+118s^2-228s+441.

Dependencies: python-flint and gmpy2. Run without Python's -O flag.
The analytic inequalities and initial bound are derived in quartic_proof.tex.
The full Mordell-Weil basis is certified separately in quartic_basis.m.
"""
from bisect import bisect_left, bisect_right
from itertools import product
from math import isqrt

from flint import acb, arb, arb_mat, ctx, fmpz_mat, fmpz_poly
from gmpy2 import mpq

BASIS = [(-33,-540),(57,360),(21,-324),(-69,-396)]
BASIS = [(mpq(x), mpq(y)) for x, y in BASIS]
CUTOFF = 25000
HEIGHT_FACTOR = 1 / mpq(10)


def quartic(s):
    return (((6*s - 48)*s + 118)*s - 228)*s + 441


def add(p, q):
    if p is None or q is None:
        return q if p is None else p
    x, y = p
    u, v = q
    if x == u and y == -v:
        return None
    slope = (3*x*x + 2*x - 4281)/(2*y) if x == u else (v-y)/(u-x)
    w = slope*slope - 1 - x - u
    return w, slope*(x-w) - y


def ball(q):
    return arb(int(q.numerator)) / arb(int(q.denominator))


def canonical_height(p):
    # |2*hhat(P)-h(x(P))| < 54.  Six doublings give interval radii
    # below .007, without needing an elliptic-height implementation.
    x, _ = p
    for _ in range(6):
        x = ((x*x+8562)*x*x-1481400*x+4281**2-4*185175)/(
             4*(x*x*x+x*x-4281*x+185175))
    h = arb(int(max(abs(x.numerator), x.denominator))).log()
    return (h + arb("0 +/- 54")) / (2*4**6)


def check_regulator():
    hs = [canonical_height(p) for p in BASIS]
    matrix = [[hs[i] if i == j else
               (canonical_height(add(BASIS[i],BASIS[j]))-hs[i]-hs[j])/2
               for j in range(4)] for i in range(4)]
    for k in range(1, 5):
        minor = arb_mat([[matrix[i][j] - (ball(HEIGHT_FACTOR) if i == j else 0)
                          for j in range(k)] for i in range(k)]).det()
        assert minor > 0, (k, minor)
    print("Canonical height matrix minus 0.1 I is positive definite.")


def logarithms():
    roots = [z for z, multiplicity in fmpz_poly([185175,-4281,1,1]).complex_roots()
             if multiplicity == 1]
    real, = [z.real for z in roots if z.imag == 0]
    z, = [z for z in roots if z.imag > 0]
    def integral(x):
        return acb.elliptic_rf(x-real, x-z, x-z.conjugate()).real
    # Make the first argument exactly zero at the real branch point.
    omega = 2*acb.elliptic_rf(0, real-z, real-z.conjugate()).real
    assert 1/arb(100) < omega < 10
    e = real + 1/arb(3)  # root on the short model
    a = -arb(12844)/3
    g = (3*e**2 + a).sqrt()
    # Period area from the one-real-root AGM formulas of Tzanakis, App. 1.
    agm_real = g.sqrt().agm((3*e/2+g).sqrt())
    agm_imag = g.sqrt().agm((-3*e/2+g).sqrt())
    ratio = 2*agm_imag/agm_real
    assert 3*arb.pi()*ratio/2 < 1000
    root6 = arb(6).sqrt()
    points = [(ball(x), ball(y)) for x,y in BASIS] + [(39+42*root6, -1008-228*root6)]
    theta = [(integral(x)/omega if y < 0 else -integral(x)/omega) for x,y in points]
    assert all(abs(t) < 1 for t in theta)
    return theta, omega


def nearest_integer(t):
    v = (t+arb(1)/2).floor().unique_fmpz()
    assert v is not None
    return int(v)


def reduce_bound(bound, theta):
    # Every nonzero lattice vector has norm >= the minimum Gram-Schmidt
    # length of any lattice basis. Certify that minimum by integer minors.
    digits = len(str(bound))
    for extra in range(6, 30, 3):
        exponent = 6*digits + extra
        scale = 10**exponent
        rows = [[int(i == j) for j in range(5)] + [nearest_integer(scale*theta[i])]
                for i in range(5)] + [[0]*5+[scale]]
        matrix = fmpz_mat(rows)
        reduced, transform = matrix.lll(transform=True)
        assert abs(transform.det()) == 1 and transform*matrix == reduced
        gram = reduced*reduced.transpose()
        last = 1
        for i in range(1,7):
            det = fmpz_mat([[gram[j,k] for k in range(i)] for j in range(i)]).det()
            if det <= (6*bound)**2 * last:
                break
            last = det
        else:
            limit = ((40+arb(scale).log()-arb(bound).log())/ball(HEIGHT_FACTOR)).sqrt()
            new = int(limit.ceil().unique_fmpz())
            print(f"lattice  C=10^{exponent}, new coefficient bound {new}")
            return min(bound,new)
    raise ArithmeticError("Need a larger lattice scaling factor")


def multiples(point, bound):
    result = {0:None}
    for i in range(1,bound+1):
        result[i] = add(result[i-1],point)
        x,y = result[i]
        result[-i] = (x,-y)
    return result


def search_tail(bound, theta, omega):
    # For |s|>cutoff, the invariant differential gives distance from
    # the positive-y point at infinity less than 1/(omega*cutoff).
    modulus = 10**15
    coeff = [nearest_integer(t*modulus) for t in theta]
    width = int((modulus/(omega*CUTOFF)+4*bound+4).ceil().unique_fmpz())
    indices = range(-bound,bound+1)
    second = sorted(((k*coeff[2]+l*coeff[3])%modulus,k,l) for k,l in product(indices,repeat=2))
    residues = [item[0] for item in second]
    mult = [multiples(p,bound) for p in BASIS]
    hits, tested = set(), 0
    for i,j in product(indices,repeat=2):
        target = (coeff[4]-i*coeff[0]-j*coeff[1])%modulus
        for center in (target-modulus,target,target+modulus):
            lo,hi = bisect_left(residues,center-width),bisect_right(residues,center+width)
            if lo == hi:
                continue
            left = add(mult[0][i],mult[1][j])
            for _,k,l in second[lo:hi]:
                tested += 1
                point = add(left,add(mult[2][k],mult[3][l]))
                if point is None:
                    continue  # its preimage has s=0
                x,y = point
                den = 38*x+7*y+5574
                if den == 0:
                    # The identity s*den=6*(49*x+2427) forces x=-2427/49
                    # at any finite preimage; y>0, |s|>cutoff implies x>100.
                    if 49*x+2427 == 0:
                        assert x < 0
                    continue
                s = 6*(49*x+2427)/den
                if s.denominator == 1 and abs(s) > CUTOFF:
                    t = int(s)
                    q = quartic(t)
                    if q >= 0 and isqrt(q)**2 == q:
                        hits.add((t,isqrt(q)))
    print(f"Archimedean sieve: {tested} exact elliptic group sums, large points {sorted(hits)}")
    return hits


def main():
    ctx.dps = 1600
    check_regulator()
    theta, omega = logarithms()
    bound = 10**240
    while True:
        new = reduce_bound(bound,theta)
        if new == bound:
            break
        bound = new
    tail = search_tail(bound,theta,omega)
    small = {(s,isqrt(quartic(s))) for s in range(-CUTOFF,CUTOFF+1)
             if quartic(s) >= 0 and isqrt(quartic(s))**2 == quartic(s)}
    all_points = sorted(tail | small)
    assert len(all_points) == 17 and not tail
    print("All (s,abs(y)):",all_points)
    physical = set()
    for s,ay in all_points:
        for y in {ay,-ay}:
            a, rem = divmod(y+3*s*s-5*s+21,36)
            b = 3*a-s
            if rem == 0 and min(a,b)>=0 and a+b>=4:
                physical.add((a,b))
    print("All physical ordered outputs:",sorted(physical))
    assert physical == {(1,15),(78,210),(247,780),(1484560,4450547)}


if __name__ == "__main__":
    main()
