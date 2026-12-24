"""Pure number-state endpoint flux certificate; rational only, no packages."""
from fractions import Fraction as F
from math import comb, factorial
def at(a,x): return sum(c*x**k for k,c in enumerate(a))
def root_bins(a,n):
    M=64; L=2*n+1; cells=[]
    for i in range(M*L):
        l,r=F(i,M),F(i+1,M)
        if at(a,l)==0: cells.append((l,l));continue
        if at(a,l)*at(a,r)<0:
            for _ in range(10):
                m=(l+r)/2; v=at(a,m)
                if not v: l,r=m,m;break
                if v*at(a,l)<0:r=m
                else:l=m
            cells.append((l,r))
    assert len(cells)==n
    assert all(cells[i][1]<cells[i+1][0] for i in range(n-1))
    return cells
def cert(n):
    a=[F((-1)**(n+j)*2**j*comb(n,j),factorial(j)) for j in range(n+1)]
    d=[k*a[k] for k in range(1,n+1)]
    up=0
    for l,r in root_bins(a,n):
        m=(l+r)/2
        deriv=abs(at(d,m)) + (r-l)/2*sum(k*abs(d[k])*r**(k-1) for k in range(1,len(d)))
        exp_upper=1/sum(l**k/factorial(k) for k in range(33))
        up+=2*r*deriv*exp_upper
    pi_lower=F(314159,100000)
    t=F(1) if n%2==0 else pi_lower/2
    for j in range(n%2+2,n+1,2):t*=F(j,j-1)
    assert up<n*t
    return (up*1000000).__ceil__(),(n*t*1000000).__floor__()
for n in range(1,6):
    u,d=cert(n);print(n,'N <='+str(u)+'/1000000','D >='+str(d)+'/1000000')
for n in (6,7):
    t=F(16,5) if n==6 else F(35,32)*F(314159,100000)
    assert (2*n+1)**3 < 6*(n*t)**2
print('n=6,7 base cases pass; induction polynomial coefficients in proof file.')

