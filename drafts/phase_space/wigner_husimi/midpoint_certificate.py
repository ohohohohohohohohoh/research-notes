"""Integer certificate for P(z)=(z-a)^n, even n=2,...,40, all complex a.

Only the placement of provisional brackets uses floating point (SciPy).
Exact signs, their alternation, disjointness and the degree certify every
bracket. All integral and infinite-tail comparisons use integer or rational
arithmetic. Run: python midpoint_certificate.py
"""
from fractions import Fraction
from math import comb, factorial
from scipy.special import roots_laguerre


SCALE = 1 << 640


def ceildiv(top, bottom):
    return -(-top // bottom)


def laguerre_brackets(n, bits):
    den = 1 << bits
    coeff = [(-2)**j * comb(n, j) * (factorial(n)//factorial(j)) for j in range(n+1)]

    def sign(x):
        value = coeff[n]
        for i in range(n-1, -1, -1):
            value = value*x + (coeff[i] << (bits*(n-i)))
        return (value > 0) - (value < 0)

    intervals = []
    for i, hint in enumerate(roots_laguerre(n)[0]/2):
        center = round(float(hint) * (1 << 20)) << (bits-20)
        left, right = center - (1 << (bits-18)), center + (1 << (bits-18))
        desired = (-1)**i
        assert 0 < left < right < 2*n*den
        assert not intervals or intervals[-1][1] < left
        assert sign(left) == desired and sign(right) == -desired
        while right-left > 1:
            mid = (left+right)//2
            side = sign(mid)
            if side == 0:
                left = right = mid
            elif side == desired:
                left = mid
            else:
                right = mid
        intervals.append((left, right))
    return intervals


def exp_minus(num, den):
    """Enclose exp(-num/den); returned integers are in units of 1/SCALE."""
    s = max(0, ceildiv(num, den).bit_length())
    small_den = den << s
    lo = hi = term_lo = term_hi = SCALE
    for j in range(1, 129):
        term_lo = term_lo*num//(small_den*j)
        term_hi = ceildiv(term_hi*num, small_den*j)
        if j % 2:
            lo, hi = lo-term_hi, hi-term_lo
        else:
            lo, hi = lo+term_lo, hi+term_hi
    # S_128 is an upper bound; subtract the first omitted term for a lower bound.
    lo -= ceildiv(term_hi*num, 129*small_den)
    assert lo > 0
    for _ in range(s):
        lo, hi = lo*lo//SCALE, ceildiv(hi*hi, SCALE)
    return lo, hi


def poisson_cdf(num, den, last):
    term_lo, term_hi = exp_minus(num, den)
    lo, hi = term_lo, term_hi
    values = [(lo, hi)]
    for j in range(1,last+1):
        term_lo = term_lo*num//(den*j)
        term_hi = ceildiv(term_hi*num, den*j)
        lo, hi = lo+term_lo, hi+term_hi
        values.append((lo,hi))
    return values


def certify(n):
    m = n//2
    weights = []
    half_binomial = Fraction(1)
    for j in range(1,m+1):
        half_binomial *= Fraction(n-2*j+2,2*j)
        weights.append((n-2*j, half_binomial**2/comb(n,2*j)))

    def surplus(k):
        return sum(w*sum(comb(p,l)*comb(k,l)*(1 << l)
                         for l in range(min(p,k)+1)) for p,w in weights)

    # e^-y |L_n(2y)| <= 1 (unitary displacement matrix element).
    # All negative intervals end below 2n; confirmed by the root brackets.
    cutoff = 2*n
    while 2*Fraction((2*n)**(cutoff+1),factorial(cutoff+1)) >= surplus(cutoff):
        cutoff += 1
    # For k>=cutoff this tail majorant decreases, and surplus(k) increases.
    bits = 4*n+60
    den = 1 << bits
    brackets = laguerre_brackets(n,bits)
    if n % 2:
        brackets = [(0,0)]+brackets
    last = cutoff+n
    lower = [0]*(last+1)
    upper = [0]*(last+1)
    for left, right in zip(brackets[::2],brackets[1::2]):
        a = poisson_cdf(left[1],den,last)
        b = poisson_cdf(right[0],den,last)
        for j in range(last+1):
            lower[j] += b[j][0]-a[j][1]
            upper[j] += b[j][1]-a[j][0]
    # Left-out root brackets: y^k/k! <= e^y <= 3^(2n).
    remainder = Fraction(n*3**(2*n),den)
    worst = Fraction()
    small_odd = n in (3,5)
    margins = []
    h2 = []
    for k in range(cutoff):
        hi = 0
        for j in range(n+1):
            c = (-1)**n*(-2)**j*comb(n,j)*comb(k+j,j)
            hi += c*(upper[k+j] if c>=0 else lower[k+j])
        h2.append(2*(Fraction(hi,SCALE)+remainder))
        ratio = h2[-1]/surplus(k)
        margins.append(surplus(k)-h2[-1])
        assert ratio > 0 and (small_odd or ratio < 1), (n,k,ratio)
        worst = max(worst,ratio)
    if small_odd:
        # One more Poisson convolution makes the conservative radial lower
        # bound conclusive at high indices. At low indices use the full
        # half-integral Rice moments whose products are rational times pi.
        bad=[j for j,v in enumerate(margins) if v<=0]
        pivot=max(bad,default=-1)+1
        assert pivot<cutoff and margins[pivot]>0
        K=pivot
        while comb(K,pivot)*margins[pivot] <= sum(comb(K,j)*(-margins[j]) for j in bad):
            K+=1
        # comb(k,pivot)/comb(k,j) increases for j<pivot and k>=K.
        assert K<=cutoff
        for k in range(K):
            def moment(j):
                l=j+(n+1)//2
                return Fraction(factorial(2*l),4**l*factorial(l)*factorial(j))
            b_lower=Fraction(2**n,factorial(n))*Fraction(314159,100000)*sum(
                comb(k,j)*moment(j)*moment(k-j) for j in range(k+1))
            w_upper=sum(comb(k,j)*(h2[j]+sum(2**l*comb(n,l)*comb(j,l)
                        for l in range(min(n,j)+1))) for j in range(k+1))
            assert w_upper < b_lower,(n,k)
        return cutoff, None
    return cutoff, worst


if __name__ == "__main__":
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument("--extended",action="store_true",help="all degrees 2 to 64")
    args=parser.parse_args()
    total = 0
    worst_all = Fraction()
    for n in (range(2,65) if args.extended else range(2,41,2)):
        cutoff, worst = certify(n)
        total += cutoff
        if worst is None:
            print(f"n={n:2d}  certified by double Poisson series")
            continue
        worst_all = max(worst_all, worst)
        print(f"n={n:2d}  explicit k<{cutoff:3d}  their ratios < "
              f"{ceildiv(worst.numerator*1000000,worst.denominator)/1000000:.6f}")
    if not args.extended:
        assert worst_all < Fraction(73,100)
    print(f"Certified finite coefficients and infinite tails; total primary finite indices: {total}.")
