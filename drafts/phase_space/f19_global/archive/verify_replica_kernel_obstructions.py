"""Exact finite checks of wrong signs in aligned Bernstein and Laplace comparisons."""
from fractions import Fraction as R
from math import comb, factorial
def c(h,n):
    return R(2*((-1)**n*h**n+h),(h+1)**(n+1))
b=2*c(1,8)-c(2,8)
assert b == R(1,64)-R(172,6561) and b<0
s=sum((-1)**(h+1)*c(h,10)/factorial(h) for h in range(1,8))
bound=s+R(9,8*factorial(8))
assert s < R(-5584,10**7) and bound<R(-53,100000)
for n in range(2,21):
 for a in [R(1,8),R(1,2),R(7,8)]:
    assert 2*a**(1-n)*((1-a)**n-(1-a))<0
print("PASS. n=8 Bernstein coefficient",b,"; n=10 Laplace coefficient upper bound",float(bound),"; Mellin Hessian signs")

